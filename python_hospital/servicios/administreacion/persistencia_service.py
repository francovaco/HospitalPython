"""
Servicio de persistencia de datos.

Proporciona operaciones para guardar y recuperar datos del sistema.
"""

import pickle
import os
from typing import Optional

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario
from python_hospital.excepciones.persistencia_exception import (
    PersistenciaException,
    ArchivoNoEncontradoException,
    ArchivoCorruptoException,
    ErrorEscrituraException,
    TipoOperacionPersistencia
)
from constantes import DIRECTORIO_DATA, NOMBRE_ARCHIVO_REGISTRO


class PersistenciaService:
    """Servicio para persistencia de datos."""

    @staticmethod
    def _obtener_ruta_archivo() -> str:
        """
        Obtiene la ruta completa del archivo de datos.

        Returns:
            Ruta del archivo
        """
        return os.path.join(DIRECTORIO_DATA, NOMBRE_ARCHIVO_REGISTRO)

    @staticmethod
    def _crear_directorio() -> None:
        """Crea el directorio de datos si no existe."""
        if not os.path.exists(DIRECTORIO_DATA):
            os.makedirs(DIRECTORIO_DATA)
            print(f"[OK] Directorio {DIRECTORIO_DATA}/ creado")

    @staticmethod
    def persistir_registro(registro: RegistroHospitalario) -> None:
        """
        Guarda el registro hospitalario en disco.

        Args:
            registro: Registro hospitalario a guardar

        Raises:
            ErrorEscrituraException: Si ocurre un error al guardar
        """
        try:
            # Crear directorio si no existe
            PersistenciaService._crear_directorio()

            # Obtener ruta del archivo
            ruta = PersistenciaService._obtener_ruta_archivo()

            # Serializar y guardar
            with open(ruta, 'wb') as archivo:
                pickle.dump(registro, archivo)

            print(f"[OK] Registro hospitalario guardado en {ruta}")

        except IOError as e:
            raise ErrorEscrituraException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                motivo="Error de escritura en disco",
                causa=e
            )
        except Exception as e:
            raise ErrorEscrituraException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                motivo=str(e),
                causa=e
            )

    @staticmethod
    def leer_registro() -> Optional[RegistroHospitalario]:
        """
        Lee el registro hospitalario desde disco.

        Returns:
            Registro hospitalario recuperado o None si no existe

        Raises:
            ArchivoNoEncontradoException: Si no existe el archivo
            ArchivoCorruptoException: Si el archivo está corrupto
        """
        ruta = PersistenciaService._obtener_ruta_archivo()

        # Verificar que existe el archivo
        if not os.path.exists(ruta):
            raise ArchivoNoEncontradoException(NOMBRE_ARCHIVO_REGISTRO)

        try:
            # Deserializar
            with open(ruta, 'rb') as archivo:
                registro = pickle.load(archivo)

            print(f"[OK] Registro hospitalario cargado desde {ruta}")
            return registro

        except pickle.UnpicklingError as e:
            raise ArchivoCorruptoException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                causa=e
            )
        except Exception as e:
            raise PersistenciaException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                tipo_operacion=TipoOperacionPersistencia.LEER,
                mensaje_usuario="Error al leer el archivo de datos",
                mensaje_tecnico=str(e),
                causa=e
            )

    @staticmethod
    def existe_registro() -> bool:
        """
        Verifica si existe un archivo de registro guardado.

        Returns:
            True si existe el archivo, False si no
        """
        ruta = PersistenciaService._obtener_ruta_archivo()
        return os.path.exists(ruta)

    @staticmethod
    def eliminar_registro() -> None:
        """
        Elimina el archivo de registro guardado.

        Raises:
            ArchivoNoEncontradoException: Si no existe el archivo
        """
        ruta = PersistenciaService._obtener_ruta_archivo()

        if not os.path.exists(ruta):
            raise ArchivoNoEncontradoException(NOMBRE_ARCHIVO_REGISTRO)

        try:
            os.remove(ruta)
            print(f"[OK] Archivo {ruta} eliminado")
        except Exception as e:
            raise PersistenciaException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                tipo_operacion=TipoOperacionPersistencia.ELIMINAR,
                mensaje_usuario="No se pudo eliminar el archivo",
                mensaje_tecnico=str(e),
                causa=e
            )

    @staticmethod
    def crear_backup(nombre_backup: str = None) -> None:
        """
        Crea una copia de seguridad del registro.

        Args:
            nombre_backup: Nombre del archivo de backup (opcional)

        Raises:
            ArchivoNoEncontradoException: Si no existe el registro
        """
        import shutil
        from datetime import datetime

        ruta_original = PersistenciaService._obtener_ruta_archivo()

        if not os.path.exists(ruta_original):
            raise ArchivoNoEncontradoException(NOMBRE_ARCHIVO_REGISTRO)

        # Generar nombre del backup
        if nombre_backup is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_backup = f"registro_backup_{timestamp}.dat"

        ruta_backup = os.path.join(DIRECTORIO_DATA, nombre_backup)

        try:
            shutil.copy2(ruta_original, ruta_backup)
            print(f" Backup creado: {ruta_backup}")
        except Exception as e:
            raise ErrorEscrituraException(
                nombre_archivo=nombre_backup,
                motivo="Error al crear backup",
                causa=e
            )
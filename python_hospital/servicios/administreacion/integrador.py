"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/administreacion
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/administreacion/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: facturacion_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/administreacion/facturacion_service.py
# ================================================================================

"""
Servicio de facturación de servicios médicos.

Proporciona operaciones para generar facturas.
"""

from typing import TYPE_CHECKING
from datetime import date

from python_hospital.entidades.administracion.facturacion import Facturacion
from constantes import (
    TARIFA_CONSULTA_AMBULATORIA,
    TARIFA_INTERNACION_GENERAL,
    TARIFA_UCI
)

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.atencion.consulta import Consulta
    from python_hospital.entidades.atencion.internacion import Internacion


class FacturacionService:
    """Servicio para facturación de servicios médicos."""

    def generar_factura_consulta(
            self,
            consulta: 'Consulta',
            paciente: 'Paciente'
    ) -> Facturacion:
        """
        Genera una factura por consulta médica.

        Args:
            consulta: Consulta realizada
            paciente: Paciente

        Returns:
            Factura generada
        """
        factura = Facturacion(
            paciente=paciente,
            fecha_emision=date.today()
        )

        # Agregar consulta
        factura.agregar_item(
            f"Consulta médica - {consulta.get_medico().get_especialidad()}",
            TARIFA_CONSULTA_AMBULATORIA
        )

        # Aplicar obra social si corresponde
        if paciente.tiene_obra_social():
            factura.aplicar_cobertura_obra_social(paciente.get_obra_social())

        print(f"[OK] Factura {factura.get_numero_factura()} generada")
        return factura

    def generar_factura_internacion(
            self,
            internacion: 'Internacion',
            paciente: 'Paciente'
    ) -> Facturacion:
        """
        Genera una factura por internación.

        Args:
            internacion: Internación realizada
            paciente: Paciente

        Returns:
            Factura generada
        """
        factura = Facturacion(
            paciente=paciente,
            fecha_emision=date.today()
        )

        # Calcular días de internación
        dias = internacion.calcular_dias_internacion()

        # Determinar tarifa (UCI o general)
        # Verificar si es paciente UCI
        from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI
        if isinstance(paciente, PacienteUCI):
            tarifa = TARIFA_UCI
            descripcion = f"Internación UCI - {dias} día(s)"
        else:
            tarifa = TARIFA_INTERNACION_GENERAL
            descripcion = f"Internación general - {dias} día(s)"

        # Agregar internación
        factura.agregar_item(descripcion, tarifa * dias)

        # Aplicar obra social si corresponde
        if paciente.tiene_obra_social():
            factura.aplicar_cobertura_obra_social(paciente.get_obra_social())

        print(f"[OK] Factura {factura.get_numero_factura()} generada")
        return factura

    def calcular_total_con_cobertura(
            self,
            monto_base: float,
            paciente: 'Paciente'
    ) -> dict:
        """
        Calcula el total considerando cobertura de obra social.

        Args:
            monto_base: Monto base del servicio
            paciente: Paciente

        Returns:
            Diccionario con detalle del cálculo
        """
        if not paciente.tiene_obra_social():
            return {
                'monto_base': monto_base,
                'descuento': 0.0,
                'total': monto_base
            }

        obra_social = paciente.get_obra_social()
        porcentaje = obra_social.get_porcentaje_cobertura()
        descuento = monto_base * (porcentaje / 100)
        total = monto_base - descuento

        return {
            'monto_base': monto_base,
            'descuento': descuento,
            'porcentaje_cobertura': porcentaje,
            'total': total
        }


# ================================================================================
# ARCHIVO 3/4: persistencia_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/administreacion/persistencia_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/4: registro_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/administreacion/registro_service.py
# ================================================================================

"""
Servicio de gestión del registro hospitalario.

Proporciona operaciones de alto nivel sobre el registro singleton.
"""

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario


class RegistroService:
    """Servicio para operaciones del registro hospitalario."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registro = RegistroHospitalario.get_instance()

    def obtener_estadisticas(self) -> dict:
        """
        Obtiene estadísticas generales del hospital.

        Returns:
            Diccionario con estadísticas
        """
        return {
            'pacientes_totales': len(self._registro.get_pacientes()),
            'medicos_totales': len(self._registro.get_medicos()),
            'enfermeros_totales': len(self._registro.get_enfermeros()),
            'salas_totales': len(self._registro.get_salas()),
            'historias_clinicas': len(self._registro.get_historias_clinicas())
        }

    def mostrar_resumen(self) -> None:
        """Muestra un resumen del estado del hospital."""
        stats = self.obtener_estadisticas()

        print("=" * 70)
        print("RESUMEN DEL SISTEMA HOSPITALARIO")
        print("=" * 70)
        print(f"Pacientes registrados:     {stats['pacientes_totales']}")
        print(f"Médicos registrados:       {stats['medicos_totales']}")
        print(f"Enfermeros registrados:    {stats['enfermeros_totales']}")
        print(f"Salas registradas:         {stats['salas_totales']}")
        print(f"Historias clínicas:        {stats['historias_clinicas']}")
        print("=" * 70)

    def limpiar_sistema(self) -> None:
        """
        Limpia todos los datos del sistema.

        ADVERTENCIA: Esta operación elimina todos los datos.
        """
        confirmacion = input("¿Está seguro de limpiar todos los datos? (si/no): ")
        if confirmacion.lower() == 'si':
            self._registro.limpiar_registro()
            print("[OK] Sistema limpiado correctamente")
        else:
            print("Operación cancelada")


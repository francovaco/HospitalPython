"""
Excepción de persistencia.

Se lanza cuando ocurren errores al guardar o leer datos del sistema.
"""

from enum import Enum
from typing import Optional
from python_hospital.excepciones.hospital_exception import HospitalException


class TipoOperacionPersistencia(Enum):
    """Tipos de operaciones de persistencia."""

    GUARDAR = "Guardar"
    LEER = "Leer"
    ACTUALIZAR = "Actualizar"
    ELIMINAR = "Eliminar"

    def __str__(self) -> str:
        """Retorna representación en string."""
        return self.value


class PersistenciaException(HospitalException):
    """Excepción cuando ocurre un error de persistencia."""

    def __init__(
            self,
            nombre_archivo: str,
            tipo_operacion: TipoOperacionPersistencia,
            mensaje_usuario: str,
            mensaje_tecnico: Optional[str] = None,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de persistencia.

        Args:
            nombre_archivo: Nombre del archivo involucrado
            tipo_operacion: Tipo de operación que falló
            mensaje_usuario: Mensaje para el usuario
            mensaje_tecnico: Mensaje técnico (opcional)
            causa: Excepción causa (opcional)
        """
        if not mensaje_tecnico:
            mensaje_tecnico = (
                f"Error al {tipo_operacion.value.lower()} archivo {nombre_archivo}"
            )

        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._nombre_archivo = nombre_archivo
        self._tipo_operacion = tipo_operacion

    def get_nombre_archivo(self) -> str:
        """
        Retorna el nombre del archivo.

        Returns:
            Nombre del archivo involucrado
        """
        return self._nombre_archivo

    def get_tipo_operacion(self) -> TipoOperacionPersistencia:
        """
        Retorna el tipo de operación.

        Returns:
            Tipo de operación que falló
        """
        return self._tipo_operacion


class ArchivoNoEncontradoException(PersistenciaException):
    """Excepción cuando no se encuentra un archivo."""

    def __init__(
            self,
            nombre_archivo: str,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de archivo no encontrado.

        Args:
            nombre_archivo: Nombre del archivo buscado
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = f"No se encontró el archivo: {nombre_archivo}"
        mensaje_tecnico = f"Archivo {nombre_archivo} no existe en el sistema"

        super().__init__(
            nombre_archivo,
            TipoOperacionPersistencia.LEER,
            mensaje_usuario,
            mensaje_tecnico,
            causa
        )


class ArchivoCorruptoException(PersistenciaException):
    """Excepción cuando un archivo está corrupto."""

    def __init__(
            self,
            nombre_archivo: str,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de archivo corrupto.

        Args:
            nombre_archivo: Nombre del archivo corrupto
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = (
            f"El archivo {nombre_archivo} está corrupto o no se puede leer. "
            f"Es posible que deba restaurarse desde un respaldo."
        )
        mensaje_tecnico = (
            f"Error de deserialización al leer archivo {nombre_archivo}. "
            f"Archivo corrupto o formato inválido."
        )

        super().__init__(
            nombre_archivo,
            TipoOperacionPersistencia.LEER,
            mensaje_usuario,
            mensaje_tecnico,
            causa
        )


class ErrorEscrituraException(PersistenciaException):
    """Excepción cuando falla la escritura de un archivo."""

    def __init__(
            self,
            nombre_archivo: str,
            motivo: str = "Error de permisos o disco lleno",
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de error de escritura.

        Args:
            nombre_archivo: Nombre del archivo
            motivo: Motivo del error
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = (
            f"No se pudo guardar el archivo {nombre_archivo}. "
            f"Motivo: {motivo}"
        )
        mensaje_tecnico = (
            f"Error al escribir archivo {nombre_archivo}. "
            f"Detalles: {motivo}"
        )

        super().__init__(
            nombre_archivo,
            TipoOperacionPersistencia.GUARDAR,
            mensaje_usuario,
            mensaje_tecnico,
            causa
        )
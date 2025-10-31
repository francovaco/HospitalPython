"""
Entidad Auditoria - Registro de auditoría inmutable.

Registra todas las operaciones críticas del sistema para trazabilidad
y cumplimiento normativo.
"""

from datetime import datetime
from enum import Enum


class TipoOperacion(Enum):
    """Tipos de operaciones auditables."""

    CREAR_PACIENTE = "Creación de paciente"
    MODIFICAR_PACIENTE = "Modificación de paciente"
    CREAR_CONSULTA = "Creación de consulta"
    FINALIZAR_CONSULTA = "Finalización de consulta"
    INTERNAR_PACIENTE = "Internación de paciente"
    DAR_ALTA = "Alta de paciente"
    DISPENSAR_MEDICAMENTO = "Dispensación de medicamento"
    CREAR_RECETA = "Creación de receta"
    ACCESO_HISTORIA_CLINICA = "Acceso a historia clínica"
    MODIFICAR_HISTORIA_CLINICA = "Modificación de historia clínica"
    GENERAR_FACTURA = "Generación de factura"
    PERSISTIR_DATOS = "Persistencia de datos"


class ResultadoOperacion(Enum):
    """Resultado de la operación."""

    EXITO = "Éxito"
    ERROR = "Error"
    ADVERTENCIA = "Advertencia"


class Auditoria:
    """Registro de auditoría inmutable."""

    def __init__(
            self,
            usuario: str,
            tipo_operacion: TipoOperacion,
            entidad: str,
            entidad_id: str,
            resultado: ResultadoOperacion,
            detalles: str = ""
    ):
        """
        Inicializa un registro de auditoría.

        Args:
            usuario: Usuario que ejecuta la operación
            tipo_operacion: Tipo de operación realizada
            entidad: Tipo de entidad afectada
            entidad_id: ID de la entidad afectada
            resultado: Resultado de la operación
            detalles: Detalles adicionales
        """
        self._timestamp = datetime.now()
        self._usuario = usuario
        self._tipo_operacion = tipo_operacion
        self._entidad = entidad
        self._entidad_id = entidad_id
        self._resultado = resultado
        self._detalles = detalles

    # Solo getters - inmutable
    def get_timestamp(self) -> datetime:
        """Retorna el timestamp del registro."""
        return self._timestamp

    def get_usuario(self) -> str:
        """Retorna el usuario."""
        return self._usuario

    def get_tipo_operacion(self) -> TipoOperacion:
        """Retorna el tipo de operación."""
        return self._tipo_operacion

    def get_entidad(self) -> str:
        """Retorna el tipo de entidad."""
        return self._entidad

    def get_entidad_id(self) -> str:
        """Retorna el ID de la entidad."""
        return self._entidad_id

    def get_resultado(self) -> ResultadoOperacion:
        """Retorna el resultado."""
        return self._resultado

    def get_detalles(self) -> str:
        """Retorna los detalles."""
        return self._detalles

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"[{self._timestamp.strftime('%Y-%m-%d %H:%M:%S')}] "
            f"{self._resultado.value} - {self._tipo_operacion.value}\n"
            f"  Usuario: {self._usuario}\n"
            f"  Entidad: {self._entidad} (ID: {self._entidad_id})\n"
            f"  Detalles: {self._detalles if self._detalles else 'N/A'}"
        )
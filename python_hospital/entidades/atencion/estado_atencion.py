"""
Enumeración de estados de atención médica.

Define los estados posibles para consultas y atenciones.
"""

from enum import Enum


class EstadoAtencion(Enum):
    """Estados de atención médica."""

    PROGRAMADA = "Programada"
    EN_CURSO = "En curso"
    FINALIZADA = "Finalizada"
    CANCELADA = "Cancelada"

    def __str__(self) -> str:
        """Retorna representación en string del estado."""
        return self.value
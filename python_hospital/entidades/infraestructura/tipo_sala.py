"""
Enumeración de tipos de salas hospitalarias.

Define los tipos de salas disponibles en el hospital.
"""

from enum import Enum


class TipoSala(Enum):
    """Tipos de salas hospitalarias."""

    INTERNACION_GENERAL = "Internación General"
    UCI = "Unidad de Cuidados Intensivos"
    QUIROFANO = "Quirófano"
    EMERGENCIAS = "Emergencias"
    MATERNIDAD = "Maternidad"
    PEDIATRIA = "Pediatría"
    CONSULTORIOS_EXTERNOS = "Consultorios Externos"

    def __str__(self) -> str:
        """Retorna representación en string del tipo de sala."""
        return self.value
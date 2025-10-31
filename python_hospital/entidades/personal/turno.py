"""
Enumeración de turnos de trabajo.

Define los turnos disponibles para el personal hospitalario.
"""

from enum import Enum


class Turno(Enum):
    """Turnos de trabajo del personal."""

    MANANA = "Mañana"
    TARDE = "Tarde"
    NOCHE = "Noche"

    def __str__(self) -> str:
        """Retorna representación en string del turno."""
        return self.value

    def get_horario(self) -> str:
        """
        Retorna el horario del turno.

        Returns:
            String con el horario del turno
        """
        horarios = {
            Turno.MANANA: "07:00 - 15:00",
            Turno.TARDE: "15:00 - 23:00",
            Turno.NOCHE: "23:00 - 07:00"
        }
        return horarios[self]
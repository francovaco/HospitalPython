"""
Enumeración de tipos de sangre.

Define los tipos sanguíneos del sistema ABO con factor Rh.
"""

from enum import Enum


class TipoSangre(Enum):
    """Tipos de sangre según sistema ABO y factor Rh."""

    A_POSITIVO = "A+"
    A_NEGATIVO = "A-"
    B_POSITIVO = "B+"
    B_NEGATIVO = "B-"
    AB_POSITIVO = "AB+"
    AB_NEGATIVO = "AB-"
    O_POSITIVO = "O+"
    O_NEGATIVO = "O-"

    def __str__(self) -> str:
        """Retorna representación en string del tipo de sangre."""
        return self.value
"""
Enumeración de especialidades médicas.

Define las especialidades médicas disponibles en el sistema hospitalario.
"""

from enum import Enum


class Especialidad(Enum):
    """Especialidades médicas reconocidas."""

    CARDIOLOGIA = "Cardiología"
    TRAUMATOLOGIA = "Traumatología"
    PEDIATRIA = "Pediatría"
    NEUROLOGIA = "Neurología"
    CIRUGIA_GENERAL = "Cirugía General"
    MEDICINA_INTERNA = "Medicina Interna"
    GINECOLOGIA = "Ginecología y Obstetricia"
    DERMATOLOGIA = "Dermatología"
    OFTALMOLOGIA = "Oftalmología"
    PSIQUIATRIA = "Psiquiatría"
    ONCOLOGIA = "Oncología"
    ENDOCRINOLOGIA = "Endocrinología"

    def __str__(self) -> str:
        """Retorna representación en string de la especialidad."""
        return self.value
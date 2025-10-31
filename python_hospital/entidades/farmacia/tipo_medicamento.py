"""
Enumeración de tipos de medicamentos.

Define las categorías farmacológicas de medicamentos.
"""

from enum import Enum


class TipoMedicamento(Enum):
    """Tipos/categorías de medicamentos."""

    ANALGESICO = "Analgésico"
    ANTIBIOTICO = "Antibiótico"
    ANTIHIPERTENSIVO = "Antihipertensivo"
    ANTIINFLAMATORIO = "Antiinflamatorio"
    ANTIPIRETICO = "Antipirético"
    ANTIHISTAMINICO = "Antihistamínico"
    ANTIACIDO = "Antiácido"
    DIURETICO = "Diurético"
    BRONCODILATADOR = "Broncodilatador"
    ANTICOAGULANTE = "Anticoagulante"
    INSULINA = "Insulina"
    CORTICOIDE = "Corticoide"
    SEDANTE = "Sedante"
    ANTICONVULSIVANTE = "Anticonvulsivante"
    OTRO = "Otro"

    def __str__(self) -> str:
        """Retorna representación en string del tipo."""
        return self.value
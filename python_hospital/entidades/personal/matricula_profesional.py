"""
Entidad MatriculaProfesional - Matrícula habilitante del profesional.

Representa la matrícula profesional que habilita a ejercer en el hospital.
"""

from datetime import date


class MatriculaProfesional:
    """Matrícula profesional habilitante."""

    def __init__(
            self,
            numero: str,
            fecha_emision: date,
            vigente: bool = True
    ):
        """
        Inicializa una matrícula profesional.

        Args:
            numero: Número de matrícula
            fecha_emision: Fecha de emisión
            vigente: Si está vigente (default True)
        """
        self._numero = numero
        self._fecha_emision = fecha_emision
        self._vigente = vigente

    def get_numero(self) -> str:
        """Retorna el número de matrícula."""
        return self._numero

    def get_fecha_emision(self) -> date:
        """Retorna la fecha de emisión."""
        return self._fecha_emision

    def esta_vigente(self) -> bool:
        """Retorna si la matrícula está vigente."""
        return self._vigente

    def suspender(self) -> None:
        """Suspende la matrícula."""
        self._vigente = False

    def rehabilitar(self) -> None:
        """Rehabilita la matrícula."""
        self._vigente = True

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Vigente" if self._vigente else "Suspendida"
        return f"Matrícula {self._numero} ({estado})"
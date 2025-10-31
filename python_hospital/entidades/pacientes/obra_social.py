"""
Entidad ObraSocial - Obra social del paciente.

Representa la cobertura médica del paciente con información
de la obra social y porcentaje de cobertura.
"""


class ObraSocial:
    """Obra social del paciente."""

    def __init__(
            self,
            nombre: str,
            numero_afiliado: str,
            porcentaje_cobertura: float
    ):
        """
        Inicializa una obra social.

        Args:
            nombre: Nombre de la obra social
            numero_afiliado: Número de afiliado del paciente
            porcentaje_cobertura: Porcentaje de cobertura (0-100)

        Raises:
            ValueError: Si porcentaje no está entre 0 y 100
        """
        if not 0 <= porcentaje_cobertura <= 100:
            raise ValueError("Porcentaje de cobertura debe estar entre 0 y 100")

        self._nombre = nombre
        self._numero_afiliado = numero_afiliado
        self._porcentaje_cobertura = porcentaje_cobertura

    def get_nombre(self) -> str:
        """Retorna el nombre de la obra social."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre de la obra social."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_numero_afiliado(self) -> str:
        """Retorna el número de afiliado."""
        return self._numero_afiliado

    def set_numero_afiliado(self, numero: str) -> None:
        """Establece el número de afiliado."""
        if not numero or not numero.strip():
            raise ValueError("El número de afiliado no puede estar vacío")
        self._numero_afiliado = numero

    def get_porcentaje_cobertura(self) -> float:
        """Retorna el porcentaje de cobertura."""
        return self._porcentaje_cobertura

    def set_porcentaje_cobertura(self, porcentaje: float) -> None:
        """Establece el porcentaje de cobertura."""
        if not 0 <= porcentaje <= 100:
            raise ValueError("Porcentaje de cobertura debe estar entre 0 y 100")
        self._porcentaje_cobertura = porcentaje

    def __str__(self) -> str:
        """Retorna representación en string."""
        return f"{self._nombre} - {self._numero_afiliado} ({self._porcentaje_cobertura}%)"
"""
Enumeración de presentaciones de medicamentos.

Define las formas farmacéuticas disponibles.
"""

from enum import Enum


class Presentacion(Enum):
    """Presentaciones/formas farmacéuticas de medicamentos."""

    COMPRIMIDO = "Comprimido"
    CAPSULA = "Cápsula"
    TABLETA = "Tableta"
    JARABE = "Jarabe"
    SUSPENSION = "Suspensión"
    SOLUCION = "Solución"
    INYECTABLE = "Inyectable"
    AMPOLLA = "Ampolla"
    CREMA = "Crema"
    POMADA = "Pomada"
    GEL = "Gel"
    GOTAS = "Gotas"
    SPRAY = "Spray"
    INHALADOR = "Inhalador"
    SUPOSITORIO = "Supositorio"
    PARCHE = "Parche transdérmico"

    def __str__(self) -> str:
        """Retorna representación en string de la presentación."""
        return self.value
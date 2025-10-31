"""
Entidad Diagnostico - Diagnóstico médico.

Representa un diagnóstico médico con código CIE-10 y nivel de gravedad.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.personal.medico import Medico


class Diagnostico:
    """Diagnóstico médico."""

    def __init__(
            self,
            descripcion: str,
            medico: 'Medico',
            fecha: date,
            codigo_cie10: Optional[str] = None,
            gravedad: str = "Leve"
    ):
        """
        Inicializa un diagnóstico.

        Args:
            descripcion: Descripción del diagnóstico
            medico: Médico que diagnostica
            fecha: Fecha del diagnóstico
            codigo_cie10: Código CIE-10 (opcional)
            gravedad: Nivel de gravedad (Leve, Moderado, Grave)

        Raises:
            ValueError: Si la gravedad no es válida
        """
        gravedades_validas = ["Leve", "Moderado", "Grave"]
        if gravedad not in gravedades_validas:
            raise ValueError(f"Gravedad debe ser una de: {gravedades_validas}")

        self._descripcion = descripcion
        self._medico = medico
        self._fecha = fecha
        self._codigo_cie10 = codigo_cie10
        self._gravedad = gravedad
        self._activo = True

    def get_descripcion(self) -> str:
        """Retorna la descripción del diagnóstico."""
        return self._descripcion

    def set_descripcion(self, descripcion: str) -> None:
        """Establece la descripción del diagnóstico."""
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía")
        self._descripcion = descripcion

    def get_medico(self) -> 'Medico':
        """Retorna el médico que diagnosticó."""
        return self._medico

    def get_fecha(self) -> date:
        """Retorna la fecha del diagnóstico."""
        return self._fecha

    def get_codigo_cie10(self) -> Optional[str]:
        """Retorna el código CIE-10."""
        return self._codigo_cie10

    def set_codigo_cie10(self, codigo: str) -> None:
        """Establece el código CIE-10."""
        self._codigo_cie10 = codigo

    def get_gravedad(self) -> str:
        """Retorna el nivel de gravedad."""
        return self._gravedad

    def set_gravedad(self, gravedad: str) -> None:
        """
        Establece el nivel de gravedad.

        Args:
            gravedad: Nivel de gravedad

        Raises:
            ValueError: Si la gravedad no es válida
        """
        gravedades_validas = ["Leve", "Moderado", "Grave"]
        if gravedad not in gravedades_validas:
            raise ValueError(f"Gravedad debe ser una de: {gravedades_validas}")
        self._gravedad = gravedad

    def esta_activo(self) -> bool:
        """Retorna si el diagnóstico está activo."""
        return self._activo

    def marcar_como_resuelto(self) -> None:
        """Marca el diagnóstico como resuelto."""
        self._activo = False

    def reactivar(self) -> None:
        """Reactiva el diagnóstico."""
        self._activo = True

    def __str__(self) -> str:
        """Retorna representación en string."""
        codigo = f" [{self._codigo_cie10}]" if self._codigo_cie10 else ""
        estado = "Activo" if self._activo else "Resuelto"
        return (
            f"{self._descripcion}{codigo}\n"
            f"  Gravedad: {self._gravedad} - Estado: {estado}\n"
            f"  Médico: {self._medico.get_nombre()} - Fecha: {self._fecha}"
        )
"""
Entidad Medicamento - Medicamento del catálogo.

Representa un medicamento con su información farmacológica completa.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.tipo_medicamento import TipoMedicamento
    from python_hospital.entidades.farmacia.presentacion import Presentacion


class Medicamento:
    """Medicamento del catálogo hospitalario."""

    def __init__(
            self,
            codigo: str,
            nombre_generico: str,
            nombre_comercial: str,
            tipo: 'TipoMedicamento',
            presentacion: 'Presentacion',
            concentracion: str,
            requiere_receta: bool = True
    ):
        """
        Inicializa un medicamento.

        Args:
            codigo: Código único del medicamento
            nombre_generico: Nombre genérico (DCI)
            nombre_comercial: Nombre comercial
            tipo: Tipo de medicamento
            presentacion: Presentación farmacéutica
            concentracion: Concentración/dosis (ej: "400mg")
            requiere_receta: Si requiere receta médica
        """
        self._codigo = codigo
        self._nombre_generico = nombre_generico
        self._nombre_comercial = nombre_comercial
        self._tipo = tipo
        self._presentacion = presentacion
        self._concentracion = concentracion
        self._requiere_receta = requiere_receta

    def get_codigo(self) -> str:
        """Retorna el código del medicamento."""
        return self._codigo

    def get_nombre_generico(self) -> str:
        """Retorna el nombre genérico."""
        return self._nombre_generico

    def set_nombre_generico(self, nombre: str) -> None:
        """Establece el nombre genérico."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre genérico no puede estar vacío")
        self._nombre_generico = nombre

    def get_nombre_comercial(self) -> str:
        """Retorna el nombre comercial."""
        return self._nombre_comercial

    def set_nombre_comercial(self, nombre: str) -> None:
        """Establece el nombre comercial."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre comercial no puede estar vacío")
        self._nombre_comercial = nombre

    def get_tipo(self) -> 'TipoMedicamento':
        """Retorna el tipo de medicamento."""
        return self._tipo

    def set_tipo(self, tipo: 'TipoMedicamento') -> None:
        """Establece el tipo de medicamento."""
        self._tipo = tipo

    def get_presentacion(self) -> 'Presentacion':
        """Retorna la presentación."""
        return self._presentacion

    def set_presentacion(self, presentacion: 'Presentacion') -> None:
        """Establece la presentación."""
        self._presentacion = presentacion

    def get_concentracion(self) -> str:
        """Retorna la concentración."""
        return self._concentracion

    def set_concentracion(self, concentracion: str) -> None:
        """Establece la concentración."""
        if not concentracion or not concentracion.strip():
            raise ValueError("La concentración no puede estar vacía")
        self._concentracion = concentracion

    def requiere_receta(self) -> bool:
        """Retorna si requiere receta médica."""
        return self._requiere_receta

    def set_requiere_receta(self, requiere: bool) -> None:
        """Establece si requiere receta."""
        self._requiere_receta = requiere

    def __str__(self) -> str:
        """Retorna representación en string."""
        receta = " [Requiere receta]" if self._requiere_receta else ""
        return (
            f"{self._nombre_generico} ({self._nombre_comercial})\n"
            f"  Código: {self._codigo}\n"
            f"  Tipo: {self._tipo.value}\n"
            f"  Presentación: {self._presentacion.value} - {self._concentracion}{receta}"
        )
"""
Entidad StockFarmacia - Control de stock de medicamentos.

Gestiona el inventario de medicamentos con alertas de nivel bajo y vencimiento.
"""

from datetime import date
from typing import TYPE_CHECKING

from constantes import STOCK_MINIMO_DEFAULT

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class StockFarmacia:
    """Control de stock de medicamentos."""

    def __init__(
            self,
            medicamento: 'Medicamento',
            cantidad_disponible: int,
            lote: str,
            fecha_vencimiento: date,
            stock_minimo: int = STOCK_MINIMO_DEFAULT,
            stock_maximo: int = 1000
    ):
        """
        Inicializa un registro de stock.

        Args:
            medicamento: Medicamento en stock
            cantidad_disponible: Cantidad disponible
            lote: Número de lote
            fecha_vencimiento: Fecha de vencimiento
            stock_minimo: Stock mínimo (alerta)
            stock_maximo: Stock máximo

        Raises:
            ValueError: Si cantidad es negativa o stock_minimo > stock_maximo
        """
        if cantidad_disponible < 0:
            raise ValueError("La cantidad no puede ser negativa")
        if stock_minimo > stock_maximo:
            raise ValueError("El stock mínimo no puede ser mayor al máximo")

        self._medicamento = medicamento
        self._cantidad_disponible = cantidad_disponible
        self._lote = lote
        self._fecha_vencimiento = fecha_vencimiento
        self._stock_minimo = stock_minimo
        self._stock_maximo = stock_maximo

    def get_medicamento(self) -> 'Medicamento':
        """Retorna el medicamento."""
        return self._medicamento

    def get_cantidad_disponible(self) -> int:
        """Retorna la cantidad disponible."""
        return self._cantidad_disponible

    def aumentar_stock(self, cantidad: int) -> None:
        """
        Aumenta el stock.

        Args:
            cantidad: Cantidad a agregar

        Raises:
            ValueError: Si cantidad no es positiva
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        self._cantidad_disponible += cantidad

    def disminuir_stock(self, cantidad: int) -> None:
        """
        Disminuye el stock.

        Args:
            cantidad: Cantidad a disminuir

        Raises:
            ValueError: Si cantidad no es positiva o excede disponible
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        if cantidad > self._cantidad_disponible:
            raise ValueError("No hay suficiente stock disponible")
        self._cantidad_disponible -= cantidad

    def get_lote(self) -> str:
        """Retorna el número de lote."""
        return self._lote

    def set_lote(self, lote: str) -> None:
        """Establece el número de lote."""
        if not lote or not lote.strip():
            raise ValueError("El lote no puede estar vacío")
        self._lote = lote

    def get_fecha_vencimiento(self) -> date:
        """Retorna la fecha de vencimiento."""
        return self._fecha_vencimiento

    def set_fecha_vencimiento(self, fecha: date) -> None:
        """Establece la fecha de vencimiento."""
        self._fecha_vencimiento = fecha

    def get_stock_minimo(self) -> int:
        """Retorna el stock mínimo."""
        return self._stock_minimo

    def set_stock_minimo(self, cantidad: int) -> None:
        """
        Establece el stock mínimo.

        Args:
            cantidad: Stock mínimo

        Raises:
            ValueError: Si es negativo o mayor al máximo
        """
        if cantidad < 0:
            raise ValueError("El stock mínimo no puede ser negativo")
        if cantidad > self._stock_maximo:
            raise ValueError("El stock mínimo no puede ser mayor al máximo")
        self._stock_minimo = cantidad

    def get_stock_maximo(self) -> int:
        """Retorna el stock máximo."""
        return self._stock_maximo

    def set_stock_maximo(self, cantidad: int) -> None:
        """
        Establece el stock máximo.

        Args:
            cantidad: Stock máximo

        Raises:
            ValueError: Si es menor al mínimo
        """
        if cantidad < self._stock_minimo:
            raise ValueError("El stock máximo no puede ser menor al mínimo")
        self._stock_maximo = cantidad

    def esta_bajo_minimo(self) -> bool:
        """Verifica si el stock está bajo el mínimo."""
        return self._cantidad_disponible < self._stock_minimo

    def esta_vencido(self) -> bool:
        """Verifica si el medicamento está vencido."""
        return date.today() > self._fecha_vencimiento

    def dias_para_vencimiento(self) -> int:
        """
        Calcula días para el vencimiento.

        Returns:
            Días para vencimiento (negativo si ya venció)
        """
        return (self._fecha_vencimiento - date.today()).days

    def __str__(self) -> str:
        """Retorna representación en string."""
        alerta_stock = " [STOCK BAJO]" if self.esta_bajo_minimo() else ""
        alerta_vencido = " [VENCIDO]" if self.esta_vencido() else ""

        return (
            f"Stock: {self._medicamento.get_nombre_generico()}{alerta_stock}{alerta_vencido}\n"
            f"  Cantidad: {self._cantidad_disponible} unidades\n"
            f"  Lote: {self._lote}\n"
            f"  Vencimiento: {self._fecha_vencimiento}\n"
            f"  Stock mínimo/máximo: {self._stock_minimo}/{self._stock_maximo}"
        )
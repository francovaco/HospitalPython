"""
Servicio de gestión de stock de farmacia.

Proporciona operaciones para controlar inventario y vencimientos.
"""

from typing import List, Dict, TYPE_CHECKING
from datetime import date, timedelta

from python_hospital.entidades.farmacia.stock_farmacia import StockFarmacia
from constantes import DIAS_ALERTA_VENCIMIENTO

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class StockService:
    """Servicio para gestión de stock de medicamentos."""

    def __init__(self):
        """Inicializa el servicio."""
        self._stocks: Dict[str, StockFarmacia] = {}

    def registrar_ingreso(
            self,
            medicamento: 'Medicamento',
            cantidad: int,
            lote: str,
            fecha_vencimiento: date,
            stock_minimo: int = 10,
            stock_maximo: int = 1000
    ) -> StockFarmacia:
        """
        Registra un ingreso de stock.

        Args:
            medicamento: Medicamento
            cantidad: Cantidad a ingresar
            lote: Número de lote
            fecha_vencimiento: Fecha de vencimiento
            stock_minimo: Stock mínimo
            stock_maximo: Stock máximo

        Returns:
            Stock registrado
        """
        codigo = medicamento.get_codigo()

        # Si ya existe, aumentar stock
        if codigo in self._stocks:
            stock = self._stocks[codigo]
            stock.aumentar_stock(cantidad)
            print(f"[OK] Stock actualizado: {medicamento.get_nombre_generico()} (+{cantidad})")
        else:
            # Crear nuevo registro
            stock = StockFarmacia(
                medicamento=medicamento,
                cantidad_disponible=cantidad,
                lote=lote,
                fecha_vencimiento=fecha_vencimiento,
                stock_minimo=stock_minimo,
                stock_maximo=stock_maximo
            )
            self._stocks[codigo] = stock
            print(f"[OK] Stock registrado: {medicamento.get_nombre_generico()} ({cantidad} unidades)")

        # Verificar alertas
        self._verificar_alertas(stock)

        return stock

    def registrar_salida(
            self,
            medicamento: 'Medicamento',
            cantidad: int
    ) -> None:
        """
        Registra una salida de stock (dispensación).

        Args:
            medicamento: Medicamento
            cantidad: Cantidad a disminuir

        Raises:
            ValueError: Si no hay stock o es insuficiente
        """
        codigo = medicamento.get_codigo()

        if codigo not in self._stocks:
            raise ValueError(f"No hay stock registrado de {medicamento.get_nombre_generico()}")

        stock = self._stocks[codigo]
        stock.disminuir_stock(cantidad)

        print(f"[OK] Stock actualizado: {medicamento.get_nombre_generico()} (-{cantidad})")

        # Verificar alertas
        self._verificar_alertas(stock)

    def verificar_stock_bajo(self, medicamento: 'Medicamento') -> bool:
        """
        Verifica si un medicamento tiene stock bajo.

        Args:
            medicamento: Medicamento a verificar

        Returns:
            True si el stock está bajo el mínimo
        """
        codigo = medicamento.get_codigo()
        if codigo not in self._stocks:
            return True

        stock = self._stocks[codigo]
        return stock.esta_bajo_minimo()

    def obtener_stock(self, medicamento: 'Medicamento') -> int:
        """
        Obtiene la cantidad disponible de un medicamento.

        Args:
            medicamento: Medicamento

        Returns:
            Cantidad disponible
        """
        codigo = medicamento.get_codigo()
        if codigo not in self._stocks:
            return 0

        return self._stocks[codigo].get_cantidad_disponible()

    def obtener_proximos_vencer(self, dias: int = DIAS_ALERTA_VENCIMIENTO) -> List[StockFarmacia]:
        """
        Obtiene medicamentos próximos a vencer.

        Args:
            dias: Días de anticipación (default 30)

        Returns:
            Lista de stocks próximos a vencer
        """
        resultado = []
        fecha_limite = date.today() + timedelta(days=dias)

        for stock in self._stocks.values():
            if stock.get_fecha_vencimiento() <= fecha_limite:
                resultado.append(stock)

        return resultado

    def _verificar_alertas(self, stock: StockFarmacia) -> None:
        """
        Verifica y muestra alertas de stock.

        Args:
            stock: Stock a verificar
        """
        if stock.esta_bajo_minimo():
            print(f" ALERTA: Stock bajo de {stock.get_medicamento().get_nombre_generico()}")
            print(f"   Cantidad: {stock.get_cantidad_disponible()} (mínimo: {stock.get_stock_minimo()})")

        if stock.esta_vencido():
            print(f" ALERTA: Medicamento vencido: {stock.get_medicamento().get_nombre_generico()}")
            print(f"   Vencimiento: {stock.get_fecha_vencimiento()}")
        elif stock.dias_para_vencimiento() <= DIAS_ALERTA_VENCIMIENTO:
            print(f" ALERTA: Próximo a vencer: {stock.get_medicamento().get_nombre_generico()}")
            print(f"   Días restantes: {stock.dias_para_vencimiento()}")
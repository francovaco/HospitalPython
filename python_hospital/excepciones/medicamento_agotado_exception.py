"""
Excepción de medicamento agotado.

Se lanza cuando se intenta dispensar un medicamento sin stock suficiente.
"""

from typing import TYPE_CHECKING, Optional
from python_hospital.excepciones.hospital_exception import HospitalException

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class MedicamentoAgotadoException(HospitalException):
    """Excepción cuando un medicamento está agotado o con stock insuficiente."""

    def __init__(
            self,
            medicamento: 'Medicamento',
            stock_actual: int,
            cantidad_solicitada: int,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de medicamento agotado.

        Args:
            medicamento: Medicamento sin stock
            stock_actual: Stock actual disponible
            cantidad_solicitada: Cantidad que se intentó dispensar
            causa: Excepción causa (opcional)
        """
        if stock_actual == 0:
            mensaje_usuario = (
                f"El medicamento {medicamento.get_nombre_generico()} está agotado. "
                f"Stock actual: 0 unidades"
            )
        else:
            mensaje_usuario = (
                f"Stock insuficiente de {medicamento.get_nombre_generico()}. "
                f"Disponible: {stock_actual} unidades. "
                f"Solicitado: {cantidad_solicitada} unidades"
            )

        mensaje_tecnico = (
            f"Intento de dispensar {cantidad_solicitada} unidades de "
            f"{medicamento.get_nombre_generico()} (código: {medicamento.get_codigo()}) "
            f"con stock actual de {stock_actual} unidades"
        )

        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._medicamento = medicamento
        self._stock_actual = stock_actual
        self._cantidad_solicitada = cantidad_solicitada

    def get_medicamento(self) -> 'Medicamento':
        """
        Retorna el medicamento involucrado.

        Returns:
            Medicamento sin stock
        """
        return self._medicamento

    def get_stock_actual(self) -> int:
        """
        Retorna el stock actual.

        Returns:
            Cantidad actual en stock
        """
        return self._stock_actual

    def get_cantidad_solicitada(self) -> int:
        """
        Retorna la cantidad solicitada.

        Returns:
            Cantidad que se intentó dispensar
        """
        return self._cantidad_solicitada

    def get_deficit(self) -> int:
        """
        Calcula el déficit de stock.

        Returns:
            Cantidad faltante para cumplir con la solicitud
        """
        return max(0, self._cantidad_solicitada - self._stock_actual)

    def get_codigo_medicamento(self) -> str:
        """
        Retorna el código del medicamento.

        Returns:
            Código del medicamento
        """
        return self._medicamento.get_codigo()

    def get_nombre_medicamento(self) -> str:
        """
        Retorna el nombre genérico del medicamento.

        Returns:
            Nombre genérico
        """
        return self._medicamento.get_nombre_generico()
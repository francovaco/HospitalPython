"""
Entidad Facturacion - Factura de servicios médicos.

Representa una factura con items de servicios y cálculo de totales
considerando cobertura de obra social.
"""

from datetime import date
from typing import TYPE_CHECKING, List, Tuple, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.pacientes.obra_social import ObraSocial


class Facturacion:
    """Factura de servicios médicos."""

    _contador_facturas = 0

    def __init__(
            self,
            paciente: 'Paciente',
            fecha_emision: date
    ):
        """
        Inicializa una factura.

        Args:
            paciente: Paciente a facturar
            fecha_emision: Fecha de emisión
        """
        Facturacion._contador_facturas += 1
        self._numero_factura = f"F-{date.today().year}-{Facturacion._contador_facturas:06d}"
        self._paciente = paciente
        self._fecha_emision = fecha_emision
        self._items: List[Tuple[str, float]] = []  # (descripción, monto)
        self._subtotal = 0.0
        self._descuento_obra_social = 0.0
        self._total = 0.0

    def get_numero_factura(self) -> str:
        """Retorna el número de factura."""
        return self._numero_factura

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente."""
        return self._paciente

    def get_fecha_emision(self) -> date:
        """Retorna la fecha de emisión."""
        return self._fecha_emision

    def get_items(self) -> List[Tuple[str, float]]:
        """Retorna copia de la lista de items."""
        return self._items.copy()

    def agregar_item(self, descripcion: str, monto: float) -> None:
        """
        Agrega un item a la factura.

        Args:
            descripcion: Descripción del servicio
            monto: Monto del servicio

        Raises:
            ValueError: Si el monto es negativo
        """
        if monto < 0:
            raise ValueError("El monto no puede ser negativo")

        self._items.append((descripcion, monto))
        self._subtotal += monto
        self._recalcular_total()

    def get_subtotal(self) -> float:
        """Retorna el subtotal sin descuentos."""
        return self._subtotal

    def get_descuento_obra_social(self) -> float:
        """Retorna el descuento por obra social."""
        return self._descuento_obra_social

    def get_total(self) -> float:
        """Retorna el total a pagar."""
        return self._total

    def aplicar_cobertura_obra_social(self, obra_social: 'ObraSocial') -> None:
        """
        Aplica la cobertura de obra social.

        Args:
            obra_social: Obra social del paciente
        """
        porcentaje = obra_social.get_porcentaje_cobertura()
        self._descuento_obra_social = self._subtotal * (porcentaje / 100)
        self._recalcular_total()

    def _recalcular_total(self) -> None:
        """Recalcula el total a pagar."""
        self._total = self._subtotal - self._descuento_obra_social

    def imprimir(self) -> None:
        """Imprime la factura en consola."""
        print("=" * 60)
        print(f"FACTURA: {self._numero_factura}")
        print(f"Fecha: {self._fecha_emision}")
        print(f"Paciente: {self._paciente.get_nombre()}")
        print(f"DNI: {self._paciente.get_dni()}")
        print("=" * 60)
        print("\nItems:")
        print("-" * 60)

        for descripcion, monto in self._items:
            print(f"  {descripcion:<40} ${monto:>12,.2f}")

        print("-" * 60)
        print(f"{'Subtotal':<40} ${self._subtotal:>12,.2f}")

        if self._descuento_obra_social > 0:
            print(f"{'Descuento Obra Social':<40} -${self._descuento_obra_social:>11,.2f}")

        print("=" * 60)
        print(f"{'TOTAL A PAGAR':<40} ${self._total:>12,.2f}")
        print("=" * 60)

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Factura {self._numero_factura} - {self._paciente.get_nombre()}\n"
            f"Total: ${self._total:,.2f}"
        )
"""
Servicio de facturación de servicios médicos.

Proporciona operaciones para generar facturas.
"""

from typing import TYPE_CHECKING
from datetime import date

from python_hospital.entidades.administracion.facturacion import Facturacion
from constantes import (
    TARIFA_CONSULTA_AMBULATORIA,
    TARIFA_INTERNACION_GENERAL,
    TARIFA_UCI
)

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.atencion.consulta import Consulta
    from python_hospital.entidades.atencion.internacion import Internacion


class FacturacionService:
    """Servicio para facturación de servicios médicos."""

    def generar_factura_consulta(
            self,
            consulta: 'Consulta',
            paciente: 'Paciente'
    ) -> Facturacion:
        """
        Genera una factura por consulta médica.

        Args:
            consulta: Consulta realizada
            paciente: Paciente

        Returns:
            Factura generada
        """
        factura = Facturacion(
            paciente=paciente,
            fecha_emision=date.today()
        )

        # Agregar consulta
        factura.agregar_item(
            f"Consulta médica - {consulta.get_medico().get_especialidad()}",
            TARIFA_CONSULTA_AMBULATORIA
        )

        # Aplicar obra social si corresponde
        if paciente.tiene_obra_social():
            factura.aplicar_cobertura_obra_social(paciente.get_obra_social())

        print(f"[OK] Factura {factura.get_numero_factura()} generada")
        return factura

    def generar_factura_internacion(
            self,
            internacion: 'Internacion',
            paciente: 'Paciente'
    ) -> Facturacion:
        """
        Genera una factura por internación.

        Args:
            internacion: Internación realizada
            paciente: Paciente

        Returns:
            Factura generada
        """
        factura = Facturacion(
            paciente=paciente,
            fecha_emision=date.today()
        )

        # Calcular días de internación
        dias = internacion.calcular_dias_internacion()

        # Determinar tarifa (UCI o general)
        # Verificar si es paciente UCI
        from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI
        if isinstance(paciente, PacienteUCI):
            tarifa = TARIFA_UCI
            descripcion = f"Internación UCI - {dias} día(s)"
        else:
            tarifa = TARIFA_INTERNACION_GENERAL
            descripcion = f"Internación general - {dias} día(s)"

        # Agregar internación
        factura.agregar_item(descripcion, tarifa * dias)

        # Aplicar obra social si corresponde
        if paciente.tiene_obra_social():
            factura.aplicar_cobertura_obra_social(paciente.get_obra_social())

        print(f"[OK] Factura {factura.get_numero_factura()} generada")
        return factura

    def calcular_total_con_cobertura(
            self,
            monto_base: float,
            paciente: 'Paciente'
    ) -> dict:
        """
        Calcula el total considerando cobertura de obra social.

        Args:
            monto_base: Monto base del servicio
            paciente: Paciente

        Returns:
            Diccionario con detalle del cálculo
        """
        if not paciente.tiene_obra_social():
            return {
                'monto_base': monto_base,
                'descuento': 0.0,
                'total': monto_base
            }

        obra_social = paciente.get_obra_social()
        porcentaje = obra_social.get_porcentaje_cobertura()
        descuento = monto_base * (porcentaje / 100)
        total = monto_base - descuento

        return {
            'monto_base': monto_base,
            'descuento': descuento,
            'porcentaje_cobertura': porcentaje,
            'total': total
        }

"""
Servicio de administración/dispensación de medicamentos.

Proporciona operaciones para dispensar medicamentos con recetas.
"""

from typing import TYPE_CHECKING

from python_hospital.entidades.farmacia.administracion import Administracion
from python_hospital.excepciones.medicamento_agotado_exception import MedicamentoAgotadoException

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.receta_medica import RecetaMedica


class AdministracionService:
    """Servicio para dispensación de medicamentos."""

    def __init__(self, stock_service):
        """
        Inicializa el servicio.

        Args:
            stock_service: Servicio de stock
        """
        self._stock_service = stock_service

    def dispensar_receta(
            self,
            receta: 'RecetaMedica',
            farmaceutico: str
    ) -> Administracion:
        """
        Dispensa medicamentos de una receta.

        Args:
            receta: Receta médica a dispensar
            farmaceutico: Nombre del farmacéutico

        Returns:
            Administración/dispensación realizada

        Raises:
            ValueError: Si la receta no está vigente
            MedicamentoAgotadoException: Si no hay stock suficiente
        """
        # Validar receta vigente
        if not receta.esta_vigente():
            raise ValueError("La receta no está vigente o ya fue dispensada")

        # Crear administración
        administracion = Administracion(
            receta=receta,
            farmaceutico=farmaceutico
        )

        # Dispensar cada medicamento
        for medicamento, dosis, duracion in receta.get_medicamentos():
            # Verificar stock (asumimos 1 unidad por medicamento)
            cantidad_necesaria = 1
            stock_actual = self._stock_service.obtener_stock(medicamento)

            if stock_actual < cantidad_necesaria:
                raise MedicamentoAgotadoException(
                    medicamento=medicamento,
                    stock_actual=stock_actual,
                    cantidad_solicitada=cantidad_necesaria
                )

            # Dispensar
            self._stock_service.registrar_salida(medicamento, cantidad_necesaria)
            administracion.agregar_medicamento_dispensado(medicamento, cantidad_necesaria)

        # Marcar receta como dispensada
        receta.marcar_como_dispensada()

        print(f"[OK] Receta {receta.get_numero_receta()} dispensada correctamente")

        return administracion

    def validar_receta(self, receta: 'RecetaMedica') -> bool:
        """
        Valida una receta médica.

        Args:
            receta: Receta a validar

        Returns:
            True si la receta es válida
        """
        # Verificar vigencia
        if not receta.esta_vigente():
            return False

        # Verificar matrícula del médico
        medico = receta.get_medico()
        if not medico.puede_atender():
            return False

        return True
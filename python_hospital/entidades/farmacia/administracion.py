"""
Entidad Administracion - Administración/dispensación de medicamentos.

Registra la dispensación de medicamentos con receta y stock.
"""

from datetime import datetime
from typing import TYPE_CHECKING, List, Tuple

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.receta_medica import RecetaMedica
    from python_hospital.entidades.farmacia.medicamento import Medicamento
    from python_hospital.entidades.personal.medico import Medico


class Administracion:
    """Administración/dispensación de medicamentos."""

    _contador_administraciones = 0

    def __init__(
            self,
            receta: 'RecetaMedica',
            farmaceutico: str
    ):
        """
        Inicializa una administración de medicamentos.

        Args:
            receta: Receta médica a dispensar
            farmaceutico: Nombre del farmacéutico
        """
        Administracion._contador_administraciones += 1
        self._numero_administracion = f"ADM-{datetime.now().year}-{Administracion._contador_administraciones:06d}"
        self._receta = receta
        self._farmaceutico = farmaceutico
        self._fecha_hora = datetime.now()
        self._medicamentos_dispensados: List[Tuple['Medicamento', int]] = []  # (medicamento, cantidad)

    def get_numero_administracion(self) -> str:
        """Retorna el número de administración."""
        return self._numero_administracion

    def get_receta(self) -> 'RecetaMedica':
        """Retorna la receta asociada."""
        return self._receta

    def get_farmaceutico(self) -> str:
        """Retorna el nombre del farmacéutico."""
        return self._farmaceutico

    def get_fecha_hora(self) -> datetime:
        """Retorna la fecha y hora de dispensación."""
        return self._fecha_hora

    def get_medicamentos_dispensados(self) -> List[Tuple['Medicamento', int]]:
        """Retorna copia de la lista de medicamentos dispensados."""
        return self._medicamentos_dispensados.copy()

    def agregar_medicamento_dispensado(
            self,
            medicamento: 'Medicamento',
            cantidad: int
    ) -> None:
        """
        Agrega un medicamento dispensado.

        Args:
            medicamento: Medicamento dispensado
            cantidad: Cantidad dispensada

        Raises:
            ValueError: Si cantidad no es positiva
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")

        self._medicamentos_dispensados.append((medicamento, cantidad))

    def calcular_total_medicamentos(self) -> int:
        """
        Calcula el total de medicamentos dispensados.

        Returns:
            Cantidad total de unidades
        """
        return sum(cantidad for _, cantidad in self._medicamentos_dispensados)

    def imprimir_comprobante(self) -> None:
        """Imprime el comprobante de dispensación."""
        print("=" * 60)
        print(f"COMPROBANTE DE DISPENSACIÓN: {self._numero_administracion}")
        print("=" * 60)
        print(f"Fecha y hora: {self._fecha_hora.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Farmacéutico: {self._farmaceutico}")
        print()
        print(f"Receta N°: {self._receta.get_numero_receta()}")
        print(f"Paciente: {self._receta.get_paciente().get_nombre()}")
        print(f"Médico: {self._receta.get_medico().get_nombre()}")
        print()
        print("MEDICAMENTOS DISPENSADOS:")
        print("-" * 60)

        for medicamento, cantidad in self._medicamentos_dispensados:
            print(f"  {medicamento.get_nombre_generico():<40} x{cantidad:>3}")

        print("-" * 60)
        print(f"Total medicamentos: {self.calcular_total_medicamentos()}")
        print("=" * 60)

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Administración {self._numero_administracion}\n"
            f"Receta: {self._receta.get_numero_receta()}\n"
            f"Medicamentos: {len(self._medicamentos_dispensados)}\n"
            f"Fecha: {self._fecha_hora.strftime('%Y-%m-%d %H:%M')}"
        )
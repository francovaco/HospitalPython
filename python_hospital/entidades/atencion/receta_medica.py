"""
Entidad RecetaMedica - Receta médica con medicamentos prescritos.

Representa una receta médica con validez y medicamentos con dosis.
"""

from datetime import date, timedelta
from typing import TYPE_CHECKING, List, Tuple

from constantes import VALIDEZ_RECETA_DIAS

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class RecetaMedica:
    """Receta médica con medicamentos prescritos."""

    def __init__(
            self,
            numero_receta: str,
            paciente: 'Paciente',
            medico: 'Medico',
            fecha_emision: date,
            validez_dias: int = VALIDEZ_RECETA_DIAS
    ):
        """
        Inicializa una receta médica.

        Args:
            numero_receta: Número único de receta
            paciente: Paciente
            medico: Médico prescriptor
            fecha_emision: Fecha de emisión
            validez_dias: Días de validez (default 30)

        Raises:
            ValueError: Si validez_dias no es positivo
        """
        if validez_dias <= 0:
            raise ValueError("La validez debe ser un número positivo de días")

        self._numero_receta = numero_receta
        self._paciente = paciente
        self._medico = medico
        self._fecha_emision = fecha_emision
        self._validez_dias = validez_dias
        self._fecha_vencimiento = fecha_emision + timedelta(days=validez_dias)
        self._medicamentos: List[Tuple['Medicamento', str, str]] = []  # (medicamento, dosis, duración)
        self._dispensada = False

    def get_numero_receta(self) -> str:
        """Retorna el número de receta."""
        return self._numero_receta

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente."""
        return self._paciente

    def get_medico(self) -> 'Medico':
        """Retorna el médico prescriptor."""
        return self._medico

    def get_fecha_emision(self) -> date:
        """Retorna la fecha de emisión."""
        return self._fecha_emision

    def get_validez_dias(self) -> int:
        """Retorna los días de validez."""
        return self._validez_dias

    def get_fecha_vencimiento(self) -> date:
        """Retorna la fecha de vencimiento."""
        return self._fecha_vencimiento

    def get_medicamentos(self) -> List[Tuple['Medicamento', str, str]]:
        """Retorna copia de la lista de medicamentos con dosis."""
        return self._medicamentos.copy()

    def agregar_medicamento(
            self,
            medicamento: 'Medicamento',
            dosis: str,
            duracion: str
    ) -> None:
        """
        Agrega un medicamento a la receta.

        Args:
            medicamento: Medicamento a prescribir
            dosis: Dosis e indicaciones (ej: "400mg cada 8 horas")
            duracion: Duración del tratamiento (ej: "7 días")
        """
        self._medicamentos.append((medicamento, dosis, duracion))

    def esta_vigente(self) -> bool:
        """Verifica si la receta está vigente."""
        return date.today() <= self._fecha_vencimiento and not self._dispensada

    def fue_dispensada(self) -> bool:
        """Retorna si la receta fue dispensada."""
        return self._dispensada

    def marcar_como_dispensada(self) -> None:
        """Marca la receta como dispensada."""
        if not self.esta_vigente():
            raise ValueError("No se puede dispensar una receta vencida")
        self._dispensada = True

    def imprimir(self) -> None:
        """Imprime la receta en consola."""
        print("=" * 60)
        print(f"RECETA MÉDICA: {self._numero_receta}")
        print("=" * 60)
        print(f"Fecha de emisión: {self._fecha_emision}")
        print(f"Válida hasta: {self._fecha_vencimiento}")
        print()
        print(f"Paciente: {self._paciente.get_nombre()}")
        print(f"DNI: {self._paciente.get_dni()}")
        print()
        print(f"Médico: {self._medico.get_nombre()}")
        print(f"Matrícula: {self._medico.get_matricula().get_numero()}")
        print(f"Especialidad: {self._medico.get_especialidad()}")
        print()
        print("MEDICAMENTOS PRESCRITOS:")
        print("-" * 60)

        for i, (medicamento, dosis, duracion) in enumerate(self._medicamentos, 1):
            print(f"{i}. {medicamento.get_nombre_generico()}")
            print(f"   Dosis: {dosis}")
            print(f"   Duración: {duracion}")
            print()

        print("=" * 60)
        estado = "DISPENSADA" if self._dispensada else "VIGENTE"
        print(f"Estado: {estado}")
        print("=" * 60)

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Dispensada" if self._dispensada else ("Vigente" if self.esta_vigente() else "Vencida")
        return (
            f"Receta {self._numero_receta} - {estado}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Medicamentos: {len(self._medicamentos)}"
        )
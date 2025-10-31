"""
Entidad Tratamiento - Tratamiento médico con estrategia.

Representa un tratamiento con medicamentos y estrategia de aplicación.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional, List

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.farmacia.medicamento import Medicamento
    from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy


class Tratamiento:
    """Tratamiento médico con estrategia."""

    def __init__(
            self,
            descripcion: str,
            paciente: 'Paciente',
            medico: 'Medico'
    ):
        """
        Inicializa un tratamiento.

        Args:
            descripcion: Descripción del tratamiento
            paciente: Paciente a tratar
            medico: Médico prescriptor
        """
        self._descripcion = descripcion
        self._paciente = paciente
        self._medico = medico
        self._fecha_inicio: Optional[date] = None
        self._medicamentos: List['Medicamento'] = []
        self._estrategia: Optional['TratamientoStrategy'] = None
        self._activo = False

    def get_descripcion(self) -> str:
        """Retorna la descripción del tratamiento."""
        return self._descripcion

    def set_descripcion(self, descripcion: str) -> None:
        """Establece la descripción del tratamiento."""
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía")
        self._descripcion = descripcion

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente."""
        return self._paciente

    def get_medico(self) -> 'Medico':
        """Retorna el médico prescriptor."""
        return self._medico

    def get_fecha_inicio(self) -> Optional[date]:
        """Retorna la fecha de inicio."""
        return self._fecha_inicio

    def get_medicamentos(self) -> List['Medicamento']:
        """Retorna copia de la lista de medicamentos."""
        return self._medicamentos.copy()

    def agregar_medicamento(self, medicamento: 'Medicamento') -> None:
        """
        Agrega un medicamento al tratamiento.

        Args:
            medicamento: Medicamento a agregar
        """
        if medicamento not in self._medicamentos:
            self._medicamentos.append(medicamento)

    def remover_medicamento(self, medicamento: 'Medicamento') -> None:
        """
        Remueve un medicamento del tratamiento.

        Args:
            medicamento: Medicamento a remover
        """
        if medicamento in self._medicamentos:
            self._medicamentos.remove(medicamento)

    def get_estrategia(self) -> Optional['TratamientoStrategy']:
        """Retorna la estrategia de tratamiento."""
        return self._estrategia

    def set_estrategia(self, estrategia: 'TratamientoStrategy') -> None:
        """
        Establece la estrategia de tratamiento.

        Args:
            estrategia: Estrategia a usar
        """
        self._estrategia = estrategia

    def esta_activo(self) -> bool:
        """Retorna si el tratamiento está activo."""
        return self._activo

    def iniciar(self) -> None:
        """
        Inicia el tratamiento.

        Raises:
            ValueError: Si no hay estrategia configurada
        """
        if not self._estrategia:
            raise ValueError("No se puede iniciar tratamiento sin estrategia")

        self._fecha_inicio = date.today()
        self._activo = True

    def finalizar(self) -> None:
        """Finaliza el tratamiento."""
        self._activo = False

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Activo" if self._activo else "Inactivo"
        medicamentos_str = f"{len(self._medicamentos)} medicamento(s)"
        return (
            f"Tratamiento: {self._descripcion}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Médico: {self._medico.get_nombre()}\n"
            f"Medicamentos: {medicamentos_str}\n"
            f"Estado: {estado}"
        )
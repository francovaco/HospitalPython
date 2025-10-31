"""
Entidad Medico - Médico del hospital.

Representa un médico con especialidad y matrícula profesional.
"""

from typing import TYPE_CHECKING, List

from python_hospital.entidades.personal.matricula_profesional import MatriculaProfesional
from datetime import date

if TYPE_CHECKING:
    from python_hospital.entidades.personal.especialidad import Especialidad
    from python_hospital.entidades.pacientes.paciente import Paciente


class Medico:
    """Médico del hospital."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            numero_matricula: str,
            especialidad: 'Especialidad'
    ):
        """
        Inicializa un médico.

        Args:
            dni: DNI único del médico
            nombre: Nombre completo
            numero_matricula: Número de matrícula profesional
            especialidad: Especialidad médica

        Raises:
            ValueError: Si DNI no es positivo
        """
        if dni <= 0:
            raise ValueError("El DNI debe ser un número positivo")

        self._dni = dni
        self._nombre = nombre
        self._matricula = MatriculaProfesional(numero_matricula, date.today())
        self._especialidad = especialidad
        self._pacientes_a_cargo: List['Paciente'] = []

    def get_dni(self) -> int:
        """Retorna el DNI del médico."""
        return self._dni

    def get_nombre(self) -> str:
        """Retorna el nombre del médico."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre del médico."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_matricula(self) -> MatriculaProfesional:
        """Retorna la matrícula profesional."""
        return self._matricula

    def get_especialidad(self) -> 'Especialidad':
        """Retorna la especialidad médica."""
        return self._especialidad

    def set_especialidad(self, especialidad: 'Especialidad') -> None:
        """Establece la especialidad médica."""
        self._especialidad = especialidad

    def get_pacientes_a_cargo(self) -> List['Paciente']:
        """Retorna copia de la lista de pacientes a cargo."""
        return self._pacientes_a_cargo.copy()

    def asignar_paciente(self, paciente: 'Paciente') -> None:
        """
        Asigna un paciente al médico.

        Args:
            paciente: Paciente a asignar
        """
        if paciente not in self._pacientes_a_cargo:
            self._pacientes_a_cargo.append(paciente)

    def remover_paciente(self, paciente: 'Paciente') -> None:
        """
        Remueve un paciente de la lista.

        Args:
            paciente: Paciente a remover
        """
        if paciente in self._pacientes_a_cargo:
            self._pacientes_a_cargo.remove(paciente)

    def puede_atender(self) -> bool:
        """Verifica si el médico puede atender (matrícula vigente)."""
        return self._matricula.esta_vigente()

    def __str__(self) -> str:
        """Retorna representación en string."""
        return f"Dr/a. {self._nombre} - {self._especialidad} (Mat: {self._matricula.get_numero()})"
"""
Entidad Enfermero - Enfermero del hospital.

Representa un enfermero con turno asignado y matrícula profesional.
"""

from typing import TYPE_CHECKING, Optional, List

from python_hospital.entidades.personal.matricula_profesional import MatriculaProfesional
from datetime import date

if TYPE_CHECKING:
    from python_hospital.entidades.personal.turno import Turno
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.pacientes.paciente import Paciente


class Enfermero:
    """Enfermero del hospital."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            numero_matricula: str,
            turno: 'Turno'
    ):
        """
        Inicializa un enfermero.

        Args:
            dni: DNI único del enfermero
            nombre: Nombre completo
            numero_matricula: Número de matrícula profesional
            turno: Turno de trabajo

        Raises:
            ValueError: Si DNI no es positivo
        """
        if dni <= 0:
            raise ValueError("El DNI debe ser un número positivo")

        self._dni = dni
        self._nombre = nombre
        self._matricula = MatriculaProfesional(numero_matricula, date.today())
        self._turno = turno
        self._sala_asignada: Optional['Sala'] = None
        self._pacientes_a_cargo: List['Paciente'] = []

    def get_dni(self) -> int:
        """Retorna el DNI del enfermero."""
        return self._dni

    def get_nombre(self) -> str:
        """Retorna el nombre del enfermero."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre del enfermero."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_matricula(self) -> MatriculaProfesional:
        """Retorna la matrícula profesional."""
        return self._matricula

    def get_turno(self) -> 'Turno':
        """Retorna el turno de trabajo."""
        return self._turno

    def set_turno(self, turno: 'Turno') -> None:
        """Establece el turno de trabajo."""
        self._turno = turno

    def get_sala_asignada(self) -> Optional['Sala']:
        """Retorna la sala asignada."""
        return self._sala_asignada

    def asignar_sala(self, sala: 'Sala') -> None:
        """
        Asigna una sala al enfermero.

        Args:
            sala: Sala a asignar
        """
        self._sala_asignada = sala

    def liberar_sala(self) -> None:
        """Libera la sala asignada."""
        self._sala_asignada = None

    def get_pacientes_a_cargo(self) -> List['Paciente']:
        """Retorna copia de la lista de pacientes a cargo."""
        return self._pacientes_a_cargo.copy()

    def asignar_paciente(self, paciente: 'Paciente') -> None:
        """
        Asigna un paciente al enfermero.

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
        """Verifica si el enfermero puede atender (matrícula vigente)."""
        return self._matricula.esta_vigente()

    def __str__(self) -> str:
        """Retorna representación en string."""
        return f"Lic. {self._nombre} - Turno {self._turno.value} (Mat: {self._matricula.get_numero()})"
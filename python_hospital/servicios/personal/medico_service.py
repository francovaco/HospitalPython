"""
Servicio de gestión de médicos.

Proporciona operaciones de negocio para la gestión de médicos.
"""

from typing import List, TYPE_CHECKING
from datetime import date

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario
from python_hospital.entidades.personal.medico import Medico

if TYPE_CHECKING:
    from python_hospital.entidades.personal.especialidad import Especialidad
    from python_hospital.entidades.pacientes.paciente import Paciente


class MedicoService:
    """Servicio para gestión de médicos."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registro = RegistroHospitalario.get_instance()

    def registrar_medico(
            self,
            dni: int,
            nombre: str,
            numero_matricula: str,
            especialidad: 'Especialidad'
    ) -> Medico:
        """
        Registra un nuevo médico.

        Args:
            dni: DNI del médico
            nombre: Nombre completo
            numero_matricula: Número de matrícula profesional
            especialidad: Especialidad médica

        Returns:
            Médico registrado

        Raises:
            ValueError: Si ya existe un médico con ese DNI
        """
        if self._registro.buscar_medico(dni) is not None:
            raise ValueError(f"Ya existe un médico con DNI {dni}")

        medico = Medico(
            dni=dni,
            nombre=nombre,
            numero_matricula=numero_matricula,
            especialidad=especialidad
        )

        self._registro.registrar_medico(medico)
        return medico

    def buscar_medico(self, dni: int) -> Medico:
        """
        Busca un médico por DNI.

        Args:
            dni: DNI del médico

        Returns:
            Médico encontrado

        Raises:
            ValueError: Si no existe el médico
        """
        medico = self._registro.buscar_medico(dni)
        if medico is None:
            raise ValueError(f"No existe médico con DNI {dni}")
        return medico

    def listar_medicos(self) -> List[Medico]:
        """
        Lista todos los médicos registrados.

        Returns:
            Lista de médicos
        """
        return list(self._registro.get_medicos().values())

    def listar_por_especialidad(self, especialidad: 'Especialidad') -> List[Medico]:
        """
        Lista médicos por especialidad.

        Args:
            especialidad: Especialidad a filtrar

        Returns:
            Lista de médicos de esa especialidad
        """
        todos = self.listar_medicos()
        return [m for m in todos if m.get_especialidad() == especialidad]

    def asignar_paciente(self, medico: Medico, paciente: 'Paciente') -> None:
        """
        Asigna un paciente a un médico.

        Args:
            medico: Médico
            paciente: Paciente a asignar
        """
        if not medico.puede_atender():
            raise ValueError(f"Médico {medico.get_nombre()} no puede atender (matrícula inválida)")

        medico.asignar_paciente(paciente)

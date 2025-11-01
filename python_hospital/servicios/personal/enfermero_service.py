"""
Servicio de gestión de enfermeros.

Proporciona operaciones de negocio para la gestión de enfermeros.
"""

from typing import List, TYPE_CHECKING

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario
from python_hospital.entidades.personal.enfermero import Enfermero

if TYPE_CHECKING:
    from python_hospital.entidades.personal.turno import Turno
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.pacientes.paciente import Paciente


class EnfermeroService:
    """Servicio para gestión de enfermeros."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registro = RegistroHospitalario.get_instance()

    def registrar_enfermero(
            self,
            dni: int,
            nombre: str,
            numero_matricula: str,
            turno: 'Turno'
    ) -> Enfermero:
        """
        Registra un nuevo enfermero.

        Args:
            dni: DNI del enfermero
            nombre: Nombre completo
            numero_matricula: Número de matrícula profesional
            turno: Turno de trabajo

        Returns:
            Enfermero registrado

        Raises:
            ValueError: Si ya existe un enfermero con ese DNI
        """
        if self._registro.buscar_enfermero(dni) is not None:
            raise ValueError(f"Ya existe un enfermero con DNI {dni}")

        enfermero = Enfermero(
            dni=dni,
            nombre=nombre,
            numero_matricula=numero_matricula,
            turno=turno
        )

        self._registro.registrar_enfermero(enfermero)
        return enfermero

    def buscar_enfermero(self, dni: int) -> Enfermero:
        """
        Busca un enfermero por DNI.

        Args:
            dni: DNI del enfermero

        Returns:
            Enfermero encontrado

        Raises:
            ValueError: Si no existe el enfermero
        """
        enfermero = self._registro.buscar_enfermero(dni)
        if enfermero is None:
            raise ValueError(f"No existe enfermero con DNI {dni}")
        return enfermero

    def listar_enfermeros(self) -> List[Enfermero]:
        """
        Lista todos los enfermeros registrados.

        Returns:
            Lista de enfermeros
        """
        return list(self._registro.get_enfermeros().values())

    def listar_por_turno(self, turno: 'Turno') -> List[Enfermero]:
        """
        Lista enfermeros por turno.

        Args:
            turno: Turno a filtrar

        Returns:
            Lista de enfermeros de ese turno
        """
        todos = self.listar_enfermeros()
        return [e for e in todos if e.get_turno() == turno]

    def asignar_sala(self, enfermero: Enfermero, sala: 'Sala') -> None:
        """
        Asigna una sala a un enfermero.

        Args:
            enfermero: Enfermero
            sala: Sala a asignar
        """
        if not enfermero.puede_atender():
            raise ValueError(f"Enfermero {enfermero.get_nombre()} no puede atender (matrícula inválida)")

        enfermero.asignar_sala(sala)

    def cambiar_turno(self, enfermero: Enfermero, nuevo_turno: 'Turno') -> None:
        """
        Cambia el turno de un enfermero.

        Args:
            enfermero: Enfermero
            nuevo_turno: Nuevo turno
        """
        enfermero.set_turno(nuevo_turno)

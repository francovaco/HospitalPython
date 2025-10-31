"""
Entidad HistoriaClinica - Historia clínica del paciente.

Contiene el historial médico completo del paciente incluyendo
consultas, diagnósticos, tratamientos e internaciones.
"""

from typing import TYPE_CHECKING, List
from datetime import datetime

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.atencion.consulta import Consulta
    from python_hospital.entidades.atencion.diagnostico import Diagnostico
    from python_hospital.entidades.atencion.tratamiento import Tratamiento
    from python_hospital.entidades.atencion.internacion import Internacion


class HistoriaClinica:
    """Historia clínica completa del paciente."""

    def __init__(self, paciente: 'Paciente'):
        """
        Inicializa una historia clínica.

        Args:
            paciente: Paciente propietario de la historia
        """
        self._paciente = paciente
        self._fecha_creacion = datetime.now()
        self._consultas: List['Consulta'] = []
        self._diagnosticos: List['Diagnostico'] = []
        self._tratamientos: List['Tratamiento'] = []
        self._internaciones: List['Internacion'] = []
        self._alergias: List[str] = []
        self._antecedentes_familiares: List[str] = []

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente propietario."""
        return self._paciente

    def get_fecha_creacion(self) -> datetime:
        """Retorna la fecha de creación."""
        return self._fecha_creacion

    def get_consultas(self) -> List['Consulta']:
        """Retorna copia de la lista de consultas."""
        return self._consultas.copy()

    def agregar_consulta(self, consulta: 'Consulta') -> None:
        """
        Agrega una consulta a la historia.

        Args:
            consulta: Consulta a agregar
        """
        self._consultas.append(consulta)

    def get_diagnosticos(self) -> List['Diagnostico']:
        """Retorna copia de la lista de diagnósticos."""
        return self._diagnosticos.copy()

    def agregar_diagnostico(self, diagnostico: 'Diagnostico') -> None:
        """
        Agrega un diagnóstico a la historia.

        Args:
            diagnostico: Diagnóstico a agregar
        """
        self._diagnosticos.append(diagnostico)

    def get_tratamientos(self) -> List['Tratamiento']:
        """Retorna copia de la lista de tratamientos."""
        return self._tratamientos.copy()

    def agregar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Agrega un tratamiento a la historia.

        Args:
            tratamiento: Tratamiento a agregar
        """
        self._tratamientos.append(tratamiento)

    def get_internaciones(self) -> List['Internacion']:
        """Retorna copia de la lista de internaciones."""
        return self._internaciones.copy()

    def agregar_internacion(self, internacion: 'Internacion') -> None:
        """
        Agrega una internación a la historia.

        Args:
            internacion: Internación a agregar
        """
        self._internaciones.append(internacion)

    def get_alergias(self) -> List[str]:
        """Retorna copia de la lista de alergias."""
        return self._alergias.copy()

    def registrar_alergia(self, alergia: str) -> None:
        """
        Registra una alergia.

        Args:
            alergia: Descripción de la alergia
        """
        if alergia and alergia.strip():
            self._alergias.append(alergia.strip())

    def get_antecedentes_familiares(self) -> List[str]:
        """Retorna copia de la lista de antecedentes familiares."""
        return self._antecedentes_familiares.copy()

    def registrar_antecedente_familiar(self, antecedente: str) -> None:
        """
        Registra un antecedente familiar.

        Args:
            antecedente: Descripción del antecedente
        """
        if antecedente and antecedente.strip():
            self._antecedentes_familiares.append(antecedente.strip())

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Historia Clínica - {self._paciente.get_nombre()}\n"
            f"Fecha creación: {self._fecha_creacion.strftime('%Y-%m-%d')}\n"
            f"Consultas: {len(self._consultas)}\n"
            f"Diagnósticos: {len(self._diagnosticos)}\n"
            f"Tratamientos: {len(self._tratamientos)}\n"
            f"Internaciones: {len(self._internaciones)}\n"
            f"Alergias: {len(self._alergias)}\n"
            f"Antecedentes familiares: {len(self._antecedentes_familiares)}"
        )
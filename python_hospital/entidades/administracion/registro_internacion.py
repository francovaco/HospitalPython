"""
Entidad RegistroInternacion - Registro completo de internación.

Vincula todos los datos de una internación incluyendo paciente,
sala, cama, tratamientos y evolución.
"""

from datetime import date, datetime
from typing import TYPE_CHECKING, Optional, List

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.infraestructura.cama import Cama
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.personal.enfermero import Enfermero
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class RegistroInternacion:
    """Registro completo de internación."""

    _contador_registros = 0

    def __init__(
            self,
            paciente: 'PacienteInternado',
            sala: 'Sala',
            cama: 'Cama',
            medico_responsable: 'Medico',
            diagnostico_ingreso: str
    ):
        """
        Inicializa un registro de internación.

        Args:
            paciente: Paciente internado
            sala: Sala asignada
            cama: Cama asignada
            medico_responsable: Médico responsable
            diagnostico_ingreso: Diagnóstico de ingreso
        """
        RegistroInternacion._contador_registros += 1
        self._numero_registro = f"INT-{date.today().year}-{RegistroInternacion._contador_registros:06d}"
        self._paciente = paciente
        self._sala = sala
        self._cama = cama
        self._medico_responsable = medico_responsable
        self._diagnostico_ingreso = diagnostico_ingreso
        self._fecha_hora_ingreso = datetime.now()
        self._fecha_hora_egreso: Optional[datetime] = None
        self._enfermeros_asignados: List['Enfermero'] = []
        self._tratamientos: List['Tratamiento'] = []
        self._evoluciones: List[str] = []
        self._resumen_alta: Optional[str] = None

    def get_numero_registro(self) -> str:
        """Retorna el número de registro."""
        return self._numero_registro

    def get_paciente(self) -> 'PacienteInternado':
        """Retorna el paciente."""
        return self._paciente

    def get_sala(self) -> 'Sala':
        """Retorna la sala."""
        return self._sala

    def get_cama(self) -> 'Cama':
        """Retorna la cama."""
        return self._cama

    def get_medico_responsable(self) -> 'Medico':
        """Retorna el médico responsable."""
        return self._medico_responsable

    def set_medico_responsable(self, medico: 'Medico') -> None:
        """Establece el médico responsable."""
        self._medico_responsable = medico

    def get_diagnostico_ingreso(self) -> str:
        """Retorna el diagnóstico de ingreso."""
        return self._diagnostico_ingreso

    def get_fecha_hora_ingreso(self) -> datetime:
        """Retorna la fecha y hora de ingreso."""
        return self._fecha_hora_ingreso

    def get_fecha_hora_egreso(self) -> Optional[datetime]:
        """Retorna la fecha y hora de egreso."""
        return self._fecha_hora_egreso

    def get_enfermeros_asignados(self) -> List['Enfermero']:
        """Retorna copia de la lista de enfermeros."""
        return self._enfermeros_asignados.copy()

    def asignar_enfermero(self, enfermero: 'Enfermero') -> None:
        """
        Asigna un enfermero a la internación.

        Args:
            enfermero: Enfermero a asignar
        """
        if enfermero not in self._enfermeros_asignados:
            self._enfermeros_asignados.append(enfermero)

    def get_tratamientos(self) -> List['Tratamiento']:
        """Retorna copia de la lista de tratamientos."""
        return self._tratamientos.copy()

    def agregar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Agrega un tratamiento a la internación.

        Args:
            tratamiento: Tratamiento a agregar
        """
        self._tratamientos.append(tratamiento)

    def get_evoluciones(self) -> List[str]:
        """Retorna copia de la lista de evoluciones."""
        return self._evoluciones.copy()

    def registrar_evolucion(self, evolucion: str) -> None:
        """
        Registra una evolución del paciente.

        Args:
            evolucion: Texto de la evolución
        """
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self._evoluciones.append(f"[{timestamp}] {evolucion}")

    def get_resumen_alta(self) -> Optional[str]:
        """Retorna el resumen de alta."""
        return self._resumen_alta

    def registrar_alta(self, resumen: str) -> None:
        """
        Registra el alta del paciente.

        Args:
            resumen: Resumen de alta
        """
        self._fecha_hora_egreso = datetime.now()
        self._resumen_alta = resumen

    def esta_activa(self) -> bool:
        """Verifica si la internación está activa."""
        return self._fecha_hora_egreso is None

    def calcular_duracion_horas(self) -> float:
        """
        Calcula la duración de la internación en horas.

        Returns:
            Horas de internación
        """
        fecha_fin = self._fecha_hora_egreso if self._fecha_hora_egreso else datetime.now()
        duracion = fecha_fin - self._fecha_hora_ingreso
        return duracion.total_seconds() / 3600

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Activa" if self.esta_activa() else "Finalizada"
        return (
            f"Registro {self._numero_registro} - {estado}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Sala: {self._sala.get_numero()} - Cama: {self._cama.get_numero()}\n"
            f"Médico: {self._medico_responsable.get_nombre()}\n"
            f"Ingreso: {self._fecha_hora_ingreso.strftime('%Y-%m-%d %H:%M')}\n"
            f"Diagnóstico: {self._diagnostico_ingreso}"
        )
"""
Entidad Consulta - Consulta médica ambulatoria.

Representa una consulta médica con médico, paciente, motivo y diagnóstico.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional

from python_hospital.entidades.atencion.estado_atencion import EstadoAtencion

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.atencion.diagnostico import Diagnostico
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class Consulta:
    """Consulta médica ambulatoria."""

    _contador_consultas = 0

    def __init__(
            self,
            paciente: 'Paciente',
            medico: 'Medico',
            fecha: date,
            motivo: str
    ):
        """
        Inicializa una consulta médica.

        Args:
            paciente: Paciente consultante
            medico: Médico que atiende
            fecha: Fecha de la consulta
            motivo: Motivo de consulta
        """
        Consulta._contador_consultas += 1
        self._numero_consulta = f"C-{date.today().year}-{Consulta._contador_consultas:06d}"
        self._paciente = paciente
        self._medico = medico
        self._fecha = fecha
        self._motivo = motivo
        self._estado = EstadoAtencion.PROGRAMADA
        self._diagnostico: Optional['Diagnostico'] = None
        self._tratamiento: Optional['Tratamiento'] = None
        self._observaciones: Optional[str] = None

    def get_numero_consulta(self) -> str:
        """Retorna el número de consulta."""
        return self._numero_consulta

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente."""
        return self._paciente

    def get_medico(self) -> 'Medico':
        """Retorna el médico."""
        return self._medico

    def get_fecha(self) -> date:
        """Retorna la fecha de la consulta."""
        return self._fecha

    def get_motivo(self) -> str:
        """Retorna el motivo de consulta."""
        return self._motivo

    def set_motivo(self, motivo: str) -> None:
        """Establece el motivo de consulta."""
        if not motivo or not motivo.strip():
            raise ValueError("El motivo no puede estar vacío")
        self._motivo = motivo

    def get_estado(self) -> EstadoAtencion:
        """Retorna el estado de la consulta."""
        return self._estado

    def iniciar(self) -> None:
        """Inicia la consulta."""
        if self._estado == EstadoAtencion.PROGRAMADA:
            self._estado = EstadoAtencion.EN_CURSO
        else:
            raise ValueError(f"No se puede iniciar consulta en estado {self._estado}")

    def finalizar(self) -> None:
        """Finaliza la consulta."""
        if self._estado == EstadoAtencion.EN_CURSO:
            self._estado = EstadoAtencion.FINALIZADA
        else:
            raise ValueError(f"No se puede finalizar consulta en estado {self._estado}")

    def cancelar(self) -> None:
        """Cancela la consulta."""
        if self._estado == EstadoAtencion.PROGRAMADA:
            self._estado = EstadoAtencion.CANCELADA
        else:
            raise ValueError(f"Solo se pueden cancelar consultas programadas")

    def get_diagnostico(self) -> Optional['Diagnostico']:
        """Retorna el diagnóstico."""
        return self._diagnostico

    def set_diagnostico(self, diagnostico: 'Diagnostico') -> None:
        """Establece el diagnóstico."""
        self._diagnostico = diagnostico

    def get_tratamiento(self) -> Optional['Tratamiento']:
        """Retorna el tratamiento."""
        return self._tratamiento

    def set_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """Establece el tratamiento."""
        self._tratamiento = tratamiento

    def get_observaciones(self) -> Optional[str]:
        """Retorna las observaciones."""
        return self._observaciones

    def set_observaciones(self, observaciones: str) -> None:
        """Establece las observaciones."""
        self._observaciones = observaciones

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Consulta {self._numero_consulta} - {self._estado.value}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Médico: {self._medico.get_nombre()}\n"
            f"Fecha: {self._fecha}\n"
            f"Motivo: {self._motivo}"
        )
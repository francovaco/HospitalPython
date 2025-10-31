"""
Entidad PacienteAmbulatorio - Paciente de consulta externa.

Representa pacientes que reciben atención sin necesidad de internación.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional, List

from python_hospital.entidades.pacientes.paciente import Paciente

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.pacientes.obra_social import ObraSocial
    from python_hospital.entidades.atencion.consulta import Consulta


class PacienteAmbulatorio(Paciente):
    """Paciente de consulta externa."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            fecha_nacimiento: date,
            tipo_sangre: 'TipoSangre',
            obra_social: Optional['ObraSocial'] = None
    ):
        """
        Inicializa un paciente ambulatorio.

        Args:
            dni: DNI único del paciente
            nombre: Nombre completo
            fecha_nacimiento: Fecha de nacimiento
            tipo_sangre: Tipo sanguíneo
            obra_social: Obra social (opcional)
        """
        super().__init__(dni, nombre, fecha_nacimiento, tipo_sangre, obra_social)
        self._consultas: List['Consulta'] = []
        self._fecha_ultima_consulta: Optional[date] = None
        self._proxima_cita: Optional[date] = None

    def get_consultas(self) -> List['Consulta']:
        """Retorna copia de la lista de consultas."""
        return self._consultas.copy()

    def agregar_consulta(self, consulta: 'Consulta') -> None:
        """
        Agrega una consulta al historial.

        Args:
            consulta: Consulta a agregar
        """
        self._consultas.append(consulta)
        self._fecha_ultima_consulta = consulta.get_fecha()

    def get_fecha_ultima_consulta(self) -> Optional[date]:
        """Retorna la fecha de la última consulta."""
        return self._fecha_ultima_consulta

    def get_proxima_cita(self) -> Optional[date]:
        """Retorna la fecha de la próxima cita programada."""
        return self._proxima_cita

    def programar_proxima_cita(self, fecha: date) -> None:
        """
        Programa la próxima cita.

        Args:
            fecha: Fecha de la próxima cita

        Raises:
            ValueError: Si la fecha es pasada
        """
        if fecha < date.today():
            raise ValueError("La fecha de la cita no puede ser pasada")
        self._proxima_cita = fecha

    def cancelar_proxima_cita(self) -> None:
        """Cancela la próxima cita programada."""
        self._proxima_cita = None

    def __str__(self) -> str:
        """Retorna representación en string."""
        base = super().__str__()
        return f"{base} [Ambulatorio]"
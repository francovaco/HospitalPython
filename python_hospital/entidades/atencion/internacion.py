"""
Entidad Internacion - Internación hospitalaria.

Representa una internación con fechas, diagnóstico y evolución.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.infraestructura.cama import Cama
    from python_hospital.entidades.infraestructura.sala import Sala


class Internacion:
    """Internación hospitalaria."""

    def __init__(
            self,
            paciente: 'PacienteInternado',
            medico_responsable: 'Medico',
            diagnostico_ingreso: str,
            fecha_ingreso: date
    ):
        """
        Inicializa una internación.

        Args:
            paciente: Paciente internado
            medico_responsable: Médico responsable
            diagnostico_ingreso: Diagnóstico de ingreso
            fecha_ingreso: Fecha de ingreso
        """
        self._paciente = paciente
        self._medico_responsable = medico_responsable
        self._diagnostico_ingreso = diagnostico_ingreso
        self._fecha_ingreso = fecha_ingreso
        self._fecha_egreso: Optional[date] = None
        self._cama: Optional['Cama'] = None
        self._sala: Optional['Sala'] = None
        self._resumen_alta: Optional[str] = None

    def get_paciente(self) -> 'PacienteInternado':
        """Retorna el paciente."""
        return self._paciente

    def get_medico_responsable(self) -> 'Medico':
        """Retorna el médico responsable."""
        return self._medico_responsable

    def set_medico_responsable(self, medico: 'Medico') -> None:
        """Establece el médico responsable."""
        self._medico_responsable = medico

    def get_diagnostico_ingreso(self) -> str:
        """Retorna el diagnóstico de ingreso."""
        return self._diagnostico_ingreso

    def get_fecha_ingreso(self) -> date:
        """Retorna la fecha de ingreso."""
        return self._fecha_ingreso

    def get_fecha_egreso(self) -> Optional[date]:
        """Retorna la fecha de egreso."""
        return self._fecha_egreso

    def get_cama(self) -> Optional['Cama']:
        """Retorna la cama asignada."""
        return self._cama

    def asignar_cama(self, cama: 'Cama', sala: 'Sala') -> None:
        """
        Asigna una cama y sala a la internación.

        Args:
            cama: Cama a asignar
            sala: Sala donde está la cama
        """
        self._cama = cama
        self._sala = sala

    def get_sala(self) -> Optional['Sala']:
        """Retorna la sala asignada."""
        return self._sala

    def get_resumen_alta(self) -> Optional[str]:
        """Retorna el resumen de alta."""
        return self._resumen_alta

    def dar_alta(self, fecha_egreso: date, resumen_alta: str) -> None:
        """
        Registra el alta del paciente.

        Args:
            fecha_egreso: Fecha de egreso
            resumen_alta: Resumen de alta

        Raises:
            ValueError: Si fecha de egreso es anterior al ingreso
        """
        if fecha_egreso < self._fecha_ingreso:
            raise ValueError("La fecha de egreso no puede ser anterior al ingreso")

        self._fecha_egreso = fecha_egreso
        self._resumen_alta = resumen_alta

    def esta_activa(self) -> bool:
        """Verifica si la internación está activa."""
        return self._fecha_egreso is None

    def calcular_dias_internacion(self) -> int:
        """
        Calcula los días de internación.

        Returns:
            Días de internación (hasta hoy si no hay egreso)
        """
        fecha_fin = self._fecha_egreso if self._fecha_egreso else date.today()
        return (fecha_fin - self._fecha_ingreso).days

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Activa" if self.esta_activa() else "Finalizada"
        dias = self.calcular_dias_internacion()
        sala_str = f" - Sala {self._sala.get_numero()}" if self._sala else ""

        return (
            f"Internación {estado}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Médico: {self._medico_responsable.get_nombre()}\n"
            f"Diagnóstico: {self._diagnostico_ingreso}\n"
            f"Ingreso: {self._fecha_ingreso}{sala_str}\n"
            f"Días internación: {dias}"
        )
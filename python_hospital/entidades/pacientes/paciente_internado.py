"""
Entidad PacienteInternado - Paciente con internación hospitalaria.

Representa pacientes que requieren internación con cama asignada.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional, List

from python_hospital.entidades.pacientes.paciente import Paciente

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.pacientes.obra_social import ObraSocial
    from python_hospital.entidades.infraestructura.cama import Cama
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class PacienteInternado(Paciente):
    """Paciente con internación hospitalaria."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            fecha_nacimiento: date,
            tipo_sangre: 'TipoSangre',
            obra_social: Optional['ObraSocial'],
            fecha_ingreso: date,
            diagnostico_ingreso: str
    ):
        """
        Inicializa un paciente internado.

        Args:
            dni: DNI único del paciente
            nombre: Nombre completo
            fecha_nacimiento: Fecha de nacimiento
            tipo_sangre: Tipo sanguíneo
            obra_social: Obra social (opcional)
            fecha_ingreso: Fecha de ingreso a internación
            diagnostico_ingreso: Diagnóstico de ingreso

        Raises:
            ValueError: Si fecha de ingreso es futura
        """
        super().__init__(dni, nombre, fecha_nacimiento, tipo_sangre, obra_social)

        if fecha_ingreso > date.today():
            raise ValueError("La fecha de ingreso no puede ser futura")

        self._fecha_ingreso = fecha_ingreso
        self._diagnostico_ingreso = diagnostico_ingreso
        self._cama_asignada: Optional['Cama'] = None
        self._sala_asignada: Optional['Sala'] = None
        self._tratamientos_activos: List['Tratamiento'] = []
        self._fecha_egreso: Optional[date] = None

    def get_fecha_ingreso(self) -> date:
        """Retorna la fecha de ingreso."""
        return self._fecha_ingreso

    def get_diagnostico_ingreso(self) -> str:
        """Retorna el diagnóstico de ingreso."""
        return self._diagnostico_ingreso

    def set_diagnostico_ingreso(self, diagnostico: str) -> None:
        """Establece el diagnóstico de ingreso."""
        if not diagnostico or not diagnostico.strip():
            raise ValueError("El diagnóstico no puede estar vacío")
        self._diagnostico_ingreso = diagnostico

    def get_cama_asignada(self) -> Optional['Cama']:
        """Retorna la cama asignada."""
        return self._cama_asignada

    def asignar_cama(self, cama: 'Cama') -> None:
        """
        Asigna una cama al paciente.

        Args:
            cama: Cama a asignar
        """
        self._cama_asignada = cama

    def liberar_cama(self) -> None:
        """Libera la cama asignada."""
        self._cama_asignada = None

    def get_sala_asignada(self) -> Optional['Sala']:
        """Retorna la sala asignada."""
        return self._sala_asignada

    def asignar_sala(self, sala: 'Sala') -> None:
        """
        Asigna una sala al paciente.

        Args:
            sala: Sala a asignar
        """
        self._sala_asignada = sala

    def get_tratamientos_activos(self) -> List['Tratamiento']:
        """Retorna copia de la lista de tratamientos activos."""
        return self._tratamientos_activos.copy()

    def agregar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Agrega un tratamiento activo.

        Args:
            tratamiento: Tratamiento a agregar
        """
        self._tratamientos_activos.append(tratamiento)

    def get_fecha_egreso(self) -> Optional[date]:
        """Retorna la fecha de egreso."""
        return self._fecha_egreso

    def registrar_egreso(self, fecha: date) -> None:
        """
        Registra la fecha de egreso.

        Args:
            fecha: Fecha de egreso

        Raises:
            ValueError: Si fecha es anterior al ingreso
        """
        if fecha < self._fecha_ingreso:
            raise ValueError("La fecha de egreso no puede ser anterior al ingreso")
        self._fecha_egreso = fecha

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
        base = super().__str__()
        sala = f" - Sala {self._sala_asignada.get_numero()}" if self._sala_asignada else ""
        return f"{base} [Internado]{sala}"
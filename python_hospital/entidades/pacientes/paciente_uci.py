"""
Entidad PacienteUCI - Paciente en Unidad de Cuidados Intensivos.

Representa pacientes críticos que requieren monitoreo continuo.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional, List

from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.pacientes.obra_social import ObraSocial
    from python_hospital.entidades.infraestructura.equipamiento_medico import EquipamientoMedico


class PacienteUCI(PacienteInternado):
    """Paciente en Unidad de Cuidados Intensivos."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            fecha_nacimiento: date,
            tipo_sangre: 'TipoSangre',
            obra_social: Optional['ObraSocial'],
            fecha_ingreso: date,
            diagnostico_ingreso: str,
            nivel_gravedad: int,
            requiere_ventilacion: bool = False
    ):
        """
        Inicializa un paciente de UCI.

        Args:
            dni: DNI único del paciente
            nombre: Nombre completo
            fecha_nacimiento: Fecha de nacimiento
            tipo_sangre: Tipo sanguíneo
            obra_social: Obra social (opcional)
            fecha_ingreso: Fecha de ingreso a UCI
            diagnostico_ingreso: Diagnóstico de ingreso
            nivel_gravedad: Nivel de gravedad (1-10)
            requiere_ventilacion: Si requiere ventilación mecánica

        Raises:
            ValueError: Si nivel de gravedad no está entre 1 y 10
        """
        super().__init__(
            dni, nombre, fecha_nacimiento, tipo_sangre,
            obra_social, fecha_ingreso, diagnostico_ingreso
        )

        if not 1 <= nivel_gravedad <= 10:
            raise ValueError("El nivel de gravedad debe estar entre 1 y 10")

        self._nivel_gravedad = nivel_gravedad
        self._requiere_ventilacion = requiere_ventilacion
        self._equipamiento_asignado: List['EquipamientoMedico'] = []
        self._monitoreo_activo = True

    def get_nivel_gravedad(self) -> int:
        """Retorna el nivel de gravedad."""
        return self._nivel_gravedad

    def set_nivel_gravedad(self, nivel: int) -> None:
        """
        Establece el nivel de gravedad.

        Args:
            nivel: Nivel de gravedad (1-10)

        Raises:
            ValueError: Si nivel no está entre 1 y 10
        """
        if not 1 <= nivel <= 10:
            raise ValueError("El nivel de gravedad debe estar entre 1 y 10")
        self._nivel_gravedad = nivel

    def requiere_ventilacion(self) -> bool:
        """Retorna si requiere ventilación mecánica."""
        return self._requiere_ventilacion

    def get_requiere_ventilacion(self) -> bool:
        """Retorna si requiere ventilación mecánica (alias de requiere_ventilacion)."""
        return self._requiere_ventilacion

    def set_requiere_ventilacion(self, requiere: bool) -> None:
        """Establece si requiere ventilación mecánica."""
        self._requiere_ventilacion = requiere

    def get_equipamiento_asignado(self) -> List['EquipamientoMedico']:
        """Retorna copia de la lista de equipamiento asignado."""
        return self._equipamiento_asignado.copy()

    def asignar_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Asigna equipamiento médico al paciente.

        Args:
            equipo: Equipamiento a asignar
        """
        if equipo not in self._equipamiento_asignado:
            self._equipamiento_asignado.append(equipo)

    def remover_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Remueve equipamiento médico del paciente.

        Args:
            equipo: Equipamiento a remover
        """
        if equipo in self._equipamiento_asignado:
            self._equipamiento_asignado.remove(equipo)

    def tiene_monitoreo_activo(self) -> bool:
        """Retorna si el paciente tiene monitoreo activo."""
        return self._monitoreo_activo

    def activar_monitoreo(self) -> None:
        """Activa el monitoreo continuo."""
        self._monitoreo_activo = True

    def desactivar_monitoreo(self) -> None:
        """Desactiva el monitoreo continuo."""
        self._monitoreo_activo = False

    def __str__(self) -> str:
        """Retorna representación en string."""
        base = super().__str__()
        vent = " [Ventilación]" if self._requiere_ventilacion else ""
        return f"{base.replace('[Internado]', '[UCI]')} - Gravedad {self._nivel_gravedad}/10{vent}"
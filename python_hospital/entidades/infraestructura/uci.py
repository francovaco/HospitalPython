"""
Entidad UCI - Unidad de Cuidados Intensivos.

Representa una UCI especializada con equipamiento crítico y ratios de personal.
"""

from typing import TYPE_CHECKING, List

from python_hospital.entidades.infraestructura.sala import Sala
from python_hospital.entidades.infraestructura.tipo_sala import TipoSala
from constantes import CAMAS_POR_UCI, RATIO_ENFERMERO_PACIENTE_UCI

if TYPE_CHECKING:
    from python_hospital.entidades.infraestructura.cama import Cama
    from python_hospital.entidades.infraestructura.equipamiento_medico import EquipamientoMedico
    from python_hospital.entidades.personal.enfermero import Enfermero


class UCI(Sala):
    """Unidad de Cuidados Intensivos."""

    def __init__(
            self,
            numero: str,
            nombre: str,
            piso: int,
            capacidad: int = CAMAS_POR_UCI,
            nivel_complejidad: str = "III"
    ):
        """
        Inicializa una UCI.

        Args:
            numero: Número único de UCI
            nombre: Nombre de la UCI
            piso: Piso donde está ubicada
            capacidad: Capacidad de camas (default 8)
            nivel_complejidad: Nivel de complejidad (I, II, III)

        Raises:
            ValueError: Si nivel de complejidad no es válido
        """
        niveles_validos = ["I", "II", "III"]
        if nivel_complejidad not in niveles_validos:
            raise ValueError(f"Nivel de complejidad debe ser uno de: {niveles_validos}")

        super().__init__(numero, nombre, TipoSala.UCI, piso, capacidad)
        self._nivel_complejidad = nivel_complejidad
        self._equipamiento_critico: List['EquipamientoMedico'] = []
        self._enfermeros_asignados: List['Enfermero'] = []

    def get_nivel_complejidad(self) -> str:
        """Retorna el nivel de complejidad."""
        return self._nivel_complejidad

    def get_equipamiento_critico(self) -> List['EquipamientoMedico']:
        """Retorna copia de la lista de equipamiento crítico."""
        return self._equipamiento_critico.copy()

    def agregar_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Agrega equipamiento crítico a la UCI.

        Args:
            equipo: Equipamiento a agregar
        """
        if equipo not in self._equipamiento_critico:
            self._equipamiento_critico.append(equipo)

    def remover_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Remueve equipamiento de la UCI.

        Args:
            equipo: Equipamiento a remover
        """
        if equipo in self._equipamiento_critico:
            self._equipamiento_critico.remove(equipo)

    def get_enfermeros_asignados(self) -> List['Enfermero']:
        """Retorna copia de la lista de enfermeros asignados."""
        return self._enfermeros_asignados.copy()

    def asignar_enfermero(self, enfermero: 'Enfermero') -> None:
        """
        Asigna un enfermero a la UCI.

        Args:
            enfermero: Enfermero a asignar
        """
        if enfermero not in self._enfermeros_asignados:
            self._enfermeros_asignados.append(enfermero)

    def remover_enfermero(self, enfermero: 'Enfermero') -> None:
        """
        Remueve un enfermero de la UCI.

        Args:
            enfermero: Enfermero a remover
        """
        if enfermero in self._enfermeros_asignados:
            self._enfermeros_asignados.remove(enfermero)

    def validar_ratio_enfermeros(self) -> bool:
        """
        Valida que el ratio enfermero/paciente sea adecuado.

        Returns:
            True si el ratio es correcto, False si no
        """
        pacientes_ocupados = self.contar_camas_ocupadas()
        if pacientes_ocupados == 0:
            return True

        enfermeros_necesarios = (pacientes_ocupados + RATIO_ENFERMERO_PACIENTE_UCI - 1) // RATIO_ENFERMERO_PACIENTE_UCI
        return len(self._enfermeros_asignados) >= enfermeros_necesarios

    def __str__(self) -> str:
        """Retorna representación en string."""
        base = super().__str__()
        ratio_ok = "OK" if self.validar_ratio_enfermeros() else "INSUFICIENTE"

        return (
            f"{base}\n"
            f"  Nivel complejidad: {self._nivel_complejidad}\n"
            f"  Equipamiento: {len(self._equipamiento_critico)} unidades\n"
            f"  Enfermeros: {len(self._enfermeros_asignados)} ({ratio_ok})"
        )
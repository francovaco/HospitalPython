"""
Entidad Cama - Cama hospitalaria.

Representa una cama con estados de disponibilidad y paciente asignado.
"""

from enum import Enum
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado
    from python_hospital.entidades.infraestructura.sala import Sala


class EstadoCama(Enum):
    """Estados posibles de una cama."""

    DISPONIBLE = "Disponible"
    OCUPADA = "Ocupada"
    MANTENIMIENTO = "Mantenimiento"
    LIMPIEZA = "Limpieza"

    def __str__(self) -> str:
        """Retorna representación en string del estado."""
        return self.value


class Cama:
    """Cama hospitalaria."""

    def __init__(
            self,
            numero: str,
            sala: 'Sala'
    ):
        """
        Inicializa una cama.

        Args:
            numero: Número único de cama
            sala: Sala donde está ubicada
        """
        self._numero = numero
        self._sala = sala
        self._estado = EstadoCama.DISPONIBLE
        self._paciente_actual: Optional['PacienteInternado'] = None

    def get_numero(self) -> str:
        """Retorna el número de cama."""
        return self._numero

    def get_sala(self) -> 'Sala':
        """Retorna la sala donde está la cama."""
        return self._sala

    def get_estado(self) -> EstadoCama:
        """Retorna el estado de la cama."""
        return self._estado

    def get_paciente_actual(self) -> Optional['PacienteInternado']:
        """Retorna el paciente actual."""
        return self._paciente_actual

    def esta_disponible(self) -> bool:
        """Verifica si la cama está disponible."""
        return self._estado == EstadoCama.DISPONIBLE

    def esta_ocupada(self) -> bool:
        """Verifica si la cama está ocupada."""
        return self._estado == EstadoCama.OCUPADA

    def asignar_paciente(self, paciente: 'PacienteInternado') -> None:
        """
        Asigna un paciente a la cama.

        Args:
            paciente: Paciente a asignar

        Raises:
            ValueError: Si la cama no está disponible
        """
        if not self.esta_disponible():
            raise ValueError(f"La cama no está disponible. Estado actual: {self._estado.value}")

        self._paciente_actual = paciente
        self._estado = EstadoCama.OCUPADA

    def liberar(self) -> None:
        """
        Libera la cama.

        Raises:
            ValueError: Si la cama no está ocupada
        """
        if not self.esta_ocupada():
            raise ValueError("La cama no está ocupada")

        self._paciente_actual = None
        self._estado = EstadoCama.LIMPIEZA

    def marcar_como_disponible(self) -> None:
        """Marca la cama como disponible después de limpieza."""
        if self._estado == EstadoCama.LIMPIEZA:
            self._estado = EstadoCama.DISPONIBLE
        else:
            raise ValueError("Solo se puede marcar como disponible después de limpieza")

    def poner_en_mantenimiento(self) -> None:
        """
        Pone la cama en mantenimiento.

        Raises:
            ValueError: Si la cama está ocupada
        """
        if self.esta_ocupada():
            raise ValueError("No se puede poner en mantenimiento una cama ocupada")

        self._estado = EstadoCama.MANTENIMIENTO

    def finalizar_mantenimiento(self) -> None:
        """Finaliza el mantenimiento de la cama."""
        if self._estado == EstadoCama.MANTENIMIENTO:
            self._estado = EstadoCama.DISPONIBLE
        else:
            raise ValueError("La cama no está en mantenimiento")

    def __str__(self) -> str:
        """Retorna representación en string."""
        paciente_str = f" - {self._paciente_actual.get_nombre()}" if self._paciente_actual else ""
        return (
            f"Cama {self._numero} ({self._sala.get_numero()})\n"
            f"  Estado: {self._estado.value}{paciente_str}"
        )
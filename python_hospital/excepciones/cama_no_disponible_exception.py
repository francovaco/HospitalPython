"""
Excepción de cama no disponible.

Se lanza cuando se intenta asignar una cama que no está disponible.
"""

from typing import TYPE_CHECKING, Optional
from python_hospital.excepciones.hospital_exception import HospitalException

if TYPE_CHECKING:
    from python_hospital.entidades.infraestructura.cama import Cama, EstadoCama


class CamaNoDisponibleException(HospitalException):
    """Excepción cuando una cama no está disponible."""

    def __init__(
            self,
            cama: 'Cama',
            estado_actual: 'EstadoCama',
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de cama no disponible.

        Args:
            cama: Cama que no está disponible
            estado_actual: Estado actual de la cama
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = (
            f"La cama {cama.get_numero()} no está disponible. "
            f"Estado actual: {estado_actual.value}"
        )
        mensaje_tecnico = (
            f"Intento de asignar cama {cama.get_numero()} "
            f"en sala {cama.get_sala().get_numero()} "
            f"con estado {estado_actual.value}"
        )

        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._cama = cama
        self._estado_actual = estado_actual

    def get_cama(self) -> 'Cama':
        """
        Retorna la cama involucrada.

        Returns:
            Cama que no está disponible
        """
        return self._cama

    def get_estado_cama(self) -> 'EstadoCama':
        """
        Retorna el estado actual de la cama.

        Returns:
            Estado actual de la cama
        """
        return self._estado_actual

    def get_numero_cama(self) -> str:
        """
        Retorna el número de cama.

        Returns:
            Número de cama
        """
        return self._cama.get_numero()

    def get_sala(self) -> str:
        """
        Retorna el número de sala.

        Returns:
            Número de sala donde está la cama
        """
        return self._cama.get_sala().get_numero()
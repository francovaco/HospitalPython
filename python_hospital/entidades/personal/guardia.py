"""
Entidad Guardia - Guardia médica programada.

Representa una guardia médica con médico asignado y turno específico.
"""

from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.personal.turno import Turno
    from python_hospital.entidades.personal.especialidad import Especialidad


class Guardia:
    """Guardia médica programada."""

    def __init__(
            self,
            fecha: date,
            turno: 'Turno',
            medico: 'Medico',
            especialidad_requerida: 'Especialidad'
    ):
        """
        Inicializa una guardia médica.

        Args:
            fecha: Fecha de la guardia
            turno: Turno de la guardia
            medico: Médico de guardia
            especialidad_requerida: Especialidad requerida

        Raises:
            ValueError: Si la especialidad del médico no coincide
        """
        if medico.get_especialidad() != especialidad_requerida:
            raise ValueError(
                f"El médico debe tener la especialidad {especialidad_requerida}"
            )

        self._fecha = fecha
        self._turno = turno
        self._medico = medico
        self._especialidad_requerida = especialidad_requerida
        self._activa = True

    def get_fecha(self) -> date:
        """Retorna la fecha de la guardia."""
        return self._fecha

    def get_turno(self) -> 'Turno':
        """Retorna el turno de la guardia."""
        return self._turno

    def get_medico(self) -> 'Medico':
        """Retorna el médico de guardia."""
        return self._medico

    def get_especialidad_requerida(self) -> 'Especialidad':
        """Retorna la especialidad requerida."""
        return self._especialidad_requerida

    def esta_activa(self) -> bool:
        """Retorna si la guardia está activa."""
        return self._activa

    def finalizar(self) -> None:
        """Finaliza la guardia."""
        self._activa = False

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Activa" if self._activa else "Finalizada"
        return (
            f"Guardia {self._fecha} - {self._turno.value} "
            f"({self._especialidad_requerida}) - {estado}\n"
            f"  Médico: {self._medico.get_nombre()}"
        )
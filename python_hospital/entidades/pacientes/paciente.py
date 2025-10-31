"""
Entidad Paciente - Clase base abstracta para todos los pacientes.

Define la interfaz común para todos los tipos de pacientes del sistema.
"""

from abc import ABC
from datetime import date
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.pacientes.obra_social import ObraSocial
    from python_hospital.entidades.administracion.historia_clinica import HistoriaClinica


class Paciente(ABC):
    """Clase base abstracta para todos los pacientes."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            fecha_nacimiento: date,
            tipo_sangre: 'TipoSangre',
            obra_social: Optional['ObraSocial'] = None
    ):
        """
        Inicializa un paciente.

        Args:
            dni: DNI único del paciente
            nombre: Nombre completo
            fecha_nacimiento: Fecha de nacimiento
            tipo_sangre: Tipo sanguíneo
            obra_social: Obra social (opcional)

        Raises:
            ValueError: Si DNI no es positivo o fecha de nacimiento inválida
        """
        if dni <= 0:
            raise ValueError("El DNI debe ser un número positivo")
        if fecha_nacimiento > date.today():
            raise ValueError("La fecha de nacimiento no puede ser futura")

        self._dni = dni
        self._nombre = nombre
        self._fecha_nacimiento = fecha_nacimiento
        self._tipo_sangre = tipo_sangre
        self._obra_social = obra_social
        self._historia_clinica: Optional['HistoriaClinica'] = None

    def get_dni(self) -> int:
        """Retorna el DNI del paciente."""
        return self._dni

    def get_nombre(self) -> str:
        """Retorna el nombre del paciente."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre del paciente."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_fecha_nacimiento(self) -> date:
        """Retorna la fecha de nacimiento."""
        return self._fecha_nacimiento

    def get_tipo_sangre(self) -> 'TipoSangre':
        """Retorna el tipo de sangre."""
        return self._tipo_sangre

    def set_tipo_sangre(self, tipo_sangre: 'TipoSangre') -> None:
        """Establece el tipo de sangre."""
        self._tipo_sangre = tipo_sangre

    def get_obra_social(self) -> Optional['ObraSocial']:
        """Retorna la obra social."""
        return self._obra_social

    def set_obra_social(self, obra_social: Optional['ObraSocial']) -> None:
        """Establece la obra social."""
        self._obra_social = obra_social

    def tiene_obra_social(self) -> bool:
        """Verifica si el paciente tiene obra social."""
        return self._obra_social is not None

    def get_historia_clinica(self) -> Optional['HistoriaClinica']:
        """Retorna la historia clínica."""
        return self._historia_clinica

    def set_historia_clinica(self, historia: 'HistoriaClinica') -> None:
        """Establece la historia clínica."""
        self._historia_clinica = historia

    def calcular_edad(self) -> int:
        """Calcula la edad actual del paciente en años."""
        hoy = date.today()
        edad = hoy.year - self._fecha_nacimiento.year
        if (hoy.month, hoy.day) < (self._fecha_nacimiento.month, self._fecha_nacimiento.day):
            edad -= 1
        return edad

    def __str__(self) -> str:
        """Retorna representación en string."""
        obra = f" - {self._obra_social.get_nombre()}" if self._obra_social else ""
        return f"{self._nombre} (DNI: {self._dni}){obra}"
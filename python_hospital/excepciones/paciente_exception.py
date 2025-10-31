"""
Excepciones relacionadas con pacientes.

Define excepciones específicas para operaciones con pacientes.
"""

from typing import Optional
from python_hospital.excepciones.hospital_exception import HospitalException


class PacienteException(HospitalException):
    """Excepción base para errores relacionados con pacientes."""

    def __init__(
            self,
            dni_paciente: int,
            mensaje_usuario: str,
            mensaje_tecnico: Optional[str] = None,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa una excepción de paciente.

        Args:
            dni_paciente: DNI del paciente involucrado
            mensaje_usuario: Mensaje para el usuario
            mensaje_tecnico: Mensaje técnico (opcional)
            causa: Excepción causa (opcional)
        """
        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._dni_paciente = dni_paciente

    def get_dni_paciente(self) -> int:
        """
        Retorna el DNI del paciente.

        Returns:
            DNI del paciente
        """
        return self._dni_paciente


class PacienteNoEncontradoException(PacienteException):
    """Excepción cuando no se encuentra un paciente."""

    def __init__(self, dni_paciente: int):
        """
        Inicializa excepción de paciente no encontrado.

        Args:
            dni_paciente: DNI del paciente buscado
        """
        mensaje_usuario = f"No se encontró paciente con DNI {dni_paciente}"
        mensaje_tecnico = f"Paciente con DNI {dni_paciente} no existe en el sistema"
        super().__init__(dni_paciente, mensaje_usuario, mensaje_tecnico)


class PacienteDuplicadoException(PacienteException):
    """Excepción cuando se intenta crear un paciente duplicado."""

    def __init__(self, dni_paciente: int):
        """
        Inicializa excepción de paciente duplicado.

        Args:
            dni_paciente: DNI del paciente duplicado
        """
        mensaje_usuario = f"Ya existe un paciente con DNI {dni_paciente}"
        mensaje_tecnico = f"Intento de crear paciente duplicado con DNI {dni_paciente}"
        super().__init__(dni_paciente, mensaje_usuario, mensaje_tecnico)
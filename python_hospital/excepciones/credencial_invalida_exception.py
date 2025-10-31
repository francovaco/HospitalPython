"""
Excepción de credencial inválida.

Se lanza cuando un profesional no tiene credenciales válidas para realizar una operación.
"""

from typing import Optional
from python_hospital.excepciones.hospital_exception import HospitalException


class CredencialInvalidaException(HospitalException):
    """Excepción cuando las credenciales de un profesional no son válidas."""

    def __init__(
            self,
            nombre_profesional: str,
            numero_matricula: str,
            motivo: str = "Matrícula suspendida o inválida",
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de credencial inválida.

        Args:
            nombre_profesional: Nombre del profesional
            numero_matricula: Número de matrícula
            motivo: Motivo de invalidez
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = (
            f"El profesional {nombre_profesional} no puede realizar esta operación. "
            f"Motivo: {motivo}"
        )
        mensaje_tecnico = (
            f"Credenciales inválidas para profesional {nombre_profesional} "
            f"con matrícula {numero_matricula}. Motivo: {motivo}"
        )

        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._nombre_profesional = nombre_profesional
        self._numero_matricula = numero_matricula
        self._motivo = motivo

    def get_nombre_profesional(self) -> str:
        """
        Retorna el nombre del profesional.

        Returns:
            Nombre del profesional
        """
        return self._nombre_profesional

    def get_numero_matricula(self) -> str:
        """
        Retorna el número de matrícula.

        Returns:
            Número de matrícula
        """
        return self._numero_matricula

    def get_motivo(self) -> str:
        """
        Retorna el motivo de invalidez.

        Returns:
            Motivo por el cual las credenciales no son válidas
        """
        return self._motivo


class MatriculaSuspendidaException(CredencialInvalidaException):
    """Excepción específica cuando la matrícula está suspendida."""

    def __init__(
            self,
            nombre_profesional: str,
            numero_matricula: str,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de matrícula suspendida.

        Args:
            nombre_profesional: Nombre del profesional
            numero_matricula: Número de matrícula
            causa: Excepción causa (opcional)
        """
        super().__init__(
            nombre_profesional,
            numero_matricula,
            "Matrícula suspendida",
            causa
        )


class MatriculaVencidaException(CredencialInvalidaException):
    """Excepción específica cuando la matrícula está vencida."""

    def __init__(
            self,
            nombre_profesional: str,
            numero_matricula: str,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de matrícula vencida.

        Args:
            nombre_profesional: Nombre del profesional
            numero_matricula: Número de matrícula
            causa: Excepción causa (opcional)
        """
        super().__init__(
            nombre_profesional,
            numero_matricula,
            "Matrícula vencida",
            causa
        )
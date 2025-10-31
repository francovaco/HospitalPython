"""
Excepción base del sistema hospitalario.

Clase base para todas las excepciones de dominio del sistema.
"""

from typing import Optional


class HospitalException(Exception):
    """Excepción base para errores del sistema hospitalario."""

    def __init__(
            self,
            mensaje_usuario: str,
            mensaje_tecnico: Optional[str] = None,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa una excepción hospitalaria.

        Args:
            mensaje_usuario: Mensaje para mostrar al usuario final
            mensaje_tecnico: Mensaje técnico para logs (opcional)
            causa: Excepción original que causó este error (opcional)
        """
        super().__init__(mensaje_usuario)
        self._mensaje_usuario = mensaje_usuario
        self._mensaje_tecnico = mensaje_tecnico or mensaje_usuario
        self._causa = causa

    def get_user_message(self) -> str:
        """
        Retorna el mensaje para el usuario.

        Returns:
            Mensaje amigable para el usuario
        """
        return self._mensaje_usuario

    def get_technical_message(self) -> str:
        """
        Retorna el mensaje técnico para logs.

        Returns:
            Mensaje técnico detallado
        """
        return self._mensaje_tecnico

    def get_causa(self) -> Optional[Exception]:
        """
        Retorna la excepción original que causó este error.

        Returns:
            Excepción causa o None
        """
        return self._causa

    def get_full_message(self) -> str:
        """
        Retorna el mensaje completo con detalles técnicos.

        Returns:
            Mensaje completo para debugging
        """
        mensaje = f"Error: {self._mensaje_usuario}\n"
        mensaje += f"Detalles técnicos: {self._mensaje_tecnico}"

        if self._causa:
            mensaje += f"\nCausa original: {str(self._causa)}"

        return mensaje

    def __str__(self) -> str:
        """Retorna representación en string."""
        return self._mensaje_usuario
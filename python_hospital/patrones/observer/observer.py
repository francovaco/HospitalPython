"""
Interfaz Observer genérica.

Define la interfaz para objetos que observan cambios en un Observable.
"""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar('T')


class Observer(Generic[T], ABC):
    """Interfaz para observadores tipo-seguros."""

    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """
        Método llamado cuando el Observable notifica un cambio.

        Args:
            evento: Valor del evento notificado (tipo T)
        """
        pass
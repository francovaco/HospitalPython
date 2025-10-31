"""
Clase Observable genérica.

Implementa el patrón Observable para notificar cambios a múltiples observadores.
"""

from abc import ABC
from typing import Generic, TypeVar, List

from python_hospital.patrones.observer.observer import Observer

T = TypeVar('T')


class Observable(Generic[T], ABC):
    """Clase base para objetos observables tipo-seguros."""

    def __init__(self):
        """Inicializa un observable sin observadores."""
        self._observadores: List[Observer[T]] = []

    def agregar_observador(self, observador: Observer[T]) -> None:
        """
        Agrega un observador a la lista.

        Args:
            observador: Observador a agregar
        """
        if observador not in self._observadores:
            self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """
        Elimina un observador de la lista.

        Args:
            observador: Observador a eliminar
        """
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """
        Notifica a todos los observadores con el evento.

        Args:
            evento: Valor del evento a notificar (tipo T)
        """
        for observador in self._observadores:
            observador.actualizar(evento)

    def contar_observadores(self) -> int:
        """
        Retorna la cantidad de observadores suscritos.

        Returns:
            Número de observadores
        """
        return len(self._observadores)
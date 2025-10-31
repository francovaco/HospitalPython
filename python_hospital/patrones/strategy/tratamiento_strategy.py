"""
Patrón Strategy: TratamientoStrategy

Este módulo define la interfaz Strategy para algoritmos de tratamiento intercambiables.
Permite implementar diferentes protocolos de atención según el tipo de paciente.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class TratamientoStrategy(ABC):
    """
    Interfaz Strategy para algoritmos de tratamiento.

    Define el contrato que deben cumplir todas las estrategias concretas
    de tratamiento (Ambulatorio, Internación, Intensivo).

    Cada estrategia implementa:
    - Aplicación del tratamiento según protocolo específico
    - Validación de medicamentos según cantidades permitidas
    - Frecuencia de seguimiento requerida
    """

    @abstractmethod
    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento según la estrategia específica.

        Este método encapsula el algoritmo de aplicación del tratamiento,
        incluyendo validaciones, indicaciones y protocolos específicos.

        Args:
            tratamiento: Tratamiento a aplicar

        Raises:
            ValueError: Si el tratamiento no cumple con el protocolo
        """
        pass

    @abstractmethod
    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida la cantidad de medicamentos según protocolo.

        Cada tipo de tratamiento tiene límites específicos:
        - Ambulatorio: 1-2 medicamentos
        - Internación: 3-5 medicamentos
        - Intensivo: 5-10 medicamentos

        Args:
            tratamiento: Tratamiento a validar

        Returns:
            True si la cantidad de medicamentos es válida, False si no
        """
        pass

    @abstractmethod
    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Retorna la frecuencia de seguimiento requerida.

        Define con qué frecuencia debe evaluarse el paciente:
        - Ambulatorio: "Semanal"
        - Internación: "Diario"
        - Intensivo: "Continuo"

        Returns:
            Descripción de la frecuencia de seguimiento
        """
        pass
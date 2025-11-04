"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/observer
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/observer/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: evento_critico.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/observer/evento_critico.py
# ================================================================================

"""
EventoCritico - Eventos inmutables para el sistema de alertas

Este módulo define la estructura de eventos críticos generados por el
sistema de monitoreo de signos vitales en UCI.
"""

from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING, List, Any

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente


class NivelSeveridad(Enum):
    """
    Nivel de severidad de un evento crítico.

    Attributes:
        ADVERTENCIA: Evento que requiere atención pero no es inmediato
        CRITICO: Evento que requiere atención inmediata
        EMERGENCIA: Evento que representa riesgo vital inmediato
    """
    ADVERTENCIA = "Advertencia"
    CRITICO = "Crítico"
    EMERGENCIA = "Emergencia"


class TipoAlerta(Enum):
    """
    Tipo de alerta según el signo vital afectado.

    Attributes:
        TEMPERATURA: Alerta por temperatura corporal anormal
        PRESION: Alerta por presión arterial anormal
        FRECUENCIA: Alerta por frecuencia cardíaca anormal
    """
    TEMPERATURA = "Temperatura"
    PRESION = "Presión Arterial"
    FRECUENCIA = "Frecuencia Cardíaca"


class EventoCritico:
    """
    Evento crítico inmutable para alertas médicas.

    Encapsula toda la información de un evento crítico detectado por el
    sistema de monitoreo, incluyendo tipo, paciente, valores y personal notificado.

    Attributes:
        _timestamp: Momento exacto del evento (inmutable)
        _tipo_alerta: Tipo de alerta (temperatura, presión, frecuencia)
        _paciente: Paciente que generó la alerta
        _valor_critico: Valor del signo vital que disparó la alerta
        _nivel_severidad: Nivel de severidad del evento
        _personal_notificado: Lista de personal médico notificado
    """

    def __init__(
            self,
            tipo_alerta: TipoAlerta,
            paciente: 'Paciente',
            valor_critico: Any,
            nivel_severidad: NivelSeveridad,
            personal_notificado: List[Any]
    ):
        """
        Crea un nuevo evento crítico.

        Args:
            tipo_alerta: Tipo de alerta (temperatura, presión, frecuencia)
            paciente: Paciente afectado
            valor_critico: Valor del signo vital que disparó la alerta
            nivel_severidad: Nivel de severidad del evento
            personal_notificado: Lista de personal médico notificado

        Note:
            El timestamp se asigna automáticamente al momento de crear el evento.
            El objeto es inmutable después de la creación.
        """
        self._timestamp: datetime = datetime.now()
        self._tipo_alerta: TipoAlerta = tipo_alerta
        self._paciente: 'Paciente' = paciente
        self._valor_critico: Any = valor_critico
        self._nivel_severidad: NivelSeveridad = nivel_severidad
        # Defensive copy de la lista
        self._personal_notificado: List[Any] = personal_notificado.copy()

    # === GETTERS (sin setters - objeto inmutable) ===

    def get_timestamp(self) -> datetime:
        """
        Obtiene el timestamp del evento.

        Returns:
            Momento exacto en que ocurrió el evento
        """
        return self._timestamp

    def get_tipo_alerta(self) -> TipoAlerta:
        """
        Obtiene el tipo de alerta.

        Returns:
            Tipo de alerta (temperatura, presión, frecuencia)
        """
        return self._tipo_alerta

    def get_paciente(self) -> 'Paciente':
        """
        Obtiene el paciente afectado.

        Returns:
            Paciente que generó la alerta
        """
        return self._paciente

    def get_valor_critico(self) -> Any:
        """
        Obtiene el valor crítico que disparó la alerta.

        Returns:
            Valor del signo vital (float, int, tuple, etc.)
        """
        return self._valor_critico

    def get_nivel_severidad(self) -> NivelSeveridad:
        """
        Obtiene el nivel de severidad.

        Returns:
            Nivel de severidad del evento
        """
        return self._nivel_severidad

    def get_personal_notificado(self) -> List[Any]:
        """
        Obtiene la lista de personal notificado.

        Returns:
            Copia de la lista de personal médico notificado (defensive copy)
        """
        return self._personal_notificado.copy()

    # === UTILIDADES ===

    def __str__(self) -> str:
        """
        Representación en string del evento crítico.

        Returns:
            String formateado con toda la información del evento
        """
        return (
            f"[{self._nivel_severidad.value}] {self._tipo_alerta.value}\n"
            f"Paciente: {self._paciente.get_nombre()} (DNI: {self._paciente.get_dni()})\n"
            f"Valor: {self._valor_critico}\n"
            f"Timestamp: {self._timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"Personal notificado: {len(self._personal_notificado)}"
        )

    def __repr__(self) -> str:
        """
        Representación técnica del evento.

        Returns:
            String con representación técnica
        """
        return (
            f"EventoCritico("
            f"tipo={self._tipo_alerta.value}, "
            f"paciente_dni={self._paciente.get_dni()}, "
            f"severidad={self._nivel_severidad.value})"
        )

# ================================================================================
# ARCHIVO 3/4: observable.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/observer/observable.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/4: observer.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/observer/observer.py
# ================================================================================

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


"""
Monitor de temperatura corporal en tiempo real.

Thread daemon que lee temperatura cada 3 segundos y notifica a observadores.
"""

import threading
import time
import random
from typing import TYPE_CHECKING

from constantes import (
    INTERVALO_MONITOR_TEMPERATURA,
    TEMPERATURA_MIN,
    TEMPERATURA_MAX
)
from python_hospital.patrones.observer.observable import Observable

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI


class MonitorTemperaturaTask(threading.Thread, Observable[float]):
    """Monitor de temperatura corporal que notifica cambios (Observable)."""

    def __init__(self, paciente: 'PacienteUCI'):
        """
        Inicializa el monitor de temperatura.

        Args:
            paciente: Paciente UCI a monitorear
        """
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)

        self._paciente = paciente
        self._detenido = threading.Event()
        self._ultima_lectura: float = 37.0

    def run(self) -> None:
        """
        Ejecuta el monitoreo continuo de temperatura.

        Lee temperatura cada INTERVALO_MONITOR_TEMPERATURA segundos
        y notifica a todos los observadores.
        """
        print(f"[Monitor Temperatura] Iniciado para paciente {self._paciente.get_nombre()}")

        while not self._detenido.is_set():
            # Leer temperatura
            temperatura = self._leer_temperatura()
            self._ultima_lectura = temperatura

            # Notificar a observadores
            self.notificar_observadores(temperatura)

            # Esperar siguiente lectura
            time.sleep(INTERVALO_MONITOR_TEMPERATURA)

        print(f"[Monitor Temperatura] Detenido para paciente {self._paciente.get_nombre()}")

    def _leer_temperatura(self) -> float:
        """
        Simula lectura de sensor de temperatura.

        Returns:
            Temperatura corporal en °C
        """
        # Genera temperatura aleatoria en rango normal con posibilidad de valores críticos
        if random.random() < 0.1:  # 10% chance de valor crítico
            if random.random() < 0.5:
                # Hipotermia
                temperatura = random.uniform(TEMPERATURA_MIN, 36.0)
            else:
                # Hipertermia
                temperatura = random.uniform(38.5, TEMPERATURA_MAX)
        else:
            # Rango normal
            temperatura = random.uniform(36.0, 37.5)

        return round(temperatura, 1)

    def get_ultima_lectura(self) -> float:
        """
        Retorna la última lectura realizada.

        Returns:
            Última temperatura leída
        """
        return self._ultima_lectura

    def detener(self) -> None:
        """Señaliza al thread que debe detenerse."""
        self._detenido.set()

    def esta_detenido(self) -> bool:
        """
        Verifica si el monitor está detenido.

        Returns:
            True si está detenido, False si no
        """
        return self._detenido.is_set()
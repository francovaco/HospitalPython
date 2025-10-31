"""
Monitor de frecuencia cardíaca en tiempo real.

Thread daemon que lee frecuencia cada 2 segundos y notifica a observadores.
"""

import threading
import time
import random
from typing import TYPE_CHECKING

from constantes import (
    INTERVALO_MONITOR_FRECUENCIA,
    FRECUENCIA_MIN,
    FRECUENCIA_MAX
)
from python_hospital.patrones.observer.observable import Observable

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI


class MonitorFrecuenciaTask(threading.Thread, Observable[int]):
    """Monitor de frecuencia cardíaca que notifica cambios (Observable)."""

    def __init__(self, paciente: 'PacienteUCI'):
        """
        Inicializa el monitor de frecuencia cardíaca.

        Args:
            paciente: Paciente UCI a monitorear
        """
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)

        self._paciente = paciente
        self._detenido = threading.Event()
        self._ultima_lectura: int = 75

    def run(self) -> None:
        """
        Ejecuta el monitoreo continuo de frecuencia cardíaca.

        Lee frecuencia cada INTERVALO_MONITOR_FRECUENCIA segundos
        y notifica a todos los observadores.
        """
        print(f"[Monitor Frecuencia] Iniciado para paciente {self._paciente.get_nombre()}")

        while not self._detenido.is_set():
            # Leer frecuencia cardíaca
            frecuencia = self._leer_frecuencia()
            self._ultima_lectura = frecuencia

            # Notificar a observadores
            self.notificar_observadores(frecuencia)

            # Esperar siguiente lectura
            time.sleep(INTERVALO_MONITOR_FRECUENCIA)

        print(f"[Monitor Frecuencia] Detenido para paciente {self._paciente.get_nombre()}")

    def _leer_frecuencia(self) -> int:
        """
        Simula lectura de sensor de frecuencia cardíaca.

        Returns:
            Frecuencia cardíaca en latidos por minuto
        """
        # Genera frecuencia aleatoria con posibilidad de valores críticos
        if random.random() < 0.1:  # 10% chance de valor crítico
            if random.random() < 0.5:
                # Bradicardia
                frecuencia = random.randint(FRECUENCIA_MIN, 50)
            else:
                # Taquicardia
                frecuencia = random.randint(120, FRECUENCIA_MAX)
        else:
            # Rango normal
            frecuencia = random.randint(60, 100)

        return frecuencia

    def get_ultima_lectura(self) -> int:
        """
        Retorna la última lectura realizada.

        Returns:
            Última frecuencia cardíaca leída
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
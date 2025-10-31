"""
Monitor de presión arterial en tiempo real.

Thread daemon que lee presión cada 4 segundos y notifica a observadores.
"""

import threading
import time
import random
from typing import TYPE_CHECKING, Tuple

from constantes import (
    INTERVALO_MONITOR_PRESION,
    PRESION_SISTOLICA_MIN,
    PRESION_SISTOLICA_MAX,
    PRESION_DIASTOLICA_MIN,
    PRESION_DIASTOLICA_MAX
)
from python_hospital.patrones.observer.observable import Observable

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI


class MonitorPresionTask(threading.Thread, Observable[Tuple[int, int]]):
    """Monitor de presión arterial que notifica cambios (Observable)."""

    def __init__(self, paciente: 'PacienteUCI'):
        """
        Inicializa el monitor de presión arterial.

        Args:
            paciente: Paciente UCI a monitorear
        """
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)

        self._paciente = paciente
        self._detenido = threading.Event()
        self._ultima_lectura: Tuple[int, int] = (120, 80)

    def run(self) -> None:
        """
        Ejecuta el monitoreo continuo de presión arterial.

        Lee presión cada INTERVALO_MONITOR_PRESION segundos
        y notifica a todos los observadores con tupla (sistólica, diastólica).
        """
        print(f"[Monitor Presión] Iniciado para paciente {self._paciente.get_nombre()}")

        while not self._detenido.is_set():
            # Leer presión
            presion = self._leer_presion()
            self._ultima_lectura = presion

            # Notificar a observadores
            self.notificar_observadores(presion)

            # Esperar siguiente lectura
            time.sleep(INTERVALO_MONITOR_PRESION)

        print(f"[Monitor Presión] Detenido para paciente {self._paciente.get_nombre()}")

    def _leer_presion(self) -> Tuple[int, int]:
        """
        Simula lectura de sensor de presión arterial.

        Returns:
            Tupla (presión sistólica, presión diastólica) en mmHg
        """
        # Genera presión aleatoria con posibilidad de valores críticos
        if random.random() < 0.1:  # 10% chance de valor crítico
            if random.random() < 0.5:
                # Hipotensión
                sistolica = random.randint(PRESION_SISTOLICA_MIN, 90)
                diastolica = random.randint(PRESION_DIASTOLICA_MIN, 60)
            else:
                # Hipertensión
                sistolica = random.randint(180, PRESION_SISTOLICA_MAX)
                diastolica = random.randint(110, PRESION_DIASTOLICA_MAX)
        else:
            # Rango normal
            sistolica = random.randint(110, 140)
            diastolica = random.randint(70, 90)

        return (sistolica, diastolica)

    def get_ultima_lectura(self) -> Tuple[int, int]:
        """
        Retorna la última lectura realizada.

        Returns:
            Tupla con última presión leída (sistólica, diastólica)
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
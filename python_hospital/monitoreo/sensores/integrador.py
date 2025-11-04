"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/sensores
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/sensores/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: monitor_frecuencia_task.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/sensores/monitor_frecuencia_task.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/4: monitor_presion_task.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/sensores/monitor_presion_task.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/4: monitor_temperatura_task.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/sensores/monitor_temperatura_task.py
# ================================================================================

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


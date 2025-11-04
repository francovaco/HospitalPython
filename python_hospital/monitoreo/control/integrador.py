"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/control
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/control/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: alerta_critica_task.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/control/alerta_critica_task.py
# ================================================================================

"""
Sistema de alertas críticas automáticas.

Thread daemon que observa monitores y genera alertas cuando detecta valores críticos.
"""

import threading
import time
from typing import TYPE_CHECKING, Tuple, Union, Any

from constantes import (
    INTERVALO_EVALUACION_ALERTAS,
    TEMPERATURA_CRITICA_BAJA,
    TEMPERATURA_CRITICA_ALTA,
    PRESION_SISTOLICA_CRITICA_BAJA,
    PRESION_SISTOLICA_CRITICA_ALTA,
    FRECUENCIA_CRITICA_BAJA,
    FRECUENCIA_CRITICA_ALTA
)
from python_hospital.patrones.observer.observer import Observer
from python_hospital.patrones.observer.evento_critico import EventoCritico, TipoAlerta, NivelSeveridad

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI
    from python_hospital.entidades.personal.enfermero import Enfermero
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.monitoreo.sensores.monitor_temperatura_task import MonitorTemperaturaTask
    from python_hospital.monitoreo.sensores.monitor_presion_task import MonitorPresionTask
    from python_hospital.monitoreo.sensores.monitor_frecuencia_task import MonitorFrecuenciaTask


class AlertaCriticaTask(threading.Thread, Observer[Union[float, Tuple[int, int], int]]):
    """Sistema de alertas que observa múltiples monitores."""

    def __init__(
            self,
            monitor_temperatura: 'MonitorTemperaturaTask',
            monitor_presion: 'MonitorPresionTask',
            monitor_frecuencia: 'MonitorFrecuenciaTask',
            paciente: 'PacienteUCI',
            enfermero_cargo: 'Enfermero',
            medico_guardia: 'Medico'
    ):
        """
        Inicializa el sistema de alertas críticas.

        Args:
            monitor_temperatura: Monitor de temperatura a observar
            monitor_presion: Monitor de presión a observar
            monitor_frecuencia: Monitor de frecuencia a observar
            paciente: Paciente UCI monitoreado
            enfermero_cargo: Enfermero a cargo
            medico_guardia: Médico de guardia
        """
        threading.Thread.__init__(self, daemon=True)

        self._paciente = paciente
        self._enfermero = enfermero_cargo
        self._medico = medico_guardia
        self._detenido = threading.Event()

        # Valores actuales
        self._ultima_temperatura: float = 37.0
        self._ultima_presion: Tuple[int, int] = (120, 80)
        self._ultima_frecuencia: int = 75

        # Suscribirse a los monitores
        monitor_temperatura.agregar_observador(self)
        monitor_presion.agregar_observador(self)
        monitor_frecuencia.agregar_observador(self)

    def actualizar(self, evento) -> None:
        """
        Recibe notificaciones de los monitores.

        Args:
            evento: Valor del signo vital (float, tuple o int)
        """
        # Determinar tipo de evento y actualizar valor correspondiente
        if isinstance(evento, float):
            # Temperatura
            self._ultima_temperatura = evento
        elif isinstance(evento, tuple) and len(evento) == 2:
            # Presión arterial
            self._ultima_presion = evento
        elif isinstance(evento, int):
            # Frecuencia cardíaca
            self._ultima_frecuencia = evento

    def run(self) -> None:
        """
        Ejecuta evaluación continua de signos vitales.

        Evalúa cada INTERVALO_EVALUACION_ALERTAS segundos si hay valores críticos.
        """
        print(f"[Sistema Alertas] Iniciado para paciente {self._paciente.get_nombre()}")

        while not self._detenido.is_set():
            # Evaluar si hay valores críticos
            self._evaluar_signos_criticos()

            # Esperar siguiente evaluación
            time.sleep(INTERVALO_EVALUACION_ALERTAS)

        print(f"[Sistema Alertas] Detenido para paciente {self._paciente.get_nombre()}")

    def _evaluar_signos_criticos(self) -> None:
        """Evalúa todos los signos vitales y genera alertas si hay valores críticos."""
        # Evaluar temperatura
        if self._ultima_temperatura < TEMPERATURA_CRITICA_BAJA:
            self._generar_alerta(
                TipoAlerta.TEMPERATURA,
                self._ultima_temperatura,
                NivelSeveridad.CRITICO
            )
        elif self._ultima_temperatura > TEMPERATURA_CRITICA_ALTA:
            self._generar_alerta(
                TipoAlerta.TEMPERATURA,
                self._ultima_temperatura,
                NivelSeveridad.CRITICO
            )

        # Evaluar presión arterial
        sistolica, diastolica = self._ultima_presion
        if sistolica < PRESION_SISTOLICA_CRITICA_BAJA:
            self._generar_alerta(
                TipoAlerta.PRESION,
                self._ultima_presion,
                NivelSeveridad.CRITICO
            )
        elif sistolica > PRESION_SISTOLICA_CRITICA_ALTA:
            self._generar_alerta(
                TipoAlerta.PRESION,
                self._ultima_presion,
                NivelSeveridad.CRITICO
            )

        # Evaluar frecuencia cardíaca
        if self._ultima_frecuencia < FRECUENCIA_CRITICA_BAJA:
            self._generar_alerta(
                TipoAlerta.FRECUENCIA,
                self._ultima_frecuencia,
                NivelSeveridad.CRITICO
            )
        elif self._ultima_frecuencia > FRECUENCIA_CRITICA_ALTA:
            self._generar_alerta(
                TipoAlerta.FRECUENCIA,
                self._ultima_frecuencia,
                NivelSeveridad.CRITICO
            )

    def _generar_alerta(
            self,
            tipo_alerta: TipoAlerta,
            valor_critico: Any,
            nivel: NivelSeveridad
    ) -> None:
        """
        Genera una alerta crítica y notifica al personal.

        Args:
            tipo_alerta: Tipo de alerta
            valor_critico: Valor que generó la alerta
            nivel: Nivel de severidad
        """
        # Crear evento crítico
        evento = EventoCritico(
            tipo_alerta=tipo_alerta,
            paciente=self._paciente,
            valor_critico=valor_critico,
            nivel_severidad=nivel,
            personal_notificado=[self._enfermero, self._medico]
        )

        # Mostrar alerta en consola
        print()
        print("=" * 70)
        print(f"[ALERTA CRITICA] {tipo_alerta.value}")
        print("=" * 70)
        print(str(evento))
        print("=" * 70)
        print()

    def detener(self) -> None:
        """Señaliza al thread que debe detenerse."""
        self._detenido.set()

    def esta_detenido(self) -> bool:
        """
        Verifica si el sistema está detenido.

        Returns:
            True si está detenido, False si no
        """
        return self._detenido.is_set()


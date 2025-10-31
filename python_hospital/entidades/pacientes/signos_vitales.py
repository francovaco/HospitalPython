"""
Entidad SignosVitales - Registro de signos vitales del paciente.

Almacena las mediciones de signos vitales en un momento específico.
"""

from datetime import datetime


class SignosVitales:
    """Signos vitales del paciente en un momento específico."""

    def __init__(
            self,
            temperatura: float,
            presion_sistolica: int,
            presion_diastolica: int,
            frecuencia_cardiaca: int,
            frecuencia_respiratoria: int,
            saturacion_oxigeno: int
    ):
        """
        Inicializa registro de signos vitales.

        Args:
            temperatura: Temperatura corporal en °C
            presion_sistolica: Presión sistólica en mmHg
            presion_diastolica: Presión diastólica en mmHg
            frecuencia_cardiaca: Frecuencia cardíaca en latidos/min
            frecuencia_respiratoria: Frecuencia respiratoria en respiraciones/min
            saturacion_oxigeno: Saturación de oxígeno en %
        """
        self._temperatura = temperatura
        self._presion_sistolica = presion_sistolica
        self._presion_diastolica = presion_diastolica
        self._frecuencia_cardiaca = frecuencia_cardiaca
        self._frecuencia_respiratoria = frecuencia_respiratoria
        self._saturacion_oxigeno = saturacion_oxigeno
        self._fecha_hora = datetime.now()

    def get_temperatura(self) -> float:
        """Retorna la temperatura corporal."""
        return self._temperatura

    def get_presion_sistolica(self) -> int:
        """Retorna la presión sistólica."""
        return self._presion_sistolica

    def get_presion_diastolica(self) -> int:
        """Retorna la presión diastólica."""
        return self._presion_diastolica

    def get_frecuencia_cardiaca(self) -> int:
        """Retorna la frecuencia cardíaca."""
        return self._frecuencia_cardiaca

    def get_frecuencia_respiratoria(self) -> int:
        """Retorna la frecuencia respiratoria."""
        return self._frecuencia_respiratoria

    def get_saturacion_oxigeno(self) -> int:
        """Retorna la saturación de oxígeno."""
        return self._saturacion_oxigeno

    def get_fecha_hora(self) -> datetime:
        """Retorna la fecha y hora del registro."""
        return self._fecha_hora

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Signos Vitales [{self._fecha_hora.strftime('%Y-%m-%d %H:%M:%S')}]\n"
            f"  Temperatura: {self._temperatura}°C\n"
            f"  Presión: {self._presion_sistolica}/{self._presion_diastolica} mmHg\n"
            f"  Frecuencia Cardíaca: {self._frecuencia_cardiaca} lpm\n"
            f"  Frecuencia Respiratoria: {self._frecuencia_respiratoria} rpm\n"
            f"  Saturación O2: {self._saturacion_oxigeno}%"
        )
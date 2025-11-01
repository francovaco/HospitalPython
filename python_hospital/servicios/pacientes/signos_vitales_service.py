"""
Servicio de gestión de signos vitales.

Proporciona operaciones para registrar y validar signos vitales.
"""

from typing import TYPE_CHECKING

from constantes import (
    TEMPERATURA_CRITICA_BAJA,
    TEMPERATURA_CRITICA_ALTA,
    PRESION_SISTOLICA_CRITICA_BAJA,
    PRESION_SISTOLICA_CRITICA_ALTA,
    FRECUENCIA_CRITICA_BAJA,
    FRECUENCIA_CRITICA_ALTA
)
from python_hospital.entidades.pacientes.signos_vitales import SignosVitales

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente


class SignosVitalesService:
    """Servicio para gestión de signos vitales."""

    def registrar_signos(
            self,
            paciente: 'Paciente',
            temperatura: float,
            presion_sistolica: int,
            presion_diastolica: int,
            frecuencia_cardiaca: int,
            frecuencia_respiratoria: int,
            saturacion_oxigeno: int
    ) -> SignosVitales:
        """
        Registra signos vitales de un paciente.

        Args:
            paciente: Paciente
            temperatura: Temperatura corporal en °C
            presion_sistolica: Presión sistólica en mmHg
            presion_diastolica: Presión diastólica en mmHg
            frecuencia_cardiaca: Frecuencia cardíaca en lpm
            frecuencia_respiratoria: Frecuencia respiratoria en rpm
            saturacion_oxigeno: Saturación de oxígeno en %

        Returns:
            SignosVitales registrados
        """
        signos = SignosVitales(
            temperatura=temperatura,
            presion_sistolica=presion_sistolica,
            presion_diastolica=presion_diastolica,
            frecuencia_cardiaca=frecuencia_cardiaca,
            frecuencia_respiratoria=frecuencia_respiratoria,
            saturacion_oxigeno=saturacion_oxigeno
        )

        # Validar si están en rango crítico
        if not self.estan_en_rango_normal(signos):
            print(f" ALERTA: Signos vitales fuera de rango normal para {paciente.get_nombre()}")
            self.mostrar_alertas(signos)

        return signos

    def estan_en_rango_normal(self, signos: SignosVitales) -> bool:
        """
        Verifica si los signos vitales están en rango normal.

        Args:
            signos: Signos vitales a verificar

        Returns:
            True si están en rango normal, False si no
        """
        temperatura = signos.get_temperatura()
        presion_sistolica = signos.get_presion_sistolica()
        frecuencia = signos.get_frecuencia_cardiaca()

        # Verificar rangos críticos
        if temperatura < TEMPERATURA_CRITICA_BAJA or temperatura > TEMPERATURA_CRITICA_ALTA:
            return False

        if presion_sistolica < PRESION_SISTOLICA_CRITICA_BAJA or presion_sistolica > PRESION_SISTOLICA_CRITICA_ALTA:
            return False

        if frecuencia < FRECUENCIA_CRITICA_BAJA or frecuencia > FRECUENCIA_CRITICA_ALTA:
            return False

        return True

    def mostrar_alertas(self, signos: SignosVitales) -> None:
        """
        Muestra alertas de signos vitales fuera de rango.

        Args:
            signos: Signos vitales
        """
        temperatura = signos.get_temperatura()
        presion_sistolica = signos.get_presion_sistolica()
        frecuencia = signos.get_frecuencia_cardiaca()

        if temperatura < TEMPERATURA_CRITICA_BAJA:
            print(f"  Hipotermia: {temperatura}°C (normal: >36°C)")
        elif temperatura > TEMPERATURA_CRITICA_ALTA:
            print(f"  Hipertermia: {temperatura}°C (normal: <38.5°C)")

        if presion_sistolica < PRESION_SISTOLICA_CRITICA_BAJA:
            print(f"  Hipotensión: {presion_sistolica} mmHg (normal: >90 mmHg)")
        elif presion_sistolica > PRESION_SISTOLICA_CRITICA_ALTA:
            print(f"  Hipertensión: {presion_sistolica} mmHg (normal: <180 mmHg)")

        if frecuencia < FRECUENCIA_CRITICA_BAJA:
            print(f"  Bradicardia: {frecuencia} lpm (normal: >50 lpm)")
        elif frecuencia > FRECUENCIA_CRITICA_ALTA:
            print(f"  Taquicardia: {frecuencia} lpm (normal: <120 lpm)")
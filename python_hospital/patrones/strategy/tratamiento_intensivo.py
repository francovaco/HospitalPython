"""
Estrategia concreta: TratamientoIntensivo

Implementa el protocolo de tratamiento para pacientes en UCI
(Unidad de Cuidados Intensivos).
"""

from typing import TYPE_CHECKING
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy

# Importar constantes
try:
    from constantes import (
        MIN_MEDICAMENTOS_UCI,
        MAX_MEDICAMENTOS_UCI
    )
except ImportError:
    # Valores por defecto
    MIN_MEDICAMENTOS_UCI = 5
    MAX_MEDICAMENTOS_UCI = 10

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class TratamientoIntensivo(TratamientoStrategy):
    """
    Estrategia para tratamientos intensivos en UCI.

    Protocolo intensivo:
    - Medicamentos: 5-10 (politerapia compleja)
    - Seguimiento: Continuo 24/7
    - Monitoreo: Signos vitales en tiempo real
    - Equipo: Multidisciplinario (médicos, enfermeros, especialistas)
    - Tecnología: Ventiladores, monitores, bombas de infusión
    - Ratio: 1 enfermero cada 2 pacientes

    Ejemplos de uso:
    - Insuficiencia respiratoria aguda
    - Shock séptico
    - Post-operatorio de cirugías mayores
    - Politraumatismos graves
    - Falla multiorgánica
    """

    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento intensivo.

        Protocolo:
        1. Validar cantidad de medicamentos (5-10)
        2. Infusión continua con bombas programables
        3. Monitoreo continuo de signos vitales
        4. Equipo multidisciplinario
        5. Evaluación constante y ajustes inmediatos

        Args:
            tratamiento: Tratamiento a aplicar

        Raises:
            ValueError: Si la cantidad de medicamentos está fuera del protocolo
        """
        print(f"\nIniciando tratamiento intensivo (UCI): {tratamiento.get_descripcion()}")
        print("=" * 70)
        print("Protocolo: Monitoreo continuo 24/7, equipo multidisciplinario")

        # Validar medicamentos
        if not self.validar_medicamentos(tratamiento):
            raise ValueError(
                f"Cantidad de medicamentos fuera de protocolo UCI. "
                f"Se requieren entre {MIN_MEDICAMENTOS_UCI} y "
                f"{MAX_MEDICAMENTOS_UCI} medicamentos. "
                f"Cantidad actual: {len(tratamiento.get_medicamentos())}"
            )

        # Aplicar medicamentos con bomba de infusión
        medicamentos = tratamiento.get_medicamentos()
        if medicamentos:
            print("\nMedicamentos - Infusión continua:")
            for i, medicamento in enumerate(medicamentos, 1):
                print(f"  {i}. {medicamento.get_nombre_generico()}")
                print(f"     Presentación: {medicamento.get_presentacion().value}")
                print(f"     Vía: Endovenosa con bomba de infusión")
                print(f"     Monitoreo: Cada 30 minutos")
                print(f"     Ajuste: Según respuesta clínica")

        # Protocolo UCI
        print("\nProtocolo UCI:")
        print("  ✓ Activar monitoreo de signos vitales (temperatura, presión, FC)")
        print("  ✓ Asignar enfermero dedicado (ratio 1:2)")
        print("  ✓ Evaluación médica cada 2-4 horas")
        print("  ✓ Laboratorios seriados según protocolo")
        print("  ✓ Soporte ventilatorio si es necesario")
        print("  ✓ Balance hídrico estricto")
        print("  ✓ Equipo multidisciplinario disponible")
        print("  ✓ Registro continuo en historia clínica")

        print("\n[SISTEMA] Sistemas de monitoreo automático activados")
        print("[SISTEMA] Alertas críticas configuradas")
        print("=" * 70)

    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida que la cantidad de medicamentos esté dentro del protocolo UCI.

        Protocolo: Entre 5 y 10 medicamentos (politerapia intensiva)

        Args:
            tratamiento: Tratamiento a validar

        Returns:
            True si la cantidad es válida (5-10), False si no
        """
        cantidad = len(tratamiento.get_medicamentos())
        return MIN_MEDICAMENTOS_UCI <= cantidad <= MAX_MEDICAMENTOS_UCI

    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Obtiene la frecuencia de seguimiento para tratamientos intensivos.

        Returns:
            "Continuo" - Monitoreo 24/7 con evaluaciones constantes
        """
        return "Continuo"

    def __str__(self) -> str:
        """
        Representación en string de la estrategia.

        Returns:
            Nombre de la estrategia
        """
        return "TratamientoIntensivo"
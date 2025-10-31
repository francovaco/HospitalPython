"""
Estrategia concreta: TratamientoAmbulatorio

Implementa el protocolo de tratamiento para pacientes ambulatorios
(consultas externas, sin internación).
"""

from typing import TYPE_CHECKING
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy

# Importar constantes sin causarlas de imports circulares
try:
    from constantes import (
        MIN_MEDICAMENTOS_AMBULATORIO,
        MAX_MEDICAMENTOS_AMBULATORIO
    )
except ImportError:
    # Valores por defecto si constantes.py no está disponible
    MIN_MEDICAMENTOS_AMBULATORIO = 1
    MAX_MEDICAMENTOS_AMBULATORIO = 2

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class TratamientoAmbulatorio(TratamientoStrategy):
    """
    Estrategia para tratamientos ambulatorios.

    Protocolo ambulatorio:
    - Medicamentos: 1-2 (tratamientos simples)
    - Seguimiento: Semanal en consultorio
    - Sin internación requerida
    - Paciente se autogestiona en domicilio

    Ejemplos de uso:
    - Tratamiento de hipertensión leve
    - Infecciones menores
    - Control de enfermedades crónicas estables
    """

    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento ambulatorio.

        Protocolo:
        1. Validar cantidad de medicamentos (1-2)
        2. Prescribir medicamentos para administración domiciliaria
        3. Indicar seguimiento semanal en consultorio

        Args:
            tratamiento: Tratamiento a aplicar

        Raises:
            ValueError: Si la cantidad de medicamentos está fuera del protocolo
        """
        print(f"\nIniciando tratamiento ambulatorio: {tratamiento.get_descripcion()}")
        print("=" * 70)
        print("Protocolo: Seguimiento semanal en consultorio")

        # Validar medicamentos
        if not self.validar_medicamentos(tratamiento):
            raise ValueError(
                f"Cantidad de medicamentos fuera de protocolo ambulatorio. "
                f"Se requieren entre {MIN_MEDICAMENTOS_AMBULATORIO} y "
                f"{MAX_MEDICAMENTOS_AMBULATORIO} medicamentos. "
                f"Cantidad actual: {len(tratamiento.get_medicamentos())}"
            )

        # Aplicar medicamentos
        medicamentos = tratamiento.get_medicamentos()
        if medicamentos:
            print("\nMedicamentos prescritos:")
            for medicamento in medicamentos:
                print(f"  - Prescribir: {medicamento.get_nombre_generico()}")
                print(f"    Presentación: {medicamento.get_presentacion().value}")
                print(f"    Administración: Domiciliaria según indicación médica")

        # Indicaciones
        print("\nIndicaciones para el paciente:")
        print("  - Tomar medicamentos según prescripción")
        print("  - Control semanal en consultorio")
        print("  - Consultar ante efectos adversos")
        print("=" * 70)

    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida que la cantidad de medicamentos esté dentro del protocolo ambulatorio.

        Protocolo: Entre 1 y 2 medicamentos

        Args:
            tratamiento: Tratamiento a validar

        Returns:
            True si la cantidad es válida (1-2), False si no
        """
        cantidad = len(tratamiento.get_medicamentos())
        return MIN_MEDICAMENTOS_AMBULATORIO <= cantidad <= MAX_MEDICAMENTOS_AMBULATORIO

    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Obtiene la frecuencia de seguimiento para tratamientos ambulatorios.

        Returns:
            "Semanal" - Control una vez por semana en consultorio
        """
        return "Semanal"

    def __str__(self) -> str:
        """
        Representación en string de la estrategia.

        Returns:
            Nombre de la estrategia
        """
        return "TratamientoAmbulatorio"
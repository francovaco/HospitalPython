"""
Estrategia concreta: TratamientoInternacion

Implementa el protocolo de tratamiento para pacientes internados
en salas de internación general.
"""

from typing import TYPE_CHECKING
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy

# Importar constantes
try:
    from constantes import (
        MIN_MEDICAMENTOS_INTERNACION,
        MAX_MEDICAMENTOS_INTERNACION
    )
except ImportError:
    # Valores por defecto
    MIN_MEDICAMENTOS_INTERNACION = 3
    MAX_MEDICAMENTOS_INTERNACION = 5

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class TratamientoInternacion(TratamientoStrategy):
    """
    Estrategia para tratamientos de internación general.

    Protocolo de internación:
    - Medicamentos: 3-5 (tratamientos complejos)
    - Seguimiento: Diario por equipo médico
    - Enfermería: 24 horas
    - Administración: Vía oral y/o endovenosa
    - Control estricto de evolución

    Ejemplos de uso:
    - Neumonía bilateral
    - Infecciones sistémicas
    - Descompensaciones de enfermedades crónicas
    - Post-operatorios complejos
    """

    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento de internación.

        Protocolo:
        1. Validar cantidad de medicamentos (3-5)
        2. Administrar medicamentos con horarios estrictos
        3. Monitoreo diario por equipo médico
        4. Enfermería 24 horas

        Args:
            tratamiento: Tratamiento a aplicar

        Raises:
            ValueError: Si la cantidad de medicamentos está fuera del protocolo
        """
        print(f"\nIniciando tratamiento de internación: {tratamiento.get_descripcion()}")
        print("=" * 70)
        print("Protocolo: Seguimiento diario, enfermería 24h")

        # Validar medicamentos
        if not self.validar_medicamentos(tratamiento):
            raise ValueError(
                f"Cantidad de medicamentos fuera de protocolo de internación. "
                f"Se requieren entre {MIN_MEDICAMENTOS_INTERNACION} y "
                f"{MAX_MEDICAMENTOS_INTERNACION} medicamentos. "
                f"Cantidad actual: {len(tratamiento.get_medicamentos())}"
            )

        # Aplicar medicamentos con horarios
        medicamentos = tratamiento.get_medicamentos()
        if medicamentos:
            print("\nMedicamentos a administrar:")
            for i, medicamento in enumerate(medicamentos, 1):
                print(f"  {i}. {medicamento.get_nombre_generico()}")
                print(f"     Presentación: {medicamento.get_presentacion().value}")
                print(f"     Vía: Endovenosa / Oral según indicación")
                print(f"     Horarios: Cada 8 horas")

        # Protocolo de seguimiento
        print("\nProtocolo de seguimiento:")
        print("  - Evaluación médica diaria")
        print("  - Control de signos vitales cada 6 horas")
        print("  - Registro de evolución en historia clínica")
        print("  - Enfermería disponible 24 horas")
        print("  - Ajuste de tratamiento según evolución")
        print("=" * 70)

    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida que la cantidad de medicamentos esté dentro del protocolo de internación.

        Protocolo: Entre 3 y 5 medicamentos

        Args:
            tratamiento: Tratamiento a validar

        Returns:
            True si la cantidad es válida (3-5), False si no
        """
        cantidad = len(tratamiento.get_medicamentos())
        return MIN_MEDICAMENTOS_INTERNACION <= cantidad <= MAX_MEDICAMENTOS_INTERNACION

    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Obtiene la frecuencia de seguimiento para tratamientos de internación.

        Returns:
            "Diario" - Evaluación diaria por equipo médico
        """
        return "Diario"

    def __str__(self) -> str:
        """
        Representación en string de la estrategia.

        Returns:
            Nombre de la estrategia
        """
        return "TratamientoInternacion"
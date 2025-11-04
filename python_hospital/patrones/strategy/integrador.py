"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 5
"""

# ================================================================================
# ARCHIVO 1/5: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/5: tratamiento_ambulatorio.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/tratamiento_ambulatorio.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/5: tratamiento_intensivo.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/tratamiento_intensivo.py
# ================================================================================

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
        print("  - Activar monitoreo de signos vitales (temperatura, presión, FC)")
        print("  - Asignar enfermero dedicado (ratio 1:2)")
        print("  - Evaluación médica cada 2-4 horas")
        print("  - Laboratorios seriados según protocolo")
        print("  - Soporte ventilatorio si es necesario")
        print("  - Balance hídrico estricto")
        print("  - Equipo multidisciplinario disponible")
        print("  - Registro continuo en historia clínica")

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

# ================================================================================
# ARCHIVO 4/5: tratamiento_internacion.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/tratamiento_internacion.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 5/5: tratamiento_strategy.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/tratamiento_strategy.py
# ================================================================================

"""
Patrón Strategy: TratamientoStrategy

Este módulo define la interfaz Strategy para algoritmos de tratamiento intercambiables.
Permite implementar diferentes protocolos de atención según el tipo de paciente.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class TratamientoStrategy(ABC):
    """
    Interfaz Strategy para algoritmos de tratamiento.

    Define el contrato que deben cumplir todas las estrategias concretas
    de tratamiento (Ambulatorio, Internación, Intensivo).

    Cada estrategia implementa:
    - Aplicación del tratamiento según protocolo específico
    - Validación de medicamentos según cantidades permitidas
    - Frecuencia de seguimiento requerida
    """

    @abstractmethod
    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento según la estrategia específica.

        Este método encapsula el algoritmo de aplicación del tratamiento,
        incluyendo validaciones, indicaciones y protocolos específicos.

        Args:
            tratamiento: Tratamiento a aplicar

        Raises:
            ValueError: Si el tratamiento no cumple con el protocolo
        """
        pass

    @abstractmethod
    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida la cantidad de medicamentos según protocolo.

        Cada tipo de tratamiento tiene límites específicos:
        - Ambulatorio: 1-2 medicamentos
        - Internación: 3-5 medicamentos
        - Intensivo: 5-10 medicamentos

        Args:
            tratamiento: Tratamiento a validar

        Returns:
            True si la cantidad de medicamentos es válida, False si no
        """
        pass

    @abstractmethod
    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Retorna la frecuencia de seguimiento requerida.

        Define con qué frecuencia debe evaluarse el paciente:
        - Ambulatorio: "Semanal"
        - Internación: "Diario"
        - Intensivo: "Continuo"

        Returns:
            Descripción de la frecuencia de seguimiento
        """
        pass


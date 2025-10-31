"""
Patrón Factory Method: TratamientoFactory

Este módulo implementa el patrón Factory Method para la creación de tratamientos
con estrategias ya inyectadas, acoplando Factory con Strategy Pattern.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico


class TratamientoFactory:
    """
    Factory para crear diferentes tipos de tratamientos.

    Crea tratamientos con la estrategia apropiada ya inyectada:
    - Tratamiento Ambulatorio (Strategy: TratamientoAmbulatorio)
    - Tratamiento de Internación (Strategy: TratamientoInternacion)
    - Tratamiento Intensivo UCI (Strategy: TratamientoIntensivo)

    Acopla Factory Method con Strategy Pattern para simplificar el uso.
    """

    @staticmethod
    def crear_tratamiento(tipo: str, **kwargs) -> 'Tratamiento':
        """
        Crea un tratamiento del tipo especificado con estrategia inyectada.

        Args:
            tipo: Tipo de tratamiento ("Ambulatorio", "Internacion", "Intensivo")
            **kwargs: Parámetros del tratamiento
                - descripcion (str): Descripción del tratamiento
                - paciente (Paciente): Paciente a tratar
                - medico (Medico): Médico responsable

        Returns:
            Tratamiento con estrategia ya inyectada

        Raises:
            ValueError: Si el tipo de tratamiento es desconocido

        Examples:
            >>> # Crear tratamiento ambulatorio
            >>> tratamiento = TratamientoFactory.crear_tratamiento(
            ...     tipo="Ambulatorio",
            ...     descripcion="Tratamiento para hipertensión",
            ...     paciente=paciente_ambulatorio,
            ...     medico=medico_cardiologo
            ... )

            >>> # Crear tratamiento intensivo
            >>> tratamiento_uci = TratamientoFactory.crear_tratamiento(
            ...     tipo="Intensivo",
            ...     descripcion="Soporte ventilatorio y antibióticos IV",
            ...     paciente=paciente_uci,
            ...     medico=medico_intensivista
            ... )
        """
        # Diccionario de factories
        factories = {
            "Ambulatorio": TratamientoFactory._crear_ambulatorio,
            "Internacion": TratamientoFactory._crear_internacion,
            "Intensivo": TratamientoFactory._crear_intensivo
        }

        if tipo not in factories:
            raise ValueError(
                f"Tipo de tratamiento desconocido: '{tipo}'. "
                f"Tipos válidos: {', '.join(factories.keys())}"
            )

        # Delegar a factory específica
        return factories[tipo](**kwargs)

    @staticmethod
    def _crear_ambulatorio(**kwargs) -> 'Tratamiento':
        """
        Crea un tratamiento ambulatorio con estrategia inyectada.

        Protocolo ambulatorio:
        - 1-2 medicamentos
        - Seguimiento semanal
        - Sin internación

        Args:
            **kwargs: Parámetros del tratamiento

        Returns:
            Tratamiento con TratamientoAmbulatorio (Strategy) inyectada
        """
        from python_hospital.entidades.atencion.tratamiento import Tratamiento
        from python_hospital.patrones.strategy.tratamiento_ambulatorio import TratamientoAmbulatorio

        # Crear tratamiento
        tratamiento = Tratamiento(
            descripcion=kwargs['descripcion'],
            paciente=kwargs['paciente'],
            medico=kwargs['medico']
        )

        # Inyectar estrategia ambulatoria
        tratamiento.set_estrategia(TratamientoAmbulatorio())

        return tratamiento

    @staticmethod
    def _crear_internacion(**kwargs) -> 'Tratamiento':
        """
        Crea un tratamiento de internación con estrategia inyectada.

        Protocolo de internación:
        - 3-5 medicamentos
        - Seguimiento diario
        - Enfermería 24 horas

        Args:
            **kwargs: Parámetros del tratamiento

        Returns:
            Tratamiento con TratamientoInternacion (Strategy) inyectada
        """
        from python_hospital.entidades.atencion.tratamiento import Tratamiento
        from python_hospital.patrones.strategy.tratamiento_internacion import TratamientoInternacion

        # Crear tratamiento
        tratamiento = Tratamiento(
            descripcion=kwargs['descripcion'],
            paciente=kwargs['paciente'],
            medico=kwargs['medico']
        )

        # Inyectar estrategia de internación
        tratamiento.set_estrategia(TratamientoInternacion())

        return tratamiento

    @staticmethod
    def _crear_intensivo(**kwargs) -> 'Tratamiento':
        """
        Crea un tratamiento intensivo (UCI) con estrategia inyectada.

        Protocolo intensivo:
        - 5-10 medicamentos
        - Monitoreo continuo 24/7
        - Equipo multidisciplinario
        - Equipamiento especializado

        Args:
            **kwargs: Parámetros del tratamiento

        Returns:
            Tratamiento con TratamientoIntensivo (Strategy) inyectada
        """
        from python_hospital.entidades.atencion.tratamiento import Tratamiento
        from python_hospital.patrones.strategy.tratamiento_intensivo import TratamientoIntensivo

        # Crear tratamiento
        tratamiento = Tratamiento(
            descripcion=kwargs['descripcion'],
            paciente=kwargs['paciente'],
            medico=kwargs['medico']
        )

        # Inyectar estrategia intensiva
        tratamiento.set_estrategia(TratamientoIntensivo())

        return tratamiento

    @staticmethod
    def tipos_disponibles() -> list:
        """
        Obtiene la lista de tipos de tratamientos disponibles.

        Returns:
            Lista de strings con los tipos válidos
        """
        return ["Ambulatorio", "Internacion", "Intensivo"]
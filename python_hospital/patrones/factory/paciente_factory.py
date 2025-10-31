"""
Patrón Factory Method: PacienteFactory

Este módulo implementa el patrón Factory Method para la creación de pacientes,
desacoplando el código cliente de las clases concretas.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.pacientes.obra_social import ObraSocial
    from datetime import date


class PacienteFactory:
    """
    Factory para crear diferentes tipos de pacientes.

    Centraliza la lógica de creación de pacientes, permitiendo crear:
    - Pacientes ambulatorios (consultas externas)
    - Pacientes internados (con cama asignada)
    - Pacientes UCI (cuidados intensivos)

    El cliente no necesita conocer las clases concretas, solo el tipo deseado.
    """

    @staticmethod
    def crear_paciente(tipo: str, **kwargs) -> 'Paciente':
        """
        Crea un paciente del tipo especificado.

        Args:
            tipo: Tipo de paciente ("Ambulatorio", "Internado", "UCI")
            **kwargs: Parámetros específicos del tipo de paciente

        Returns:
            Instancia de Paciente del tipo solicitado

        Raises:
            ValueError: Si el tipo de paciente es desconocido

        Examples:
            >>> # Crear paciente ambulatorio
            >>> paciente = PacienteFactory.crear_paciente(
            ...     tipo="Ambulatorio",
            ...     dni=43888734,
            ...     nombre="Juan Pérez",
            ...     fecha_nacimiento=date(1990, 5, 15),
            ...     tipo_sangre=TipoSangre.O_POSITIVO
            ... )

            >>> # Crear paciente UCI
            >>> paciente_uci = PacienteFactory.crear_paciente(
            ...     tipo="UCI",
            ...     dni=38555666,
            ...     nombre="Carlos Gómez",
            ...     fecha_nacimiento=date(1975, 3, 10),
            ...     tipo_sangre=TipoSangre.AB_POSITIVO,
            ...     fecha_ingreso=date.today(),
            ...     diagnostico_ingreso="Insuficiencia respiratoria aguda",
            ...     nivel_gravedad=8,
            ...     requiere_ventilacion=True
            ... )
        """
        # Diccionario de factories (evita if/elif cascades)
        factories = {
            "Ambulatorio": PacienteFactory._crear_ambulatorio,
            "Internado": PacienteFactory._crear_internado,
            "UCI": PacienteFactory._crear_uci
        }

        if tipo not in factories:
            raise ValueError(
                f"Tipo de paciente desconocido: '{tipo}'. "
                f"Tipos válidos: {', '.join(factories.keys())}"
            )

        # Delegar a factory específica
        return factories[tipo](**kwargs)

    @staticmethod
    def _crear_ambulatorio(**kwargs) -> 'Paciente':
        """
        Crea un paciente ambulatorio.

        Args:
            **kwargs: Parámetros del paciente ambulatorio
                - dni (int): DNI del paciente
                - nombre (str): Nombre completo
                - fecha_nacimiento (date): Fecha de nacimiento
                - tipo_sangre (TipoSangre): Tipo de sangre
                - obra_social (ObraSocial, opcional): Obra social

        Returns:
            Instancia de PacienteAmbulatorio
        """
        from python_hospital.entidades.pacientes.paciente_ambulatorio import PacienteAmbulatorio

        return PacienteAmbulatorio(
            dni=kwargs['dni'],
            nombre=kwargs['nombre'],
            fecha_nacimiento=kwargs['fecha_nacimiento'],
            tipo_sangre=kwargs['tipo_sangre'],
            obra_social=kwargs.get('obra_social')
        )

    @staticmethod
    def _crear_internado(**kwargs) -> 'Paciente':
        """
        Crea un paciente internado.

        Args:
            **kwargs: Parámetros del paciente internado
                - dni (int): DNI del paciente
                - nombre (str): Nombre completo
                - fecha_nacimiento (date): Fecha de nacimiento
                - tipo_sangre (TipoSangre): Tipo de sangre
                - obra_social (ObraSocial, opcional): Obra social
                - fecha_ingreso (date): Fecha de internación
                - diagnostico_ingreso (str): Diagnóstico de ingreso

        Returns:
            Instancia de PacienteInternado
        """
        from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado

        return PacienteInternado(
            dni=kwargs['dni'],
            nombre=kwargs['nombre'],
            fecha_nacimiento=kwargs['fecha_nacimiento'],
            tipo_sangre=kwargs['tipo_sangre'],
            obra_social=kwargs.get('obra_social'),
            fecha_ingreso=kwargs['fecha_ingreso'],
            diagnostico_ingreso=kwargs['diagnostico_ingreso']
        )

    @staticmethod
    def _crear_uci(**kwargs) -> 'Paciente':
        """
        Crea un paciente de UCI.

        Args:
            **kwargs: Parámetros del paciente UCI
                - dni (int): DNI del paciente
                - nombre (str): Nombre completo
                - fecha_nacimiento (date): Fecha de nacimiento
                - tipo_sangre (TipoSangre): Tipo de sangre
                - obra_social (ObraSocial, opcional): Obra social
                - fecha_ingreso (date): Fecha de ingreso a UCI
                - diagnostico_ingreso (str): Diagnóstico de ingreso
                - nivel_gravedad (int): Nivel de gravedad (1-10)
                - requiere_ventilacion (bool, opcional): Requiere ventilación mecánica

        Returns:
            Instancia de PacienteUCI
        """
        from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI

        return PacienteUCI(
            dni=kwargs['dni'],
            nombre=kwargs['nombre'],
            fecha_nacimiento=kwargs['fecha_nacimiento'],
            tipo_sangre=kwargs['tipo_sangre'],
            obra_social=kwargs.get('obra_social'),
            fecha_ingreso=kwargs['fecha_ingreso'],
            diagnostico_ingreso=kwargs['diagnostico_ingreso'],
            nivel_gravedad=kwargs['nivel_gravedad'],
            requiere_ventilacion=kwargs.get('requiere_ventilacion', False)
        )

    @staticmethod
    def tipos_disponibles() -> list:
        """
        Obtiene la lista de tipos de pacientes disponibles.

        Returns:
            Lista de strings con los tipos válidos
        """
        return ["Ambulatorio", "Internado", "UCI"]
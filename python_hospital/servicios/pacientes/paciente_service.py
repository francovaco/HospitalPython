"""
Servicio de gestión de pacientes.

Proporciona operaciones de negocio para la gestión de pacientes.
"""

from typing import Optional, List
from datetime import date

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario
from python_hospital.patrones.factory.paciente_factory import PacienteFactory
from python_hospital.excepciones.paciente_exception import (
    PacienteNoEncontradoException,
    PacienteDuplicadoException
)


class PacienteService:
    """Servicio para gestión de pacientes."""

    def __init__(self):
        """Inicializa el servicio con el registro hospitalario."""
        self._registro = RegistroHospitalario.get_instance()

    def registrar_paciente(
            self,
            tipo: str,
            dni: int,
            nombre: str,
            fecha_nacimiento: date,
            tipo_sangre,
            obra_social=None,
            **kwargs
    ):
        """
        Registra un nuevo paciente en el sistema.

        Args:
            tipo: Tipo de paciente ("Ambulatorio", "Internado", "UCI")
            dni: DNI del paciente
            nombre: Nombre completo
            fecha_nacimiento: Fecha de nacimiento
            tipo_sangre: Tipo de sangre
            obra_social: Obra social (opcional)
            **kwargs: Parámetros adicionales según tipo

        Returns:
            Paciente creado y registrado

        Raises:
            PacienteDuplicadoException: Si ya existe un paciente con ese DNI
        """
        # Verificar si ya existe
        if self._registro.buscar_paciente(dni) is not None:
            raise PacienteDuplicadoException(dni)

        # Crear paciente con Factory
        paciente = PacienteFactory.crear_paciente(
            tipo=tipo,
            dni=dni,
            nombre=nombre,
            fecha_nacimiento=fecha_nacimiento,
            tipo_sangre=tipo_sangre,
            obra_social=obra_social,
            **kwargs
        )

        # Registrar en el sistema
        self._registro.registrar_paciente(paciente)

        # Crear historia clínica automáticamente
        from python_hospital.entidades.administracion.historia_clinica import HistoriaClinica
        historia = HistoriaClinica(paciente)
        paciente.set_historia_clinica(historia)
        self._registro.registrar_historia_clinica(dni, historia)

        return paciente

    def buscar_paciente(self, dni: int):
        """
        Busca un paciente por DNI.

        Args:
            dni: DNI del paciente

        Returns:
            Paciente encontrado

        Raises:
            PacienteNoEncontradoException: Si no existe el paciente
        """
        paciente = self._registro.buscar_paciente(dni)
        if paciente is None:
            raise PacienteNoEncontradoException(dni)
        return paciente

    def listar_pacientes(self) -> List:
        """
        Lista todos los pacientes registrados.

        Returns:
            Lista de pacientes
        """
        return list(self._registro.get_pacientes().values())

    def actualizar_datos_paciente(self, dni: int, **kwargs):
        """
        Actualiza datos de un paciente.

        Args:
            dni: DNI del paciente
            **kwargs: Datos a actualizar

        Returns:
            Paciente actualizado
        """
        paciente = self.buscar_paciente(dni)

        if 'nombre' in kwargs:
            paciente.set_nombre(kwargs['nombre'])
        if 'tipo_sangre' in kwargs:
            paciente.set_tipo_sangre(kwargs['tipo_sangre'])
        if 'obra_social' in kwargs:
            paciente.set_obra_social(kwargs['obra_social'])

        return paciente

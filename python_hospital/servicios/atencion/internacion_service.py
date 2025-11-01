"""
Servicio de gestión de internaciones.

Proporciona operaciones para internar pacientes y gestionar su estadía.
"""

from typing import TYPE_CHECKING
from datetime import date

from python_hospital.entidades.atencion.internacion import Internacion
from python_hospital.excepciones.cama_no_disponible_exception import CamaNoDisponibleException

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado
    from python_hospital.entidades.pacientes.paciente_ambulatorio import PacienteAmbulatorio
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.infraestructura.cama import Cama


class InternacionService:
    """Servicio para gestión de internaciones."""

    def internar_paciente(
            self,
            paciente_ambulatorio: 'PacienteAmbulatorio',
            diagnostico: str,
            medico_responsable: 'Medico',
            sala: 'Sala',
            cama: 'Cama'
    ) -> Internacion:
        """
        Interna un paciente ambulatorio.

        Args:
            paciente_ambulatorio: Paciente a internar
            diagnostico: Diagnóstico de internación
            medico_responsable: Médico responsable
            sala: Sala asignada
            cama: Cama asignada

        Returns:
            Internación creada

        Raises:
            CamaNoDisponibleException: Si la cama no está disponible
        """
        # Verificar disponibilidad de cama
        if not cama.esta_disponible():
            raise CamaNoDisponibleException(cama, cama.get_estado())

        # Crear internación
        internacion = Internacion(
            paciente=paciente_ambulatorio,
            medico_responsable=medico_responsable,
            diagnostico_ingreso=diagnostico,
            fecha_ingreso=date.today()
        )

        # Asignar cama y sala
        internacion.asignar_cama(cama, sala)

        print(f"[OK] Paciente {paciente_ambulatorio.get_nombre()} internado en sala {sala.get_numero()}")
        return internacion

    def asignar_cama(
            self,
            paciente: 'PacienteInternado',
            cama: 'Cama',
            sala: 'Sala'
    ) -> None:
        """
        Asigna una cama a un paciente internado.

        Args:
            paciente: Paciente internado
            cama: Cama a asignar
            sala: Sala donde está la cama

        Raises:
            CamaNoDisponibleException: Si la cama no está disponible
        """
        if not cama.esta_disponible():
            raise CamaNoDisponibleException(cama, cama.get_estado())

        # Asignar paciente a cama
        cama.asignar_paciente(paciente)

        # Asignar cama y sala al paciente
        paciente.asignar_cama(cama)
        paciente.asignar_sala(sala)

        print(f"[OK] Cama {cama.get_numero()} asignada a {paciente.get_nombre()}")

    def dar_alta(
            self,
            internacion: Internacion,
            resumen_alta: str
    ) -> None:
        """
        Da de alta a un paciente internado.

        Args:
            internacion: Internación a finalizar
            resumen_alta: Resumen médico de alta

        Raises:
            ValueError: Si la internación no está activa
        """
        if not internacion.esta_activa():
            raise ValueError("La internación ya está finalizada")

        # Registrar alta
        internacion.dar_alta(date.today(), resumen_alta)

        # Liberar cama
        if internacion.get_cama():
            internacion.get_cama().liberar()

        # Liberar cama del paciente
        paciente = internacion.get_paciente()
        paciente.liberar_cama()
        paciente.registrar_egreso(date.today())

        print(f"[OK] Alta otorgada a {paciente.get_nombre()}")
        print(f"  Días de internación: {internacion.calcular_dias_internacion()}")
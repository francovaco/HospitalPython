"""
Servicio de gestión de tratamientos médicos.

Proporciona operaciones para gestionar tratamientos con Strategy Pattern.
"""

from typing import TYPE_CHECKING

from python_hospital.patrones.factory.tratamiento_factory import TratamientoFactory

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class TratamientoService:
    """Servicio para gestión de tratamientos médicos."""

    def crear_tratamiento(
            self,
            tipo: str,
            descripcion: str,
            paciente: 'Paciente',
            medico: 'Medico'
    ) -> 'Tratamiento':
        """
        Crea un tratamiento con estrategia inyectada.

        Args:
            tipo: Tipo de tratamiento ("Ambulatorio", "Internacion", "Intensivo")
            descripcion: Descripción del tratamiento
            paciente: Paciente a tratar
            medico: Médico responsable

        Returns:
            Tratamiento con estrategia inyectada
        """
        tratamiento = TratamientoFactory.crear_tratamiento(
            tipo=tipo,
            descripcion=descripcion,
            paciente=paciente,
            medico=medico
        )

        return tratamiento

    def prescribir_medicamento(
            self,
            tratamiento: 'Tratamiento',
            medicamento: 'Medicamento'
    ) -> None:
        """
        Prescribe un medicamento al tratamiento.

        Args:
            tratamiento: Tratamiento
            medicamento: Medicamento a prescribir
        """
        tratamiento.agregar_medicamento(medicamento)
        print(f"[OK] Medicamento {medicamento.get_nombre_generico()} prescrito")

    def iniciar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Inicia un tratamiento ejecutando su estrategia.

        Args:
            tratamiento: Tratamiento a iniciar

        Raises:
            ValueError: Si el tratamiento no tiene estrategia o medicamentos inválidos
        """
        # Ejecutar estrategia
        estrategia = tratamiento.get_estrategia()
        estrategia.aplicar_tratamiento(tratamiento)

        # Marcar como iniciado
        tratamiento.iniciar()

        # Agregar a historia clínica
        if tratamiento.get_paciente().get_historia_clinica():
            tratamiento.get_paciente().get_historia_clinica().agregar_tratamiento(tratamiento)

        print(f"[OK] Tratamiento iniciado para {tratamiento.get_paciente().get_nombre()}")

    def finalizar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Finaliza un tratamiento activo.

        Args:
            tratamiento: Tratamiento a finalizar

        Raises:
            ValueError: Si el tratamiento no está activo
        """
        if not tratamiento.esta_activo():
            raise ValueError("El tratamiento no está activo")

        tratamiento.finalizar()
        print(f"[OK] Tratamiento finalizado para {tratamiento.get_paciente().get_nombre()}")
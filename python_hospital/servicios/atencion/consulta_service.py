"""
Servicio de gestión de consultas médicas.

Proporciona operaciones para gestionar consultas ambulatorias.
"""

from typing import TYPE_CHECKING
from datetime import date

from python_hospital.entidades.atencion.consulta import Consulta
from python_hospital.entidades.atencion.diagnostico import Diagnostico

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class ConsultaService:
    """Servicio para gestión de consultas médicas."""

    def crear_consulta(
            self,
            paciente: 'Paciente',
            medico: 'Medico',
            motivo: str,
            fecha: date
    ) -> Consulta:
        """
        Crea una nueva consulta médica.

        Args:
            paciente: Paciente consultante
            medico: Médico que atiende
            motivo: Motivo de consulta
            fecha: Fecha de la consulta

        Returns:
            Consulta creada
        """
        consulta = Consulta(
            paciente=paciente,
            medico=medico,
            fecha=fecha,
            motivo=motivo
        )

        # Agregar a historia clínica si existe
        if paciente.get_historia_clinica():
            paciente.get_historia_clinica().agregar_consulta(consulta)

        return consulta

    def iniciar_consulta(self, consulta: Consulta) -> None:
        """
        Inicia una consulta programada.

        Args:
            consulta: Consulta a iniciar

        Raises:
            ValueError: Si la consulta no está en estado correcto
        """
        consulta.iniciar()
        print(f"[OK] Consulta {consulta.get_numero_consulta()} iniciada")

    def finalizar_consulta(
            self,
            consulta: Consulta,
            diagnostico: str,
            tratamiento: str = None
    ) -> None:
        """
        Finaliza una consulta con diagnóstico.

        Args:
            consulta: Consulta a finalizar
            diagnostico: Diagnóstico realizado
            tratamiento: Tratamiento indicado (opcional)

        Raises:
            ValueError: Si la consulta no está en estado correcto
        """
        # Crear diagnóstico
        diag = Diagnostico(
            descripcion=diagnostico,
            medico=consulta.get_medico(),
            fecha=consulta.get_fecha()
        )
        consulta.set_diagnostico(diag)

        # Agregar a historia clínica
        if consulta.get_paciente().get_historia_clinica():
            consulta.get_paciente().get_historia_clinica().agregar_diagnostico(diag)

        # Observaciones
        if tratamiento:
            consulta.set_observaciones(tratamiento)

        # Finalizar
        consulta.finalizar()
        print(f"[OK] Consulta {consulta.get_numero_consulta()} finalizada")

    def cancelar_consulta(self, consulta: Consulta) -> None:
        """
        Cancela una consulta programada.

        Args:
            consulta: Consulta a cancelar

        Raises:
            ValueError: Si la consulta no puede cancelarse
        """
        consulta.cancelar()
        print(f"[OK] Consulta {consulta.get_numero_consulta()} cancelada")

"""
Servicio de gestión de historias clínicas.

Proporciona operaciones para gestionar historias clínicas de pacientes.
"""

from typing import TYPE_CHECKING

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario
from python_hospital.excepciones.paciente_exception import PacienteNoEncontradoException

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.atencion.consulta import Consulta
    from python_hospital.entidades.atencion.diagnostico import Diagnostico
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class HistoriaClinicaService:
    """Servicio para gestión de historias clínicas."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registro = RegistroHospitalario.get_instance()

    def obtener_historia(self, paciente: 'Paciente'):
        """
        Obtiene la historia clínica de un paciente.

        Args:
            paciente: Paciente

        Returns:
            Historia clínica del paciente
        """
        historia = self._registro.buscar_historia_clinica(paciente.get_dni())
        if historia is None:
            raise ValueError(f"No existe historia clínica para paciente {paciente.get_dni()}")
        return historia

    def agregar_consulta(self, paciente: 'Paciente', consulta: 'Consulta') -> None:
        """
        Agrega una consulta a la historia clínica.

        Args:
            paciente: Paciente
            consulta: Consulta a agregar
        """
        historia = self.obtener_historia(paciente)
        historia.agregar_consulta(consulta)

    def agregar_diagnostico(self, paciente: 'Paciente', diagnostico: 'Diagnostico') -> None:
        """
        Agrega un diagnóstico a la historia clínica.

        Args:
            paciente: Paciente
            diagnostico: Diagnóstico a agregar
        """
        historia = self.obtener_historia(paciente)
        historia.agregar_diagnostico(diagnostico)

    def agregar_tratamiento(self, paciente: 'Paciente', tratamiento: 'Tratamiento') -> None:
        """
        Agrega un tratamiento a la historia clínica.

        Args:
            paciente: Paciente
            tratamiento: Tratamiento a agregar
        """
        historia = self.obtener_historia(paciente)
        historia.agregar_tratamiento(tratamiento)

    def registrar_alergia(self, paciente: 'Paciente', alergia: str) -> None:
        """
        Registra una alergia del paciente.

        Args:
            paciente: Paciente
            alergia: Descripción de la alergia
        """
        historia = self.obtener_historia(paciente)
        historia.registrar_alergia(alergia)

    def registrar_antecedente_familiar(self, paciente: 'Paciente', antecedente: str) -> None:
        """
        Registra un antecedente familiar.

        Args:
            paciente: Paciente
            antecedente: Descripción del antecedente
        """
        historia = self.obtener_historia(paciente)
        historia.registrar_antecedente_familiar(antecedente)

    def mostrar_historia_completa(self, paciente: 'Paciente') -> None:
        """
        Muestra la historia clínica completa de un paciente.

        Args:
            paciente: Paciente
        """
        historia = self.obtener_historia(paciente)
        print("=" * 70)
        print(f"HISTORIA CLÍNICA - {paciente.get_nombre()}")
        print("=" * 70)
        print(f"DNI: {paciente.get_dni()}")
        print(f"Fecha de nacimiento: {paciente.get_fecha_nacimiento()}")
        print(f"Tipo de sangre: {paciente.get_tipo_sangre()}")
        print(f"Edad: {paciente.calcular_edad()} años")
        print()

        # Alergias
        alergias = historia.get_alergias()
        if alergias:
            print("ALERGIAS:")
            for alergia in alergias:
                print(f"  - {alergia}")
            print()

        # Antecedentes familiares
        antecedentes = historia.get_antecedentes_familiares()
        if antecedentes:
            print("ANTECEDENTES FAMILIARES:")
            for antecedente in antecedentes:
                print(f"  - {antecedente}")
            print()

        # Diagnósticos
        diagnosticos = historia.get_diagnosticos()
        if diagnosticos:
            print("DIAGNÓSTICOS:")
            for diag in diagnosticos:
                print(f"  - {diag}")
            print()

        # Consultas
        consultas = historia.get_consultas()
        print(f"CONSULTAS: {len(consultas)} registradas")
        print()

        # Tratamientos
        tratamientos = historia.get_tratamientos()
        print(f"TRATAMIENTOS: {len(tratamientos)} registrados")
        print("=" * 70)

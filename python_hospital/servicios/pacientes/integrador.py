"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/pacientes
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/pacientes/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: historia_clinica_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/pacientes/historia_clinica_service.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/4: paciente_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/pacientes/paciente_service.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 4/4: signos_vitales_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/pacientes/signos_vitales_service.py
# ================================================================================

"""
Servicio de gestión de signos vitales.

Proporciona operaciones para registrar y validar signos vitales.
"""

from typing import TYPE_CHECKING

from constantes import (
    TEMPERATURA_CRITICA_BAJA,
    TEMPERATURA_CRITICA_ALTA,
    PRESION_SISTOLICA_CRITICA_BAJA,
    PRESION_SISTOLICA_CRITICA_ALTA,
    FRECUENCIA_CRITICA_BAJA,
    FRECUENCIA_CRITICA_ALTA
)
from python_hospital.entidades.pacientes.signos_vitales import SignosVitales

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente


class SignosVitalesService:
    """Servicio para gestión de signos vitales."""

    def registrar_signos(
            self,
            paciente: 'Paciente',
            temperatura: float,
            presion_sistolica: int,
            presion_diastolica: int,
            frecuencia_cardiaca: int,
            frecuencia_respiratoria: int,
            saturacion_oxigeno: int
    ) -> SignosVitales:
        """
        Registra signos vitales de un paciente.

        Args:
            paciente: Paciente
            temperatura: Temperatura corporal en °C
            presion_sistolica: Presión sistólica en mmHg
            presion_diastolica: Presión diastólica en mmHg
            frecuencia_cardiaca: Frecuencia cardíaca en lpm
            frecuencia_respiratoria: Frecuencia respiratoria en rpm
            saturacion_oxigeno: Saturación de oxígeno en %

        Returns:
            SignosVitales registrados
        """
        signos = SignosVitales(
            temperatura=temperatura,
            presion_sistolica=presion_sistolica,
            presion_diastolica=presion_diastolica,
            frecuencia_cardiaca=frecuencia_cardiaca,
            frecuencia_respiratoria=frecuencia_respiratoria,
            saturacion_oxigeno=saturacion_oxigeno
        )

        # Validar si están en rango crítico
        if not self.estan_en_rango_normal(signos):
            print(f" ALERTA: Signos vitales fuera de rango normal para {paciente.get_nombre()}")
            self.mostrar_alertas(signos)

        return signos

    def estan_en_rango_normal(self, signos: SignosVitales) -> bool:
        """
        Verifica si los signos vitales están en rango normal.

        Args:
            signos: Signos vitales a verificar

        Returns:
            True si están en rango normal, False si no
        """
        temperatura = signos.get_temperatura()
        presion_sistolica = signos.get_presion_sistolica()
        frecuencia = signos.get_frecuencia_cardiaca()

        # Verificar rangos críticos
        if temperatura < TEMPERATURA_CRITICA_BAJA or temperatura > TEMPERATURA_CRITICA_ALTA:
            return False

        if presion_sistolica < PRESION_SISTOLICA_CRITICA_BAJA or presion_sistolica > PRESION_SISTOLICA_CRITICA_ALTA:
            return False

        if frecuencia < FRECUENCIA_CRITICA_BAJA or frecuencia > FRECUENCIA_CRITICA_ALTA:
            return False

        return True

    def mostrar_alertas(self, signos: SignosVitales) -> None:
        """
        Muestra alertas de signos vitales fuera de rango.

        Args:
            signos: Signos vitales
        """
        temperatura = signos.get_temperatura()
        presion_sistolica = signos.get_presion_sistolica()
        frecuencia = signos.get_frecuencia_cardiaca()

        if temperatura < TEMPERATURA_CRITICA_BAJA:
            print(f"  Hipotermia: {temperatura}°C (normal: >36°C)")
        elif temperatura > TEMPERATURA_CRITICA_ALTA:
            print(f"  Hipertermia: {temperatura}°C (normal: <38.5°C)")

        if presion_sistolica < PRESION_SISTOLICA_CRITICA_BAJA:
            print(f"  Hipotensión: {presion_sistolica} mmHg (normal: >90 mmHg)")
        elif presion_sistolica > PRESION_SISTOLICA_CRITICA_ALTA:
            print(f"  Hipertensión: {presion_sistolica} mmHg (normal: <180 mmHg)")

        if frecuencia < FRECUENCIA_CRITICA_BAJA:
            print(f"  Bradicardia: {frecuencia} lpm (normal: >50 lpm)")
        elif frecuencia > FRECUENCIA_CRITICA_ALTA:
            print(f"  Taquicardia: {frecuencia} lpm (normal: <120 lpm)")


"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/atencion
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/atencion/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: consulta_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/atencion/consulta_service.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/4: internacion_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/atencion/internacion_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/4: tratamiento_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/atencion/tratamiento_service.py
# ================================================================================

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


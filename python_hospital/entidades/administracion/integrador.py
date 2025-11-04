"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 5
"""

# ================================================================================
# ARCHIVO 1/5: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/5: auditoria.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/auditoria.py
# ================================================================================

"""
Entidad Auditoria - Registro de auditoría inmutable.

Registra todas las operaciones críticas del sistema para trazabilidad
y cumplimiento normativo.
"""

from datetime import datetime
from enum import Enum


class TipoOperacion(Enum):
    """Tipos de operaciones auditables."""

    CREAR_PACIENTE = "Creación de paciente"
    MODIFICAR_PACIENTE = "Modificación de paciente"
    CREAR_CONSULTA = "Creación de consulta"
    FINALIZAR_CONSULTA = "Finalización de consulta"
    INTERNAR_PACIENTE = "Internación de paciente"
    DAR_ALTA = "Alta de paciente"
    DISPENSAR_MEDICAMENTO = "Dispensación de medicamento"
    CREAR_RECETA = "Creación de receta"
    ACCESO_HISTORIA_CLINICA = "Acceso a historia clínica"
    MODIFICAR_HISTORIA_CLINICA = "Modificación de historia clínica"
    GENERAR_FACTURA = "Generación de factura"
    PERSISTIR_DATOS = "Persistencia de datos"


class ResultadoOperacion(Enum):
    """Resultado de la operación."""

    EXITO = "Éxito"
    ERROR = "Error"
    ADVERTENCIA = "Advertencia"


class Auditoria:
    """Registro de auditoría inmutable."""

    def __init__(
            self,
            usuario: str,
            tipo_operacion: TipoOperacion,
            entidad: str,
            entidad_id: str,
            resultado: ResultadoOperacion,
            detalles: str = ""
    ):
        """
        Inicializa un registro de auditoría.

        Args:
            usuario: Usuario que ejecuta la operación
            tipo_operacion: Tipo de operación realizada
            entidad: Tipo de entidad afectada
            entidad_id: ID de la entidad afectada
            resultado: Resultado de la operación
            detalles: Detalles adicionales
        """
        self._timestamp = datetime.now()
        self._usuario = usuario
        self._tipo_operacion = tipo_operacion
        self._entidad = entidad
        self._entidad_id = entidad_id
        self._resultado = resultado
        self._detalles = detalles

    # Solo getters - inmutable
    def get_timestamp(self) -> datetime:
        """Retorna el timestamp del registro."""
        return self._timestamp

    def get_usuario(self) -> str:
        """Retorna el usuario."""
        return self._usuario

    def get_tipo_operacion(self) -> TipoOperacion:
        """Retorna el tipo de operación."""
        return self._tipo_operacion

    def get_entidad(self) -> str:
        """Retorna el tipo de entidad."""
        return self._entidad

    def get_entidad_id(self) -> str:
        """Retorna el ID de la entidad."""
        return self._entidad_id

    def get_resultado(self) -> ResultadoOperacion:
        """Retorna el resultado."""
        return self._resultado

    def get_detalles(self) -> str:
        """Retorna los detalles."""
        return self._detalles

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"[{self._timestamp.strftime('%Y-%m-%d %H:%M:%S')}] "
            f"{self._resultado.value} - {self._tipo_operacion.value}\n"
            f"  Usuario: {self._usuario}\n"
            f"  Entidad: {self._entidad} (ID: {self._entidad_id})\n"
            f"  Detalles: {self._detalles if self._detalles else 'N/A'}"
        )

# ================================================================================
# ARCHIVO 3/5: facturacion.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/facturacion.py
# ================================================================================

"""
Entidad Facturacion - Factura de servicios médicos.

Representa una factura con items de servicios y cálculo de totales
considerando cobertura de obra social.
"""

from datetime import date
from typing import TYPE_CHECKING, List, Tuple, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.pacientes.obra_social import ObraSocial


class Facturacion:
    """Factura de servicios médicos."""

    _contador_facturas = 0

    def __init__(
            self,
            paciente: 'Paciente',
            fecha_emision: date
    ):
        """
        Inicializa una factura.

        Args:
            paciente: Paciente a facturar
            fecha_emision: Fecha de emisión
        """
        Facturacion._contador_facturas += 1
        self._numero_factura = f"F-{date.today().year}-{Facturacion._contador_facturas:06d}"
        self._paciente = paciente
        self._fecha_emision = fecha_emision
        self._items: List[Tuple[str, float]] = []  # (descripción, monto)
        self._subtotal = 0.0
        self._descuento_obra_social = 0.0
        self._total = 0.0

    def get_numero_factura(self) -> str:
        """Retorna el número de factura."""
        return self._numero_factura

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente."""
        return self._paciente

    def get_fecha_emision(self) -> date:
        """Retorna la fecha de emisión."""
        return self._fecha_emision

    def get_items(self) -> List[Tuple[str, float]]:
        """Retorna copia de la lista de items."""
        return self._items.copy()

    def agregar_item(self, descripcion: str, monto: float) -> None:
        """
        Agrega un item a la factura.

        Args:
            descripcion: Descripción del servicio
            monto: Monto del servicio

        Raises:
            ValueError: Si el monto es negativo
        """
        if monto < 0:
            raise ValueError("El monto no puede ser negativo")

        self._items.append((descripcion, monto))
        self._subtotal += monto
        self._recalcular_total()

    def get_subtotal(self) -> float:
        """Retorna el subtotal sin descuentos."""
        return self._subtotal

    def get_descuento_obra_social(self) -> float:
        """Retorna el descuento por obra social."""
        return self._descuento_obra_social

    def get_total(self) -> float:
        """Retorna el total a pagar."""
        return self._total

    def aplicar_cobertura_obra_social(self, obra_social: 'ObraSocial') -> None:
        """
        Aplica la cobertura de obra social.

        Args:
            obra_social: Obra social del paciente
        """
        porcentaje = obra_social.get_porcentaje_cobertura()
        self._descuento_obra_social = self._subtotal * (porcentaje / 100)
        self._recalcular_total()

    def _recalcular_total(self) -> None:
        """Recalcula el total a pagar."""
        self._total = self._subtotal - self._descuento_obra_social

    def imprimir(self) -> None:
        """Imprime la factura en consola."""
        print("=" * 60)
        print(f"FACTURA: {self._numero_factura}")
        print(f"Fecha: {self._fecha_emision}")
        print(f"Paciente: {self._paciente.get_nombre()}")
        print(f"DNI: {self._paciente.get_dni()}")
        print("=" * 60)
        print("\nItems:")
        print("-" * 60)

        for descripcion, monto in self._items:
            print(f"  {descripcion:<40} ${monto:>12,.2f}")

        print("-" * 60)
        print(f"{'Subtotal':<40} ${self._subtotal:>12,.2f}")

        if self._descuento_obra_social > 0:
            print(f"{'Descuento Obra Social':<40} -${self._descuento_obra_social:>11,.2f}")

        print("=" * 60)
        print(f"{'TOTAL A PAGAR':<40} ${self._total:>12,.2f}")
        print("=" * 60)

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Factura {self._numero_factura} - {self._paciente.get_nombre()}\n"
            f"Total: ${self._total:,.2f}"
        )

# ================================================================================
# ARCHIVO 4/5: historia_clinica.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/historia_clinica.py
# ================================================================================

"""
Entidad HistoriaClinica - Historia clínica del paciente.

Contiene el historial médico completo del paciente incluyendo
consultas, diagnósticos, tratamientos e internaciones.
"""

from typing import TYPE_CHECKING, List
from datetime import datetime

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.atencion.consulta import Consulta
    from python_hospital.entidades.atencion.diagnostico import Diagnostico
    from python_hospital.entidades.atencion.tratamiento import Tratamiento
    from python_hospital.entidades.atencion.internacion import Internacion


class HistoriaClinica:
    """Historia clínica completa del paciente."""

    def __init__(self, paciente: 'Paciente'):
        """
        Inicializa una historia clínica.

        Args:
            paciente: Paciente propietario de la historia
        """
        self._paciente = paciente
        self._fecha_creacion = datetime.now()
        self._consultas: List['Consulta'] = []
        self._diagnosticos: List['Diagnostico'] = []
        self._tratamientos: List['Tratamiento'] = []
        self._internaciones: List['Internacion'] = []
        self._alergias: List[str] = []
        self._antecedentes_familiares: List[str] = []

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente propietario."""
        return self._paciente

    def get_fecha_creacion(self) -> datetime:
        """Retorna la fecha de creación."""
        return self._fecha_creacion

    def get_consultas(self) -> List['Consulta']:
        """Retorna copia de la lista de consultas."""
        return self._consultas.copy()

    def agregar_consulta(self, consulta: 'Consulta') -> None:
        """
        Agrega una consulta a la historia.

        Args:
            consulta: Consulta a agregar
        """
        self._consultas.append(consulta)

    def get_diagnosticos(self) -> List['Diagnostico']:
        """Retorna copia de la lista de diagnósticos."""
        return self._diagnosticos.copy()

    def agregar_diagnostico(self, diagnostico: 'Diagnostico') -> None:
        """
        Agrega un diagnóstico a la historia.

        Args:
            diagnostico: Diagnóstico a agregar
        """
        self._diagnosticos.append(diagnostico)

    def get_tratamientos(self) -> List['Tratamiento']:
        """Retorna copia de la lista de tratamientos."""
        return self._tratamientos.copy()

    def agregar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Agrega un tratamiento a la historia.

        Args:
            tratamiento: Tratamiento a agregar
        """
        self._tratamientos.append(tratamiento)

    def get_internaciones(self) -> List['Internacion']:
        """Retorna copia de la lista de internaciones."""
        return self._internaciones.copy()

    def agregar_internacion(self, internacion: 'Internacion') -> None:
        """
        Agrega una internación a la historia.

        Args:
            internacion: Internación a agregar
        """
        self._internaciones.append(internacion)

    def get_alergias(self) -> List[str]:
        """Retorna copia de la lista de alergias."""
        return self._alergias.copy()

    def registrar_alergia(self, alergia: str) -> None:
        """
        Registra una alergia.

        Args:
            alergia: Descripción de la alergia
        """
        if alergia and alergia.strip():
            self._alergias.append(alergia.strip())

    def get_antecedentes_familiares(self) -> List[str]:
        """Retorna copia de la lista de antecedentes familiares."""
        return self._antecedentes_familiares.copy()

    def registrar_antecedente_familiar(self, antecedente: str) -> None:
        """
        Registra un antecedente familiar.

        Args:
            antecedente: Descripción del antecedente
        """
        if antecedente and antecedente.strip():
            self._antecedentes_familiares.append(antecedente.strip())

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Historia Clínica - {self._paciente.get_nombre()}\n"
            f"Fecha creación: {self._fecha_creacion.strftime('%Y-%m-%d')}\n"
            f"Consultas: {len(self._consultas)}\n"
            f"Diagnósticos: {len(self._diagnosticos)}\n"
            f"Tratamientos: {len(self._tratamientos)}\n"
            f"Internaciones: {len(self._internaciones)}\n"
            f"Alergias: {len(self._alergias)}\n"
            f"Antecedentes familiares: {len(self._antecedentes_familiares)}"
        )

# ================================================================================
# ARCHIVO 5/5: registro_internacion.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/registro_internacion.py
# ================================================================================

"""
Entidad RegistroInternacion - Registro completo de internación.

Vincula todos los datos de una internación incluyendo paciente,
sala, cama, tratamientos y evolución.
"""

from datetime import date, datetime
from typing import TYPE_CHECKING, Optional, List

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.infraestructura.cama import Cama
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.personal.enfermero import Enfermero
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class RegistroInternacion:
    """Registro completo de internación."""

    _contador_registros = 0

    def __init__(
            self,
            paciente: 'PacienteInternado',
            sala: 'Sala',
            cama: 'Cama',
            medico_responsable: 'Medico',
            diagnostico_ingreso: str
    ):
        """
        Inicializa un registro de internación.

        Args:
            paciente: Paciente internado
            sala: Sala asignada
            cama: Cama asignada
            medico_responsable: Médico responsable
            diagnostico_ingreso: Diagnóstico de ingreso
        """
        RegistroInternacion._contador_registros += 1
        self._numero_registro = f"INT-{date.today().year}-{RegistroInternacion._contador_registros:06d}"
        self._paciente = paciente
        self._sala = sala
        self._cama = cama
        self._medico_responsable = medico_responsable
        self._diagnostico_ingreso = diagnostico_ingreso
        self._fecha_hora_ingreso = datetime.now()
        self._fecha_hora_egreso: Optional[datetime] = None
        self._enfermeros_asignados: List['Enfermero'] = []
        self._tratamientos: List['Tratamiento'] = []
        self._evoluciones: List[str] = []
        self._resumen_alta: Optional[str] = None

    def get_numero_registro(self) -> str:
        """Retorna el número de registro."""
        return self._numero_registro

    def get_paciente(self) -> 'PacienteInternado':
        """Retorna el paciente."""
        return self._paciente

    def get_sala(self) -> 'Sala':
        """Retorna la sala."""
        return self._sala

    def get_cama(self) -> 'Cama':
        """Retorna la cama."""
        return self._cama

    def get_medico_responsable(self) -> 'Medico':
        """Retorna el médico responsable."""
        return self._medico_responsable

    def set_medico_responsable(self, medico: 'Medico') -> None:
        """Establece el médico responsable."""
        self._medico_responsable = medico

    def get_diagnostico_ingreso(self) -> str:
        """Retorna el diagnóstico de ingreso."""
        return self._diagnostico_ingreso

    def get_fecha_hora_ingreso(self) -> datetime:
        """Retorna la fecha y hora de ingreso."""
        return self._fecha_hora_ingreso

    def get_fecha_hora_egreso(self) -> Optional[datetime]:
        """Retorna la fecha y hora de egreso."""
        return self._fecha_hora_egreso

    def get_enfermeros_asignados(self) -> List['Enfermero']:
        """Retorna copia de la lista de enfermeros."""
        return self._enfermeros_asignados.copy()

    def asignar_enfermero(self, enfermero: 'Enfermero') -> None:
        """
        Asigna un enfermero a la internación.

        Args:
            enfermero: Enfermero a asignar
        """
        if enfermero not in self._enfermeros_asignados:
            self._enfermeros_asignados.append(enfermero)

    def get_tratamientos(self) -> List['Tratamiento']:
        """Retorna copia de la lista de tratamientos."""
        return self._tratamientos.copy()

    def agregar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Agrega un tratamiento a la internación.

        Args:
            tratamiento: Tratamiento a agregar
        """
        self._tratamientos.append(tratamiento)

    def get_evoluciones(self) -> List[str]:
        """Retorna copia de la lista de evoluciones."""
        return self._evoluciones.copy()

    def registrar_evolucion(self, evolucion: str) -> None:
        """
        Registra una evolución del paciente.

        Args:
            evolucion: Texto de la evolución
        """
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self._evoluciones.append(f"[{timestamp}] {evolucion}")

    def get_resumen_alta(self) -> Optional[str]:
        """Retorna el resumen de alta."""
        return self._resumen_alta

    def registrar_alta(self, resumen: str) -> None:
        """
        Registra el alta del paciente.

        Args:
            resumen: Resumen de alta
        """
        self._fecha_hora_egreso = datetime.now()
        self._resumen_alta = resumen

    def esta_activa(self) -> bool:
        """Verifica si la internación está activa."""
        return self._fecha_hora_egreso is None

    def calcular_duracion_horas(self) -> float:
        """
        Calcula la duración de la internación en horas.

        Returns:
            Horas de internación
        """
        fecha_fin = self._fecha_hora_egreso if self._fecha_hora_egreso else datetime.now()
        duracion = fecha_fin - self._fecha_hora_ingreso
        return duracion.total_seconds() / 3600

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Activa" if self.esta_activa() else "Finalizada"
        return (
            f"Registro {self._numero_registro} - {estado}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Sala: {self._sala.get_numero()} - Cama: {self._cama.get_numero()}\n"
            f"Médico: {self._medico_responsable.get_nombre()}\n"
            f"Ingreso: {self._fecha_hora_ingreso.strftime('%Y-%m-%d %H:%M')}\n"
            f"Diagnóstico: {self._diagnostico_ingreso}"
        )


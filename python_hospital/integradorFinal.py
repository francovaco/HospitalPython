"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital
Fecha de generacion: 2025-11-04 15:43:11
Total de archivos integrados: 100
Total de directorios procesados: 25
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. __init__.py
#
# DIRECTORIO: entidades
#   2. __init__.py
#
# DIRECTORIO: entidades/administracion
#   3. __init__.py
#   4. auditoria.py
#   5. facturacion.py
#   6. historia_clinica.py
#   7. registro_internacion.py
#
# DIRECTORIO: entidades/atencion
#   8. __init__.py
#   9. consulta.py
#   10. diagnostico.py
#   11. estado_atencion.py
#   12. internacion.py
#   13. receta_medica.py
#   14. tratamiento.py
#
# DIRECTORIO: entidades/farmacia
#   15. __init__.py
#   16. administracion.py
#   17. medicamento.py
#   18. presentacion.py
#   19. stock_farmacia.py
#   20. tipo_medicamento.py
#
# DIRECTORIO: entidades/infraestructura
#   21. __init__.py
#   22. cama.py
#   23. equipamiento_medico.py
#   24. quirofano.py
#   25. sala.py
#   26. tipo_sala.py
#   27. uci.py
#
# DIRECTORIO: entidades/pacientes
#   28. __init__.py
#   29. obra_social.py
#   30. paciente.py
#   31. paciente_ambulatorio.py
#   32. paciente_internado.py
#   33. paciente_uci.py
#   34. signos_vitales.py
#   35. tipo_sangre.py
#
# DIRECTORIO: entidades/personal
#   36. __init__.py
#   37. enfermero.py
#   38. especialidad.py
#   39. guardia.py
#   40. matricula_profesional.py
#   41. medico.py
#   42. turno.py
#
# DIRECTORIO: excepciones
#   43. __init__.py
#   44. cama_no_disponible_exception.py
#   45. credencial_invalida_exception.py
#   46. hospital_exception.py
#   47. medicamento_agotado_exception.py
#   48. paciente_exception.py
#   49. persistencia_exception.py
#
# DIRECTORIO: monitoreo
#   50. __init__.py
#
# DIRECTORIO: monitoreo/control
#   51. __init__.py
#   52. alerta_critica_task.py
#
# DIRECTORIO: monitoreo/sensores
#   53. __init__.py
#   54. monitor_frecuencia_task.py
#   55. monitor_presion_task.py
#   56. monitor_temperatura_task.py
#
# DIRECTORIO: patrones
#   57. __init__.py
#
# DIRECTORIO: patrones/factory
#   58. __init__.py
#   59. paciente_factory.py
#   60. tratamiento_factory.py
#
# DIRECTORIO: patrones/observer
#   61. __init__.py
#   62. evento_critico.py
#   63. observable.py
#   64. observer.py
#
# DIRECTORIO: patrones/singleton
#   65. __init__.py
#   66. registro_hospitalario.py
#
# DIRECTORIO: patrones/strategy
#   67. __init__.py
#   68. tratamiento_ambulatorio.py
#   69. tratamiento_intensivo.py
#   70. tratamiento_internacion.py
#   71. tratamiento_strategy.py
#
# DIRECTORIO: servicios
#   72. __init__.py
#
# DIRECTORIO: servicios/administreacion
#   73. __init__.py
#   74. facturacion_service.py
#   75. persistencia_service.py
#   76. registro_service.py
#
# DIRECTORIO: servicios/atencion
#   77. __init__.py
#   78. consulta_service.py
#   79. internacion_service.py
#   80. tratamiento_service.py
#
# DIRECTORIO: servicios/farmacia
#   81. __init__.py
#   82. administracion_service.py
#   83. medicamento_service.py
#   84. stock_service.py
#
# DIRECTORIO: servicios/infraestructura
#   85. __init__.py
#   86. cama_service.py
#   87. equipamiento_service.py
#   88. sala_service.py
#
# DIRECTORIO: servicios/pacientes
#   89. __init__.py
#   90. historia_clinica_service.py
#   91. paciente_service.py
#   92. signos_vitales_service.py
#
# DIRECTORIO: servicios/personal
#   93. __init__.py
#   94. enfermero_service.py
#   95. guardia_service.py
#   96. medico_service.py
#
# DIRECTORIO: utils
#   97. __init__.py
#   98. formateadores.py
#   99. generadores.py
#   100. validadores.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/100: __init__.py
# Directorio: .
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: entidades
################################################################################

# ==============================================================================
# ARCHIVO 2/100: __init__.py
# Directorio: entidades
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: entidades/administracion
################################################################################

# ==============================================================================
# ARCHIVO 3/100: __init__.py
# Directorio: entidades/administracion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 4/100: auditoria.py
# Directorio: entidades/administracion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/auditoria.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 5/100: facturacion.py
# Directorio: entidades/administracion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/facturacion.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 6/100: historia_clinica.py
# Directorio: entidades/administracion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/historia_clinica.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 7/100: registro_internacion.py
# Directorio: entidades/administracion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/administracion/registro_internacion.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: entidades/atencion
################################################################################

# ==============================================================================
# ARCHIVO 8/100: __init__.py
# Directorio: entidades/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 9/100: consulta.py
# Directorio: entidades/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/consulta.py
# ==============================================================================

"""
Entidad Consulta - Consulta médica ambulatoria.

Representa una consulta médica con médico, paciente, motivo y diagnóstico.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional

from python_hospital.entidades.atencion.estado_atencion import EstadoAtencion

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.atencion.diagnostico import Diagnostico
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class Consulta:
    """Consulta médica ambulatoria."""

    _contador_consultas = 0

    def __init__(
            self,
            paciente: 'Paciente',
            medico: 'Medico',
            fecha: date,
            motivo: str
    ):
        """
        Inicializa una consulta médica.

        Args:
            paciente: Paciente consultante
            medico: Médico que atiende
            fecha: Fecha de la consulta
            motivo: Motivo de consulta
        """
        Consulta._contador_consultas += 1
        self._numero_consulta = f"C-{date.today().year}-{Consulta._contador_consultas:06d}"
        self._paciente = paciente
        self._medico = medico
        self._fecha = fecha
        self._motivo = motivo
        self._estado = EstadoAtencion.PROGRAMADA
        self._diagnostico: Optional['Diagnostico'] = None
        self._tratamiento: Optional['Tratamiento'] = None
        self._observaciones: Optional[str] = None

    def get_numero_consulta(self) -> str:
        """Retorna el número de consulta."""
        return self._numero_consulta

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente."""
        return self._paciente

    def get_medico(self) -> 'Medico':
        """Retorna el médico."""
        return self._medico

    def get_fecha(self) -> date:
        """Retorna la fecha de la consulta."""
        return self._fecha

    def get_motivo(self) -> str:
        """Retorna el motivo de consulta."""
        return self._motivo

    def set_motivo(self, motivo: str) -> None:
        """Establece el motivo de consulta."""
        if not motivo or not motivo.strip():
            raise ValueError("El motivo no puede estar vacío")
        self._motivo = motivo

    def get_estado(self) -> EstadoAtencion:
        """Retorna el estado de la consulta."""
        return self._estado

    def iniciar(self) -> None:
        """Inicia la consulta."""
        if self._estado == EstadoAtencion.PROGRAMADA:
            self._estado = EstadoAtencion.EN_CURSO
        else:
            raise ValueError(f"No se puede iniciar consulta en estado {self._estado}")

    def finalizar(self) -> None:
        """Finaliza la consulta."""
        if self._estado == EstadoAtencion.EN_CURSO:
            self._estado = EstadoAtencion.FINALIZADA
        else:
            raise ValueError(f"No se puede finalizar consulta en estado {self._estado}")

    def cancelar(self) -> None:
        """Cancela la consulta."""
        if self._estado == EstadoAtencion.PROGRAMADA:
            self._estado = EstadoAtencion.CANCELADA
        else:
            raise ValueError(f"Solo se pueden cancelar consultas programadas")

    def get_diagnostico(self) -> Optional['Diagnostico']:
        """Retorna el diagnóstico."""
        return self._diagnostico

    def set_diagnostico(self, diagnostico: 'Diagnostico') -> None:
        """Establece el diagnóstico."""
        self._diagnostico = diagnostico

    def get_tratamiento(self) -> Optional['Tratamiento']:
        """Retorna el tratamiento."""
        return self._tratamiento

    def set_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """Establece el tratamiento."""
        self._tratamiento = tratamiento

    def get_observaciones(self) -> Optional[str]:
        """Retorna las observaciones."""
        return self._observaciones

    def set_observaciones(self, observaciones: str) -> None:
        """Establece las observaciones."""
        self._observaciones = observaciones

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Consulta {self._numero_consulta} - {self._estado.value}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Médico: {self._medico.get_nombre()}\n"
            f"Fecha: {self._fecha}\n"
            f"Motivo: {self._motivo}"
        )

# ==============================================================================
# ARCHIVO 10/100: diagnostico.py
# Directorio: entidades/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/diagnostico.py
# ==============================================================================

"""
Entidad Diagnostico - Diagnóstico médico.

Representa un diagnóstico médico con código CIE-10 y nivel de gravedad.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.personal.medico import Medico


class Diagnostico:
    """Diagnóstico médico."""

    def __init__(
            self,
            descripcion: str,
            medico: 'Medico',
            fecha: date,
            codigo_cie10: Optional[str] = None,
            gravedad: str = "Leve"
    ):
        """
        Inicializa un diagnóstico.

        Args:
            descripcion: Descripción del diagnóstico
            medico: Médico que diagnostica
            fecha: Fecha del diagnóstico
            codigo_cie10: Código CIE-10 (opcional)
            gravedad: Nivel de gravedad (Leve, Moderado, Grave)

        Raises:
            ValueError: Si la gravedad no es válida
        """
        gravedades_validas = ["Leve", "Moderado", "Grave"]
        if gravedad not in gravedades_validas:
            raise ValueError(f"Gravedad debe ser una de: {gravedades_validas}")

        self._descripcion = descripcion
        self._medico = medico
        self._fecha = fecha
        self._codigo_cie10 = codigo_cie10
        self._gravedad = gravedad
        self._activo = True

    def get_descripcion(self) -> str:
        """Retorna la descripción del diagnóstico."""
        return self._descripcion

    def set_descripcion(self, descripcion: str) -> None:
        """Establece la descripción del diagnóstico."""
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía")
        self._descripcion = descripcion

    def get_medico(self) -> 'Medico':
        """Retorna el médico que diagnosticó."""
        return self._medico

    def get_fecha(self) -> date:
        """Retorna la fecha del diagnóstico."""
        return self._fecha

    def get_codigo_cie10(self) -> Optional[str]:
        """Retorna el código CIE-10."""
        return self._codigo_cie10

    def set_codigo_cie10(self, codigo: str) -> None:
        """Establece el código CIE-10."""
        self._codigo_cie10 = codigo

    def get_gravedad(self) -> str:
        """Retorna el nivel de gravedad."""
        return self._gravedad

    def set_gravedad(self, gravedad: str) -> None:
        """
        Establece el nivel de gravedad.

        Args:
            gravedad: Nivel de gravedad

        Raises:
            ValueError: Si la gravedad no es válida
        """
        gravedades_validas = ["Leve", "Moderado", "Grave"]
        if gravedad not in gravedades_validas:
            raise ValueError(f"Gravedad debe ser una de: {gravedades_validas}")
        self._gravedad = gravedad

    def esta_activo(self) -> bool:
        """Retorna si el diagnóstico está activo."""
        return self._activo

    def marcar_como_resuelto(self) -> None:
        """Marca el diagnóstico como resuelto."""
        self._activo = False

    def reactivar(self) -> None:
        """Reactiva el diagnóstico."""
        self._activo = True

    def __str__(self) -> str:
        """Retorna representación en string."""
        codigo = f" [{self._codigo_cie10}]" if self._codigo_cie10 else ""
        estado = "Activo" if self._activo else "Resuelto"
        return (
            f"{self._descripcion}{codigo}\n"
            f"  Gravedad: {self._gravedad} - Estado: {estado}\n"
            f"  Médico: {self._medico.get_nombre()} - Fecha: {self._fecha}"
        )

# ==============================================================================
# ARCHIVO 11/100: estado_atencion.py
# Directorio: entidades/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/estado_atencion.py
# ==============================================================================

"""
Enumeración de estados de atención médica.

Define los estados posibles para consultas y atenciones.
"""

from enum import Enum


class EstadoAtencion(Enum):
    """Estados de atención médica."""

    PROGRAMADA = "Programada"
    EN_CURSO = "En curso"
    FINALIZADA = "Finalizada"
    CANCELADA = "Cancelada"

    def __str__(self) -> str:
        """Retorna representación en string del estado."""
        return self.value

# ==============================================================================
# ARCHIVO 12/100: internacion.py
# Directorio: entidades/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/internacion.py
# ==============================================================================

"""
Entidad Internacion - Internación hospitalaria.

Representa una internación con fechas, diagnóstico y evolución.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.infraestructura.cama import Cama
    from python_hospital.entidades.infraestructura.sala import Sala


class Internacion:
    """Internación hospitalaria."""

    def __init__(
            self,
            paciente: 'PacienteInternado',
            medico_responsable: 'Medico',
            diagnostico_ingreso: str,
            fecha_ingreso: date
    ):
        """
        Inicializa una internación.

        Args:
            paciente: Paciente internado
            medico_responsable: Médico responsable
            diagnostico_ingreso: Diagnóstico de ingreso
            fecha_ingreso: Fecha de ingreso
        """
        self._paciente = paciente
        self._medico_responsable = medico_responsable
        self._diagnostico_ingreso = diagnostico_ingreso
        self._fecha_ingreso = fecha_ingreso
        self._fecha_egreso: Optional[date] = None
        self._cama: Optional['Cama'] = None
        self._sala: Optional['Sala'] = None
        self._resumen_alta: Optional[str] = None

    def get_paciente(self) -> 'PacienteInternado':
        """Retorna el paciente."""
        return self._paciente

    def get_medico_responsable(self) -> 'Medico':
        """Retorna el médico responsable."""
        return self._medico_responsable

    def set_medico_responsable(self, medico: 'Medico') -> None:
        """Establece el médico responsable."""
        self._medico_responsable = medico

    def get_diagnostico_ingreso(self) -> str:
        """Retorna el diagnóstico de ingreso."""
        return self._diagnostico_ingreso

    def get_fecha_ingreso(self) -> date:
        """Retorna la fecha de ingreso."""
        return self._fecha_ingreso

    def get_fecha_egreso(self) -> Optional[date]:
        """Retorna la fecha de egreso."""
        return self._fecha_egreso

    def get_cama(self) -> Optional['Cama']:
        """Retorna la cama asignada."""
        return self._cama

    def asignar_cama(self, cama: 'Cama', sala: 'Sala') -> None:
        """
        Asigna una cama y sala a la internación.

        Args:
            cama: Cama a asignar
            sala: Sala donde está la cama
        """
        self._cama = cama
        self._sala = sala

    def get_sala(self) -> Optional['Sala']:
        """Retorna la sala asignada."""
        return self._sala

    def get_resumen_alta(self) -> Optional[str]:
        """Retorna el resumen de alta."""
        return self._resumen_alta

    def dar_alta(self, fecha_egreso: date, resumen_alta: str) -> None:
        """
        Registra el alta del paciente.

        Args:
            fecha_egreso: Fecha de egreso
            resumen_alta: Resumen de alta

        Raises:
            ValueError: Si fecha de egreso es anterior al ingreso
        """
        if fecha_egreso < self._fecha_ingreso:
            raise ValueError("La fecha de egreso no puede ser anterior al ingreso")

        self._fecha_egreso = fecha_egreso
        self._resumen_alta = resumen_alta

    def esta_activa(self) -> bool:
        """Verifica si la internación está activa."""
        return self._fecha_egreso is None

    def calcular_dias_internacion(self) -> int:
        """
        Calcula los días de internación.

        Returns:
            Días de internación (hasta hoy si no hay egreso)
        """
        fecha_fin = self._fecha_egreso if self._fecha_egreso else date.today()
        return (fecha_fin - self._fecha_ingreso).days

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Activa" if self.esta_activa() else "Finalizada"
        dias = self.calcular_dias_internacion()
        sala_str = f" - Sala {self._sala.get_numero()}" if self._sala else ""

        return (
            f"Internación {estado}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Médico: {self._medico_responsable.get_nombre()}\n"
            f"Diagnóstico: {self._diagnostico_ingreso}\n"
            f"Ingreso: {self._fecha_ingreso}{sala_str}\n"
            f"Días internación: {dias}"
        )

# ==============================================================================
# ARCHIVO 13/100: receta_medica.py
# Directorio: entidades/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/receta_medica.py
# ==============================================================================

"""
Entidad RecetaMedica - Receta médica con medicamentos prescritos.

Representa una receta médica con validez y medicamentos con dosis.
"""

from datetime import date, timedelta
from typing import TYPE_CHECKING, List, Tuple

from constantes import VALIDEZ_RECETA_DIAS

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class RecetaMedica:
    """Receta médica con medicamentos prescritos."""

    def __init__(
            self,
            numero_receta: str,
            paciente: 'Paciente',
            medico: 'Medico',
            fecha_emision: date,
            validez_dias: int = VALIDEZ_RECETA_DIAS
    ):
        """
        Inicializa una receta médica.

        Args:
            numero_receta: Número único de receta
            paciente: Paciente
            medico: Médico prescriptor
            fecha_emision: Fecha de emisión
            validez_dias: Días de validez (default 30)

        Raises:
            ValueError: Si validez_dias no es positivo
        """
        if validez_dias <= 0:
            raise ValueError("La validez debe ser un número positivo de días")

        self._numero_receta = numero_receta
        self._paciente = paciente
        self._medico = medico
        self._fecha_emision = fecha_emision
        self._validez_dias = validez_dias
        self._fecha_vencimiento = fecha_emision + timedelta(days=validez_dias)
        self._medicamentos: List[Tuple['Medicamento', str, str]] = []  # (medicamento, dosis, duración)
        self._dispensada = False

    def get_numero_receta(self) -> str:
        """Retorna el número de receta."""
        return self._numero_receta

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente."""
        return self._paciente

    def get_medico(self) -> 'Medico':
        """Retorna el médico prescriptor."""
        return self._medico

    def get_fecha_emision(self) -> date:
        """Retorna la fecha de emisión."""
        return self._fecha_emision

    def get_validez_dias(self) -> int:
        """Retorna los días de validez."""
        return self._validez_dias

    def get_fecha_vencimiento(self) -> date:
        """Retorna la fecha de vencimiento."""
        return self._fecha_vencimiento

    def get_medicamentos(self) -> List[Tuple['Medicamento', str, str]]:
        """Retorna copia de la lista de medicamentos con dosis."""
        return self._medicamentos.copy()

    def agregar_medicamento(
            self,
            medicamento: 'Medicamento',
            dosis: str,
            duracion: str
    ) -> None:
        """
        Agrega un medicamento a la receta.

        Args:
            medicamento: Medicamento a prescribir
            dosis: Dosis e indicaciones (ej: "400mg cada 8 horas")
            duracion: Duración del tratamiento (ej: "7 días")
        """
        self._medicamentos.append((medicamento, dosis, duracion))

    def esta_vigente(self) -> bool:
        """Verifica si la receta está vigente."""
        return date.today() <= self._fecha_vencimiento and not self._dispensada

    def fue_dispensada(self) -> bool:
        """Retorna si la receta fue dispensada."""
        return self._dispensada

    def marcar_como_dispensada(self) -> None:
        """Marca la receta como dispensada."""
        if not self.esta_vigente():
            raise ValueError("No se puede dispensar una receta vencida")
        self._dispensada = True

    def imprimir(self) -> None:
        """Imprime la receta en consola."""
        print("=" * 60)
        print(f"RECETA MÉDICA: {self._numero_receta}")
        print("=" * 60)
        print(f"Fecha de emisión: {self._fecha_emision}")
        print(f"Válida hasta: {self._fecha_vencimiento}")
        print()
        print(f"Paciente: {self._paciente.get_nombre()}")
        print(f"DNI: {self._paciente.get_dni()}")
        print()
        print(f"Médico: {self._medico.get_nombre()}")
        print(f"Matrícula: {self._medico.get_matricula().get_numero()}")
        print(f"Especialidad: {self._medico.get_especialidad()}")
        print()
        print("MEDICAMENTOS PRESCRITOS:")
        print("-" * 60)

        for i, (medicamento, dosis, duracion) in enumerate(self._medicamentos, 1):
            print(f"{i}. {medicamento.get_nombre_generico()}")
            print(f"   Dosis: {dosis}")
            print(f"   Duración: {duracion}")
            print()

        print("=" * 60)
        estado = "DISPENSADA" if self._dispensada else "VIGENTE"
        print(f"Estado: {estado}")
        print("=" * 60)

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Dispensada" if self._dispensada else ("Vigente" if self.esta_vigente() else "Vencida")
        return (
            f"Receta {self._numero_receta} - {estado}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Medicamentos: {len(self._medicamentos)}"
        )

# ==============================================================================
# ARCHIVO 14/100: tratamiento.py
# Directorio: entidades/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/tratamiento.py
# ==============================================================================

"""
Entidad Tratamiento - Tratamiento médico con estrategia.

Representa un tratamiento con medicamentos y estrategia de aplicación.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional, List

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.farmacia.medicamento import Medicamento
    from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy


class Tratamiento:
    """Tratamiento médico con estrategia."""

    def __init__(
            self,
            descripcion: str,
            paciente: 'Paciente',
            medico: 'Medico'
    ):
        """
        Inicializa un tratamiento.

        Args:
            descripcion: Descripción del tratamiento
            paciente: Paciente a tratar
            medico: Médico prescriptor
        """
        self._descripcion = descripcion
        self._paciente = paciente
        self._medico = medico
        self._fecha_inicio: Optional[date] = None
        self._medicamentos: List['Medicamento'] = []
        self._estrategia: Optional['TratamientoStrategy'] = None
        self._activo = False

    def get_descripcion(self) -> str:
        """Retorna la descripción del tratamiento."""
        return self._descripcion

    def set_descripcion(self, descripcion: str) -> None:
        """Establece la descripción del tratamiento."""
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía")
        self._descripcion = descripcion

    def get_paciente(self) -> 'Paciente':
        """Retorna el paciente."""
        return self._paciente

    def get_medico(self) -> 'Medico':
        """Retorna el médico prescriptor."""
        return self._medico

    def get_fecha_inicio(self) -> Optional[date]:
        """Retorna la fecha de inicio."""
        return self._fecha_inicio

    def get_medicamentos(self) -> List['Medicamento']:
        """Retorna copia de la lista de medicamentos."""
        return self._medicamentos.copy()

    def agregar_medicamento(self, medicamento: 'Medicamento') -> None:
        """
        Agrega un medicamento al tratamiento.

        Args:
            medicamento: Medicamento a agregar
        """
        if medicamento not in self._medicamentos:
            self._medicamentos.append(medicamento)

    def remover_medicamento(self, medicamento: 'Medicamento') -> None:
        """
        Remueve un medicamento del tratamiento.

        Args:
            medicamento: Medicamento a remover
        """
        if medicamento in self._medicamentos:
            self._medicamentos.remove(medicamento)

    def get_estrategia(self) -> Optional['TratamientoStrategy']:
        """Retorna la estrategia de tratamiento."""
        return self._estrategia

    def set_estrategia(self, estrategia: 'TratamientoStrategy') -> None:
        """
        Establece la estrategia de tratamiento.

        Args:
            estrategia: Estrategia a usar
        """
        self._estrategia = estrategia

    def esta_activo(self) -> bool:
        """Retorna si el tratamiento está activo."""
        return self._activo

    def iniciar(self) -> None:
        """
        Inicia el tratamiento.

        Raises:
            ValueError: Si no hay estrategia configurada
        """
        if not self._estrategia:
            raise ValueError("No se puede iniciar tratamiento sin estrategia")

        self._fecha_inicio = date.today()
        self._activo = True

    def finalizar(self) -> None:
        """Finaliza el tratamiento."""
        self._activo = False

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Activo" if self._activo else "Inactivo"
        medicamentos_str = f"{len(self._medicamentos)} medicamento(s)"
        return (
            f"Tratamiento: {self._descripcion}\n"
            f"Paciente: {self._paciente.get_nombre()}\n"
            f"Médico: {self._medico.get_nombre()}\n"
            f"Medicamentos: {medicamentos_str}\n"
            f"Estado: {estado}"
        )


################################################################################
# DIRECTORIO: entidades/farmacia
################################################################################

# ==============================================================================
# ARCHIVO 15/100: __init__.py
# Directorio: entidades/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 16/100: administracion.py
# Directorio: entidades/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/administracion.py
# ==============================================================================

"""
Entidad Administracion - Administración/dispensación de medicamentos.

Registra la dispensación de medicamentos con receta y stock.
"""

from datetime import datetime
from typing import TYPE_CHECKING, List, Tuple

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.receta_medica import RecetaMedica
    from python_hospital.entidades.farmacia.medicamento import Medicamento
    from python_hospital.entidades.personal.medico import Medico


class Administracion:
    """Administración/dispensación de medicamentos."""

    _contador_administraciones = 0

    def __init__(
            self,
            receta: 'RecetaMedica',
            farmaceutico: str
    ):
        """
        Inicializa una administración de medicamentos.

        Args:
            receta: Receta médica a dispensar
            farmaceutico: Nombre del farmacéutico
        """
        Administracion._contador_administraciones += 1
        self._numero_administracion = f"ADM-{datetime.now().year}-{Administracion._contador_administraciones:06d}"
        self._receta = receta
        self._farmaceutico = farmaceutico
        self._fecha_hora = datetime.now()
        self._medicamentos_dispensados: List[Tuple['Medicamento', int]] = []  # (medicamento, cantidad)

    def get_numero_administracion(self) -> str:
        """Retorna el número de administración."""
        return self._numero_administracion

    def get_receta(self) -> 'RecetaMedica':
        """Retorna la receta asociada."""
        return self._receta

    def get_farmaceutico(self) -> str:
        """Retorna el nombre del farmacéutico."""
        return self._farmaceutico

    def get_fecha_hora(self) -> datetime:
        """Retorna la fecha y hora de dispensación."""
        return self._fecha_hora

    def get_medicamentos_dispensados(self) -> List[Tuple['Medicamento', int]]:
        """Retorna copia de la lista de medicamentos dispensados."""
        return self._medicamentos_dispensados.copy()

    def agregar_medicamento_dispensado(
            self,
            medicamento: 'Medicamento',
            cantidad: int
    ) -> None:
        """
        Agrega un medicamento dispensado.

        Args:
            medicamento: Medicamento dispensado
            cantidad: Cantidad dispensada

        Raises:
            ValueError: Si cantidad no es positiva
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")

        self._medicamentos_dispensados.append((medicamento, cantidad))

    def calcular_total_medicamentos(self) -> int:
        """
        Calcula el total de medicamentos dispensados.

        Returns:
            Cantidad total de unidades
        """
        return sum(cantidad for _, cantidad in self._medicamentos_dispensados)

    def imprimir_comprobante(self) -> None:
        """Imprime el comprobante de dispensación."""
        print("=" * 60)
        print(f"COMPROBANTE DE DISPENSACIÓN: {self._numero_administracion}")
        print("=" * 60)
        print(f"Fecha y hora: {self._fecha_hora.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Farmacéutico: {self._farmaceutico}")
        print()
        print(f"Receta N°: {self._receta.get_numero_receta()}")
        print(f"Paciente: {self._receta.get_paciente().get_nombre()}")
        print(f"Médico: {self._receta.get_medico().get_nombre()}")
        print()
        print("MEDICAMENTOS DISPENSADOS:")
        print("-" * 60)

        for medicamento, cantidad in self._medicamentos_dispensados:
            print(f"  {medicamento.get_nombre_generico():<40} x{cantidad:>3}")

        print("-" * 60)
        print(f"Total medicamentos: {self.calcular_total_medicamentos()}")
        print("=" * 60)

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Administración {self._numero_administracion}\n"
            f"Receta: {self._receta.get_numero_receta()}\n"
            f"Medicamentos: {len(self._medicamentos_dispensados)}\n"
            f"Fecha: {self._fecha_hora.strftime('%Y-%m-%d %H:%M')}"
        )

# ==============================================================================
# ARCHIVO 17/100: medicamento.py
# Directorio: entidades/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/medicamento.py
# ==============================================================================

"""
Entidad Medicamento - Medicamento del catálogo.

Representa un medicamento con su información farmacológica completa.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.tipo_medicamento import TipoMedicamento
    from python_hospital.entidades.farmacia.presentacion import Presentacion


class Medicamento:
    """Medicamento del catálogo hospitalario."""

    def __init__(
            self,
            codigo: str,
            nombre_generico: str,
            nombre_comercial: str,
            tipo: 'TipoMedicamento',
            presentacion: 'Presentacion',
            concentracion: str,
            requiere_receta: bool = True
    ):
        """
        Inicializa un medicamento.

        Args:
            codigo: Código único del medicamento
            nombre_generico: Nombre genérico (DCI)
            nombre_comercial: Nombre comercial
            tipo: Tipo de medicamento
            presentacion: Presentación farmacéutica
            concentracion: Concentración/dosis (ej: "400mg")
            requiere_receta: Si requiere receta médica
        """
        self._codigo = codigo
        self._nombre_generico = nombre_generico
        self._nombre_comercial = nombre_comercial
        self._tipo = tipo
        self._presentacion = presentacion
        self._concentracion = concentracion
        self._requiere_receta = requiere_receta

    def get_codigo(self) -> str:
        """Retorna el código del medicamento."""
        return self._codigo

    def get_nombre_generico(self) -> str:
        """Retorna el nombre genérico."""
        return self._nombre_generico

    def set_nombre_generico(self, nombre: str) -> None:
        """Establece el nombre genérico."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre genérico no puede estar vacío")
        self._nombre_generico = nombre

    def get_nombre_comercial(self) -> str:
        """Retorna el nombre comercial."""
        return self._nombre_comercial

    def set_nombre_comercial(self, nombre: str) -> None:
        """Establece el nombre comercial."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre comercial no puede estar vacío")
        self._nombre_comercial = nombre

    def get_tipo(self) -> 'TipoMedicamento':
        """Retorna el tipo de medicamento."""
        return self._tipo

    def set_tipo(self, tipo: 'TipoMedicamento') -> None:
        """Establece el tipo de medicamento."""
        self._tipo = tipo

    def get_presentacion(self) -> 'Presentacion':
        """Retorna la presentación."""
        return self._presentacion

    def set_presentacion(self, presentacion: 'Presentacion') -> None:
        """Establece la presentación."""
        self._presentacion = presentacion

    def get_concentracion(self) -> str:
        """Retorna la concentración."""
        return self._concentracion

    def set_concentracion(self, concentracion: str) -> None:
        """Establece la concentración."""
        if not concentracion or not concentracion.strip():
            raise ValueError("La concentración no puede estar vacía")
        self._concentracion = concentracion

    def requiere_receta(self) -> bool:
        """Retorna si requiere receta médica."""
        return self._requiere_receta

    def set_requiere_receta(self, requiere: bool) -> None:
        """Establece si requiere receta."""
        self._requiere_receta = requiere

    def __str__(self) -> str:
        """Retorna representación en string."""
        receta = " [Requiere receta]" if self._requiere_receta else ""
        return (
            f"{self._nombre_generico} ({self._nombre_comercial})\n"
            f"  Código: {self._codigo}\n"
            f"  Tipo: {self._tipo.value}\n"
            f"  Presentación: {self._presentacion.value} - {self._concentracion}{receta}"
        )

# ==============================================================================
# ARCHIVO 18/100: presentacion.py
# Directorio: entidades/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/presentacion.py
# ==============================================================================

"""
Enumeración de presentaciones de medicamentos.

Define las formas farmacéuticas disponibles.
"""

from enum import Enum


class Presentacion(Enum):
    """Presentaciones/formas farmacéuticas de medicamentos."""

    COMPRIMIDO = "Comprimido"
    CAPSULA = "Cápsula"
    TABLETA = "Tableta"
    JARABE = "Jarabe"
    SUSPENSION = "Suspensión"
    SOLUCION = "Solución"
    INYECTABLE = "Inyectable"
    AMPOLLA = "Ampolla"
    CREMA = "Crema"
    POMADA = "Pomada"
    GEL = "Gel"
    GOTAS = "Gotas"
    SPRAY = "Spray"
    INHALADOR = "Inhalador"
    SUPOSITORIO = "Supositorio"
    PARCHE = "Parche transdérmico"

    def __str__(self) -> str:
        """Retorna representación en string de la presentación."""
        return self.value

# ==============================================================================
# ARCHIVO 19/100: stock_farmacia.py
# Directorio: entidades/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/stock_farmacia.py
# ==============================================================================

"""
Entidad StockFarmacia - Control de stock de medicamentos.

Gestiona el inventario de medicamentos con alertas de nivel bajo y vencimiento.
"""

from datetime import date
from typing import TYPE_CHECKING

from constantes import STOCK_MINIMO_DEFAULT

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class StockFarmacia:
    """Control de stock de medicamentos."""

    def __init__(
            self,
            medicamento: 'Medicamento',
            cantidad_disponible: int,
            lote: str,
            fecha_vencimiento: date,
            stock_minimo: int = STOCK_MINIMO_DEFAULT,
            stock_maximo: int = 1000
    ):
        """
        Inicializa un registro de stock.

        Args:
            medicamento: Medicamento en stock
            cantidad_disponible: Cantidad disponible
            lote: Número de lote
            fecha_vencimiento: Fecha de vencimiento
            stock_minimo: Stock mínimo (alerta)
            stock_maximo: Stock máximo

        Raises:
            ValueError: Si cantidad es negativa o stock_minimo > stock_maximo
        """
        if cantidad_disponible < 0:
            raise ValueError("La cantidad no puede ser negativa")
        if stock_minimo > stock_maximo:
            raise ValueError("El stock mínimo no puede ser mayor al máximo")

        self._medicamento = medicamento
        self._cantidad_disponible = cantidad_disponible
        self._lote = lote
        self._fecha_vencimiento = fecha_vencimiento
        self._stock_minimo = stock_minimo
        self._stock_maximo = stock_maximo

    def get_medicamento(self) -> 'Medicamento':
        """Retorna el medicamento."""
        return self._medicamento

    def get_cantidad_disponible(self) -> int:
        """Retorna la cantidad disponible."""
        return self._cantidad_disponible

    def aumentar_stock(self, cantidad: int) -> None:
        """
        Aumenta el stock.

        Args:
            cantidad: Cantidad a agregar

        Raises:
            ValueError: Si cantidad no es positiva
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        self._cantidad_disponible += cantidad

    def disminuir_stock(self, cantidad: int) -> None:
        """
        Disminuye el stock.

        Args:
            cantidad: Cantidad a disminuir

        Raises:
            ValueError: Si cantidad no es positiva o excede disponible
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        if cantidad > self._cantidad_disponible:
            raise ValueError("No hay suficiente stock disponible")
        self._cantidad_disponible -= cantidad

    def get_lote(self) -> str:
        """Retorna el número de lote."""
        return self._lote

    def set_lote(self, lote: str) -> None:
        """Establece el número de lote."""
        if not lote or not lote.strip():
            raise ValueError("El lote no puede estar vacío")
        self._lote = lote

    def get_fecha_vencimiento(self) -> date:
        """Retorna la fecha de vencimiento."""
        return self._fecha_vencimiento

    def set_fecha_vencimiento(self, fecha: date) -> None:
        """Establece la fecha de vencimiento."""
        self._fecha_vencimiento = fecha

    def get_stock_minimo(self) -> int:
        """Retorna el stock mínimo."""
        return self._stock_minimo

    def set_stock_minimo(self, cantidad: int) -> None:
        """
        Establece el stock mínimo.

        Args:
            cantidad: Stock mínimo

        Raises:
            ValueError: Si es negativo o mayor al máximo
        """
        if cantidad < 0:
            raise ValueError("El stock mínimo no puede ser negativo")
        if cantidad > self._stock_maximo:
            raise ValueError("El stock mínimo no puede ser mayor al máximo")
        self._stock_minimo = cantidad

    def get_stock_maximo(self) -> int:
        """Retorna el stock máximo."""
        return self._stock_maximo

    def set_stock_maximo(self, cantidad: int) -> None:
        """
        Establece el stock máximo.

        Args:
            cantidad: Stock máximo

        Raises:
            ValueError: Si es menor al mínimo
        """
        if cantidad < self._stock_minimo:
            raise ValueError("El stock máximo no puede ser menor al mínimo")
        self._stock_maximo = cantidad

    def esta_bajo_minimo(self) -> bool:
        """Verifica si el stock está bajo el mínimo."""
        return self._cantidad_disponible < self._stock_minimo

    def esta_vencido(self) -> bool:
        """Verifica si el medicamento está vencido."""
        return date.today() > self._fecha_vencimiento

    def dias_para_vencimiento(self) -> int:
        """
        Calcula días para el vencimiento.

        Returns:
            Días para vencimiento (negativo si ya venció)
        """
        return (self._fecha_vencimiento - date.today()).days

    def __str__(self) -> str:
        """Retorna representación en string."""
        alerta_stock = " [STOCK BAJO]" if self.esta_bajo_minimo() else ""
        alerta_vencido = " [VENCIDO]" if self.esta_vencido() else ""

        return (
            f"Stock: {self._medicamento.get_nombre_generico()}{alerta_stock}{alerta_vencido}\n"
            f"  Cantidad: {self._cantidad_disponible} unidades\n"
            f"  Lote: {self._lote}\n"
            f"  Vencimiento: {self._fecha_vencimiento}\n"
            f"  Stock mínimo/máximo: {self._stock_minimo}/{self._stock_maximo}"
        )

# ==============================================================================
# ARCHIVO 20/100: tipo_medicamento.py
# Directorio: entidades/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/tipo_medicamento.py
# ==============================================================================

"""
Enumeración de tipos de medicamentos.

Define las categorías farmacológicas de medicamentos.
"""

from enum import Enum


class TipoMedicamento(Enum):
    """Tipos/categorías de medicamentos."""

    ANALGESICO = "Analgésico"
    ANTIBIOTICO = "Antibiótico"
    ANTIHIPERTENSIVO = "Antihipertensivo"
    ANTIINFLAMATORIO = "Antiinflamatorio"
    ANTIPIRETICO = "Antipirético"
    ANTIHISTAMINICO = "Antihistamínico"
    ANTIACIDO = "Antiácido"
    DIURETICO = "Diurético"
    BRONCODILATADOR = "Broncodilatador"
    ANTICOAGULANTE = "Anticoagulante"
    INSULINA = "Insulina"
    CORTICOIDE = "Corticoide"
    SEDANTE = "Sedante"
    ANTICONVULSIVANTE = "Anticonvulsivante"
    OTRO = "Otro"

    def __str__(self) -> str:
        """Retorna representación en string del tipo."""
        return self.value


################################################################################
# DIRECTORIO: entidades/infraestructura
################################################################################

# ==============================================================================
# ARCHIVO 21/100: __init__.py
# Directorio: entidades/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 22/100: cama.py
# Directorio: entidades/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/cama.py
# ==============================================================================

"""
Entidad Cama - Cama hospitalaria.

Representa una cama con estados de disponibilidad y paciente asignado.
"""

from enum import Enum
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado
    from python_hospital.entidades.infraestructura.sala import Sala


class EstadoCama(Enum):
    """Estados posibles de una cama."""

    DISPONIBLE = "Disponible"
    OCUPADA = "Ocupada"
    MANTENIMIENTO = "Mantenimiento"
    LIMPIEZA = "Limpieza"

    def __str__(self) -> str:
        """Retorna representación en string del estado."""
        return self.value


class Cama:
    """Cama hospitalaria."""

    def __init__(
            self,
            numero: str,
            sala: 'Sala'
    ):
        """
        Inicializa una cama.

        Args:
            numero: Número único de cama
            sala: Sala donde está ubicada
        """
        self._numero = numero
        self._sala = sala
        self._estado = EstadoCama.DISPONIBLE
        self._paciente_actual: Optional['PacienteInternado'] = None

    def get_numero(self) -> str:
        """Retorna el número de cama."""
        return self._numero

    def get_sala(self) -> 'Sala':
        """Retorna la sala donde está la cama."""
        return self._sala

    def get_estado(self) -> EstadoCama:
        """Retorna el estado de la cama."""
        return self._estado

    def get_paciente_actual(self) -> Optional['PacienteInternado']:
        """Retorna el paciente actual."""
        return self._paciente_actual

    def esta_disponible(self) -> bool:
        """Verifica si la cama está disponible."""
        return self._estado == EstadoCama.DISPONIBLE

    def esta_ocupada(self) -> bool:
        """Verifica si la cama está ocupada."""
        return self._estado == EstadoCama.OCUPADA

    def asignar_paciente(self, paciente: 'PacienteInternado') -> None:
        """
        Asigna un paciente a la cama.

        Args:
            paciente: Paciente a asignar

        Raises:
            ValueError: Si la cama no está disponible
        """
        if not self.esta_disponible():
            raise ValueError(f"La cama no está disponible. Estado actual: {self._estado.value}")

        self._paciente_actual = paciente
        self._estado = EstadoCama.OCUPADA

    def liberar(self) -> None:
        """
        Libera la cama.

        Raises:
            ValueError: Si la cama no está ocupada
        """
        if not self.esta_ocupada():
            raise ValueError("La cama no está ocupada")

        self._paciente_actual = None
        self._estado = EstadoCama.LIMPIEZA

    def marcar_como_disponible(self) -> None:
        """Marca la cama como disponible después de limpieza."""
        if self._estado == EstadoCama.LIMPIEZA:
            self._estado = EstadoCama.DISPONIBLE
        else:
            raise ValueError("Solo se puede marcar como disponible después de limpieza")

    def poner_en_mantenimiento(self) -> None:
        """
        Pone la cama en mantenimiento.

        Raises:
            ValueError: Si la cama está ocupada
        """
        if self.esta_ocupada():
            raise ValueError("No se puede poner en mantenimiento una cama ocupada")

        self._estado = EstadoCama.MANTENIMIENTO

    def finalizar_mantenimiento(self) -> None:
        """Finaliza el mantenimiento de la cama."""
        if self._estado == EstadoCama.MANTENIMIENTO:
            self._estado = EstadoCama.DISPONIBLE
        else:
            raise ValueError("La cama no está en mantenimiento")

    def __str__(self) -> str:
        """Retorna representación en string."""
        paciente_str = f" - {self._paciente_actual.get_nombre()}" if self._paciente_actual else ""
        return (
            f"Cama {self._numero} ({self._sala.get_numero()})\n"
            f"  Estado: {self._estado.value}{paciente_str}"
        )

# ==============================================================================
# ARCHIVO 23/100: equipamiento_medico.py
# Directorio: entidades/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/equipamiento_medico.py
# ==============================================================================

"""
Entidad EquipamientoMedico - Equipamiento médico del hospital.

Representa equipamiento médico con mantenimiento programado y calibración.
"""

from datetime import date
from enum import Enum
from typing import Optional


class EstadoEquipamiento(Enum):
    """Estados posibles del equipamiento."""

    OPERATIVO = "Operativo"
    MANTENIMIENTO = "Mantenimiento"
    FUERA_DE_SERVICIO = "Fuera de servicio"
    CALIBRACION = "Calibración"

    def __str__(self) -> str:
        """Retorna representación en string del estado."""
        return self.value


class EquipamientoMedico:
    """Equipamiento médico del hospital."""

    def __init__(
            self,
            codigo: str,
            nombre: str,
            tipo: str,
            marca: str,
            modelo: str,
            numero_serie: str
    ):
        """
        Inicializa equipamiento médico.

        Args:
            codigo: Código de inventario único
            nombre: Nombre del equipo
            tipo: Tipo de equipamiento (ej: "Ventilador", "Monitor")
            marca: Marca del fabricante
            modelo: Modelo del equipo
            numero_serie: Número de serie
        """
        self._codigo = codigo
        self._nombre = nombre
        self._tipo = tipo
        self._marca = marca
        self._modelo = modelo
        self._numero_serie = numero_serie
        self._estado = EstadoEquipamiento.OPERATIVO
        self._ubicacion: Optional[str] = None
        self._fecha_ultima_calibracion: Optional[date] = None
        self._fecha_proximo_mantenimiento: Optional[date] = None

    def get_codigo(self) -> str:
        """Retorna el código de inventario."""
        return self._codigo

    def get_nombre(self) -> str:
        """Retorna el nombre del equipo."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre del equipo."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_tipo(self) -> str:
        """Retorna el tipo de equipamiento."""
        return self._tipo

    def set_tipo(self, tipo: str) -> None:
        """Establece el tipo de equipamiento."""
        if not tipo or not tipo.strip():
            raise ValueError("El tipo no puede estar vacío")
        self._tipo = tipo

    def get_marca(self) -> str:
        """Retorna la marca."""
        return self._marca

    def get_modelo(self) -> str:
        """Retorna el modelo."""
        return self._modelo

    def get_numero_serie(self) -> str:
        """Retorna el número de serie."""
        return self._numero_serie

    def get_estado(self) -> EstadoEquipamiento:
        """Retorna el estado del equipamiento."""
        return self._estado

    def get_ubicacion(self) -> Optional[str]:
        """Retorna la ubicación actual."""
        return self._ubicacion

    def set_ubicacion(self, ubicacion: str) -> None:
        """Establece la ubicación actual."""
        self._ubicacion = ubicacion

    def get_fecha_ultima_calibracion(self) -> Optional[date]:
        """Retorna la fecha de última calibración."""
        return self._fecha_ultima_calibracion

    def registrar_calibracion(self, fecha: date) -> None:
        """
        Registra una calibración.

        Args:
            fecha: Fecha de calibración
        """
        self._fecha_ultima_calibracion = fecha
        if self._estado == EstadoEquipamiento.CALIBRACION:
            self._estado = EstadoEquipamiento.OPERATIVO

    def get_fecha_proximo_mantenimiento(self) -> Optional[date]:
        """Retorna la fecha del próximo mantenimiento."""
        return self._fecha_proximo_mantenimiento

    def programar_mantenimiento(self, fecha: date) -> None:
        """
        Programa el próximo mantenimiento.

        Args:
            fecha: Fecha del próximo mantenimiento

        Raises:
            ValueError: Si la fecha es pasada
        """
        if fecha < date.today():
            raise ValueError("La fecha de mantenimiento no puede ser pasada")
        self._fecha_proximo_mantenimiento = fecha

    def requiere_mantenimiento(self) -> bool:
        """
        Verifica si requiere mantenimiento próximamente.

        Returns:
            True si el mantenimiento es en menos de 7 días
        """
        if not self._fecha_proximo_mantenimiento:
            return False

        dias = (self._fecha_proximo_mantenimiento - date.today()).days
        return 0 <= dias <= 7

    def poner_en_mantenimiento(self) -> None:
        """Pone el equipo en mantenimiento."""
        self._estado = EstadoEquipamiento.MANTENIMIENTO

    def finalizar_mantenimiento(self, proxima_fecha: date) -> None:
        """
        Finaliza el mantenimiento y programa el próximo.

        Args:
            proxima_fecha: Fecha del próximo mantenimiento
        """
        self._estado = EstadoEquipamiento.OPERATIVO
        self.programar_mantenimiento(proxima_fecha)

    def marcar_fuera_de_servicio(self) -> None:
        """Marca el equipo como fuera de servicio."""
        self._estado = EstadoEquipamiento.FUERA_DE_SERVICIO

    def reactivar(self) -> None:
        """Reactiva el equipo."""
        if self._estado == EstadoEquipamiento.FUERA_DE_SERVICIO:
            self._estado = EstadoEquipamiento.OPERATIVO
        else:
            raise ValueError("Solo se puede reactivar equipamiento fuera de servicio")

    def esta_operativo(self) -> bool:
        """Verifica si el equipo está operativo."""
        return self._estado == EstadoEquipamiento.OPERATIVO

    def __str__(self) -> str:
        """Retorna representación en string."""
        ubicacion_str = f" - {self._ubicacion}" if self._ubicacion else ""
        alerta = ""

        if self.requiere_mantenimiento():
            alerta = " [MANTENIMIENTO PRÓXIMO]"

        return (
            f"Equipo {self._codigo}: {self._nombre}{alerta}\n"
            f"  Tipo: {self._tipo}\n"
            f"  Marca/Modelo: {self._marca} {self._modelo}\n"
            f"  Serie: {self._numero_serie}\n"
            f"  Estado: {self._estado.value}{ubicacion_str}"
        )

# ==============================================================================
# ARCHIVO 24/100: quirofano.py
# Directorio: entidades/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/quirofano.py
# ==============================================================================

"""
Entidad Quirofano - Quirófano/sala de cirugía.

Representa un quirófano con equipamiento y agenda de cirugías.
"""

from datetime import date, time
from typing import TYPE_CHECKING, List, Tuple, Optional

from python_hospital.entidades.infraestructura.sala import Sala
from python_hospital.entidades.infraestructura.tipo_sala import TipoSala

if TYPE_CHECKING:
    from python_hospital.entidades.infraestructura.equipamiento_medico import EquipamientoMedico


class Quirofano(Sala):
    """Quirófano/sala de cirugía."""

    def __init__(
            self,
            numero: str,
            nombre: str,
            piso: int = 2,
            tipo_cirugia: str = "Cirugía General"
    ):
        """
        Inicializa un quirófano.

        Args:
            numero: Número único de quirófano
            nombre: Nombre del quirófano
            piso: Piso donde está ubicado (default 2)
            tipo_cirugia: Tipo de cirugía que se realiza
        """
        super().__init__(numero, nombre, TipoSala.QUIROFANO, piso, 1)  # Capacidad 1
        self._tipo_cirugia = tipo_cirugia
        self._equipamiento_quirurgico: List['EquipamientoMedico'] = []
        self._cirugias_programadas: List[Tuple[date, time, time, str]] = []  # (fecha, hora_inicio, hora_fin, descripcion)

    def get_tipo_cirugia(self) -> str:
        """Retorna el tipo de cirugía."""
        return self._tipo_cirugia

    def set_tipo_cirugia(self, tipo: str) -> None:
        """Establece el tipo de cirugía."""
        if not tipo or not tipo.strip():
            raise ValueError("El tipo de cirugía no puede estar vacío")
        self._tipo_cirugia = tipo

    def get_equipamiento_quirurgico(self) -> List['EquipamientoMedico']:
        """Retorna copia de la lista de equipamiento quirúrgico."""
        return self._equipamiento_quirurgico.copy()

    def agregar_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Agrega equipamiento quirúrgico.

        Args:
            equipo: Equipamiento a agregar
        """
        if equipo not in self._equipamiento_quirurgico:
            self._equipamiento_quirurgico.append(equipo)

    def remover_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Remueve equipamiento quirúrgico.

        Args:
            equipo: Equipamiento a remover
        """
        if equipo in self._equipamiento_quirurgico:
            self._equipamiento_quirurgico.remove(equipo)

    def get_cirugias_programadas(self) -> List[Tuple[date, time, time, str]]:
        """Retorna copia de la lista de cirugías programadas."""
        return self._cirugias_programadas.copy()

    def reservar(
            self,
            fecha: date,
            hora_inicio: time,
            hora_fin: time,
            descripcion: str
    ) -> None:
        """
        Reserva el quirófano para una cirugía.

        Args:
            fecha: Fecha de la cirugía
            hora_inicio: Hora de inicio
            hora_fin: Hora de fin
            descripcion: Descripción de la cirugía

        Raises:
            ValueError: Si hay conflicto de horarios
        """
        if fecha < date.today():
            raise ValueError("No se puede reservar en una fecha pasada")

        if hora_fin <= hora_inicio:
            raise ValueError("La hora de fin debe ser posterior a la de inicio")

        # Verificar conflictos
        if self._tiene_conflicto(fecha, hora_inicio, hora_fin):
            raise ValueError("Ya existe una reserva en ese horario")

        self._cirugias_programadas.append((fecha, hora_inicio, hora_fin, descripcion))

    def _tiene_conflicto(self, fecha: date, hora_inicio: time, hora_fin: time) -> bool:
        """
        Verifica si hay conflicto de horarios.

        Args:
            fecha: Fecha a verificar
            hora_inicio: Hora de inicio
            hora_fin: Hora de fin

        Returns:
            True si hay conflicto, False si no
        """
        for fecha_prog, inicio_prog, fin_prog, _ in self._cirugias_programadas:
            if fecha_prog == fecha:
                # Hay conflicto si se superponen los horarios
                if not (hora_fin <= inicio_prog or hora_inicio >= fin_prog):
                    return True
        return False

    def cancelar_reserva(
            self,
            fecha: date,
            hora_inicio: time
    ) -> None:
        """
        Cancela una reserva.

        Args:
            fecha: Fecha de la cirugía
            hora_inicio: Hora de inicio

        Raises:
            ValueError: Si no existe la reserva
        """
        for i, (fecha_prog, inicio_prog, _, _) in enumerate(self._cirugias_programadas):
            if fecha_prog == fecha and inicio_prog == hora_inicio:
                self._cirugias_programadas.pop(i)
                return

        raise ValueError("No existe una reserva con esos datos")

    def obtener_proxima_cirugia(self) -> Optional[Tuple[date, time, time, str]]:
        """
        Obtiene la próxima cirugía programada.

        Returns:
            Tupla con datos de la próxima cirugía o None
        """
        hoy = date.today()
        futuras = [c for c in self._cirugias_programadas if c[0] >= hoy]

        if futuras:
            return min(futuras, key=lambda x: (x[0], x[1]))

        return None

    def __str__(self) -> str:
        """Retorna representación en string."""
        base_str = f"Quirófano {self.get_numero()} - {self.get_nombre()}\n"
        base_str += f"  Tipo: {self._tipo_cirugia}\n"
        base_str += f"  Equipamiento: {len(self._equipamiento_quirurgico)} unidades\n"
        base_str += f"  Cirugías programadas: {len(self._cirugias_programadas)}"

        proxima = self.obtener_proxima_cirugia()
        if proxima:
            fecha, hora_inicio, hora_fin, descripcion = proxima
            base_str += f"\n  Próxima: {fecha} {hora_inicio}-{hora_fin} - {descripcion}"

        return base_str

# ==============================================================================
# ARCHIVO 25/100: sala.py
# Directorio: entidades/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/sala.py
# ==============================================================================

"""
Entidad Sala - Sala hospitalaria.

Representa una sala del hospital con tipo, capacidad y camas.
"""

from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from python_hospital.entidades.infraestructura.tipo_sala import TipoSala
    from python_hospital.entidades.infraestructura.cama import Cama


class Sala:
    """Sala hospitalaria."""

    def __init__(
            self,
            numero: str,
            nombre: str,
            tipo: 'TipoSala',
            piso: int,
            capacidad: int
    ):
        """
        Inicializa una sala.

        Args:
            numero: Número único de sala
            nombre: Nombre/descripción de la sala
            tipo: Tipo de sala
            piso: Piso donde está ubicada
            capacidad: Capacidad de camas

        Raises:
            ValueError: Si capacidad no es positiva
        """
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")

        self._numero = numero
        self._nombre = nombre
        self._tipo = tipo
        self._piso = piso
        self._capacidad = capacidad
        self._camas: List['Cama'] = []
        self._operativa = True

    def get_numero(self) -> str:
        """Retorna el número de sala."""
        return self._numero

    def get_nombre(self) -> str:
        """Retorna el nombre de la sala."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre de la sala."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_tipo(self) -> 'TipoSala':
        """Retorna el tipo de sala."""
        return self._tipo

    def get_piso(self) -> int:
        """Retorna el piso."""
        return self._piso

    def set_piso(self, piso: int) -> None:
        """Establece el piso."""
        self._piso = piso

    def get_capacidad(self) -> int:
        """Retorna la capacidad de camas."""
        return self._capacidad

    def set_capacidad(self, capacidad: int) -> None:
        """
        Establece la capacidad de camas.

        Args:
            capacidad: Nueva capacidad

        Raises:
            ValueError: Si capacidad no es positiva o menor a camas actuales
        """
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")
        if capacidad < len(self._camas):
            raise ValueError("La capacidad no puede ser menor a las camas existentes")
        self._capacidad = capacidad

    def get_camas(self) -> List['Cama']:
        """Retorna copia de la lista de camas."""
        return self._camas.copy()

    def agregar_cama(self, cama: 'Cama') -> None:
        """
        Agrega una cama a la sala.

        Args:
            cama: Cama a agregar

        Raises:
            ValueError: Si se excede la capacidad
        """
        if len(self._camas) >= self._capacidad:
            raise ValueError("Se ha alcanzado la capacidad máxima de la sala")

        if cama not in self._camas:
            self._camas.append(cama)

    def remover_cama(self, cama: 'Cama') -> None:
        """
        Remueve una cama de la sala.

        Args:
            cama: Cama a remover
        """
        if cama in self._camas:
            self._camas.remove(cama)

    def contar_camas_disponibles(self) -> int:
        """
        Cuenta las camas disponibles en la sala.

        Returns:
            Cantidad de camas disponibles
        """
        return sum(1 for cama in self._camas if cama.esta_disponible())

    def contar_camas_ocupadas(self) -> int:
        """
        Cuenta las camas ocupadas en la sala.

        Returns:
            Cantidad de camas ocupadas
        """
        return sum(1 for cama in self._camas if cama.esta_ocupada())

    def esta_operativa(self) -> bool:
        """Retorna si la sala está operativa."""
        return self._operativa

    def poner_en_mantenimiento(self) -> None:
        """Pone la sala en mantenimiento."""
        self._operativa = False

    def reactivar(self) -> None:
        """Reactiva la sala."""
        self._operativa = True

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Operativa" if self._operativa else "En mantenimiento"
        disponibles = self.contar_camas_disponibles()
        ocupadas = self.contar_camas_ocupadas()

        return (
            f"Sala {self._numero} - {self._nombre}\n"
            f"  Tipo: {self._tipo.value}\n"
            f"  Piso: {self._piso}\n"
            f"  Capacidad: {self._capacidad} camas\n"
            f"  Disponibles: {disponibles} | Ocupadas: {ocupadas}\n"
            f"  Estado: {estado}"
        )

# ==============================================================================
# ARCHIVO 26/100: tipo_sala.py
# Directorio: entidades/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/tipo_sala.py
# ==============================================================================

"""
Enumeración de tipos de salas hospitalarias.

Define los tipos de salas disponibles en el hospital.
"""

from enum import Enum


class TipoSala(Enum):
    """Tipos de salas hospitalarias."""

    INTERNACION_GENERAL = "Internación General"
    UCI = "Unidad de Cuidados Intensivos"
    QUIROFANO = "Quirófano"
    EMERGENCIAS = "Emergencias"
    MATERNIDAD = "Maternidad"
    PEDIATRIA = "Pediatría"
    CONSULTORIOS_EXTERNOS = "Consultorios Externos"

    def __str__(self) -> str:
        """Retorna representación en string del tipo de sala."""
        return self.value

# ==============================================================================
# ARCHIVO 27/100: uci.py
# Directorio: entidades/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/uci.py
# ==============================================================================

"""
Entidad UCI - Unidad de Cuidados Intensivos.

Representa una UCI especializada con equipamiento crítico y ratios de personal.
"""

from typing import TYPE_CHECKING, List

from python_hospital.entidades.infraestructura.sala import Sala
from python_hospital.entidades.infraestructura.tipo_sala import TipoSala
from constantes import CAMAS_POR_UCI, RATIO_ENFERMERO_PACIENTE_UCI

if TYPE_CHECKING:
    from python_hospital.entidades.infraestructura.cama import Cama
    from python_hospital.entidades.infraestructura.equipamiento_medico import EquipamientoMedico
    from python_hospital.entidades.personal.enfermero import Enfermero


class UCI(Sala):
    """Unidad de Cuidados Intensivos."""

    def __init__(
            self,
            numero: str,
            nombre: str,
            piso: int,
            capacidad: int = CAMAS_POR_UCI,
            nivel_complejidad: str = "III"
    ):
        """
        Inicializa una UCI.

        Args:
            numero: Número único de UCI
            nombre: Nombre de la UCI
            piso: Piso donde está ubicada
            capacidad: Capacidad de camas (default 8)
            nivel_complejidad: Nivel de complejidad (I, II, III)

        Raises:
            ValueError: Si nivel de complejidad no es válido
        """
        niveles_validos = ["I", "II", "III"]
        if nivel_complejidad not in niveles_validos:
            raise ValueError(f"Nivel de complejidad debe ser uno de: {niveles_validos}")

        super().__init__(numero, nombre, TipoSala.UCI, piso, capacidad)
        self._nivel_complejidad = nivel_complejidad
        self._equipamiento_critico: List['EquipamientoMedico'] = []
        self._enfermeros_asignados: List['Enfermero'] = []

    def get_nivel_complejidad(self) -> str:
        """Retorna el nivel de complejidad."""
        return self._nivel_complejidad

    def get_equipamiento_critico(self) -> List['EquipamientoMedico']:
        """Retorna copia de la lista de equipamiento crítico."""
        return self._equipamiento_critico.copy()

    def agregar_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Agrega equipamiento crítico a la UCI.

        Args:
            equipo: Equipamiento a agregar
        """
        if equipo not in self._equipamiento_critico:
            self._equipamiento_critico.append(equipo)

    def remover_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Remueve equipamiento de la UCI.

        Args:
            equipo: Equipamiento a remover
        """
        if equipo in self._equipamiento_critico:
            self._equipamiento_critico.remove(equipo)

    def get_enfermeros_asignados(self) -> List['Enfermero']:
        """Retorna copia de la lista de enfermeros asignados."""
        return self._enfermeros_asignados.copy()

    def asignar_enfermero(self, enfermero: 'Enfermero') -> None:
        """
        Asigna un enfermero a la UCI.

        Args:
            enfermero: Enfermero a asignar
        """
        if enfermero not in self._enfermeros_asignados:
            self._enfermeros_asignados.append(enfermero)

    def remover_enfermero(self, enfermero: 'Enfermero') -> None:
        """
        Remueve un enfermero de la UCI.

        Args:
            enfermero: Enfermero a remover
        """
        if enfermero in self._enfermeros_asignados:
            self._enfermeros_asignados.remove(enfermero)

    def validar_ratio_enfermeros(self) -> bool:
        """
        Valida que el ratio enfermero/paciente sea adecuado.

        Returns:
            True si el ratio es correcto, False si no
        """
        pacientes_ocupados = self.contar_camas_ocupadas()
        if pacientes_ocupados == 0:
            return True

        enfermeros_necesarios = (pacientes_ocupados + RATIO_ENFERMERO_PACIENTE_UCI - 1) // RATIO_ENFERMERO_PACIENTE_UCI
        return len(self._enfermeros_asignados) >= enfermeros_necesarios

    def __str__(self) -> str:
        """Retorna representación en string."""
        base = super().__str__()
        ratio_ok = "OK" if self.validar_ratio_enfermeros() else "INSUFICIENTE"

        return (
            f"{base}\n"
            f"  Nivel complejidad: {self._nivel_complejidad}\n"
            f"  Equipamiento: {len(self._equipamiento_critico)} unidades\n"
            f"  Enfermeros: {len(self._enfermeros_asignados)} ({ratio_ok})"
        )


################################################################################
# DIRECTORIO: entidades/pacientes
################################################################################

# ==============================================================================
# ARCHIVO 28/100: __init__.py
# Directorio: entidades/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 29/100: obra_social.py
# Directorio: entidades/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/obra_social.py
# ==============================================================================

"""
Entidad ObraSocial - Obra social del paciente.

Representa la cobertura médica del paciente con información
de la obra social y porcentaje de cobertura.
"""


class ObraSocial:
    """Obra social del paciente."""

    def __init__(
            self,
            nombre: str,
            numero_afiliado: str,
            porcentaje_cobertura: float
    ):
        """
        Inicializa una obra social.

        Args:
            nombre: Nombre de la obra social
            numero_afiliado: Número de afiliado del paciente
            porcentaje_cobertura: Porcentaje de cobertura (0-100)

        Raises:
            ValueError: Si porcentaje no está entre 0 y 100
        """
        if not 0 <= porcentaje_cobertura <= 100:
            raise ValueError("Porcentaje de cobertura debe estar entre 0 y 100")

        self._nombre = nombre
        self._numero_afiliado = numero_afiliado
        self._porcentaje_cobertura = porcentaje_cobertura

    def get_nombre(self) -> str:
        """Retorna el nombre de la obra social."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre de la obra social."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_numero_afiliado(self) -> str:
        """Retorna el número de afiliado."""
        return self._numero_afiliado

    def set_numero_afiliado(self, numero: str) -> None:
        """Establece el número de afiliado."""
        if not numero or not numero.strip():
            raise ValueError("El número de afiliado no puede estar vacío")
        self._numero_afiliado = numero

    def get_porcentaje_cobertura(self) -> float:
        """Retorna el porcentaje de cobertura."""
        return self._porcentaje_cobertura

    def set_porcentaje_cobertura(self, porcentaje: float) -> None:
        """Establece el porcentaje de cobertura."""
        if not 0 <= porcentaje <= 100:
            raise ValueError("Porcentaje de cobertura debe estar entre 0 y 100")
        self._porcentaje_cobertura = porcentaje

    def __str__(self) -> str:
        """Retorna representación en string."""
        return f"{self._nombre} - {self._numero_afiliado} ({self._porcentaje_cobertura}%)"

# ==============================================================================
# ARCHIVO 30/100: paciente.py
# Directorio: entidades/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/paciente.py
# ==============================================================================

"""
Entidad Paciente - Clase base abstracta para todos los pacientes.

Define la interfaz común para todos los tipos de pacientes del sistema.
"""

from abc import ABC
from datetime import date
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.pacientes.obra_social import ObraSocial
    from python_hospital.entidades.administracion.historia_clinica import HistoriaClinica


class Paciente(ABC):
    """Clase base abstracta para todos los pacientes."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            fecha_nacimiento: date,
            tipo_sangre: 'TipoSangre',
            obra_social: Optional['ObraSocial'] = None
    ):
        """
        Inicializa un paciente.

        Args:
            dni: DNI único del paciente
            nombre: Nombre completo
            fecha_nacimiento: Fecha de nacimiento
            tipo_sangre: Tipo sanguíneo
            obra_social: Obra social (opcional)

        Raises:
            ValueError: Si DNI no es positivo o fecha de nacimiento inválida
        """
        if dni <= 0:
            raise ValueError("El DNI debe ser un número positivo")
        if fecha_nacimiento > date.today():
            raise ValueError("La fecha de nacimiento no puede ser futura")

        self._dni = dni
        self._nombre = nombre
        self._fecha_nacimiento = fecha_nacimiento
        self._tipo_sangre = tipo_sangre
        self._obra_social = obra_social
        self._historia_clinica: Optional['HistoriaClinica'] = None

    def get_dni(self) -> int:
        """Retorna el DNI del paciente."""
        return self._dni

    def get_nombre(self) -> str:
        """Retorna el nombre del paciente."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre del paciente."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_fecha_nacimiento(self) -> date:
        """Retorna la fecha de nacimiento."""
        return self._fecha_nacimiento

    def get_tipo_sangre(self) -> 'TipoSangre':
        """Retorna el tipo de sangre."""
        return self._tipo_sangre

    def set_tipo_sangre(self, tipo_sangre: 'TipoSangre') -> None:
        """Establece el tipo de sangre."""
        self._tipo_sangre = tipo_sangre

    def get_obra_social(self) -> Optional['ObraSocial']:
        """Retorna la obra social."""
        return self._obra_social

    def set_obra_social(self, obra_social: Optional['ObraSocial']) -> None:
        """Establece la obra social."""
        self._obra_social = obra_social

    def tiene_obra_social(self) -> bool:
        """Verifica si el paciente tiene obra social."""
        return self._obra_social is not None

    def get_historia_clinica(self) -> Optional['HistoriaClinica']:
        """Retorna la historia clínica."""
        return self._historia_clinica

    def set_historia_clinica(self, historia: 'HistoriaClinica') -> None:
        """Establece la historia clínica."""
        self._historia_clinica = historia

    def calcular_edad(self) -> int:
        """Calcula la edad actual del paciente en años."""
        hoy = date.today()
        edad = hoy.year - self._fecha_nacimiento.year
        if (hoy.month, hoy.day) < (self._fecha_nacimiento.month, self._fecha_nacimiento.day):
            edad -= 1
        return edad

    def __str__(self) -> str:
        """Retorna representación en string."""
        obra = f" - {self._obra_social.get_nombre()}" if self._obra_social else ""
        return f"{self._nombre} (DNI: {self._dni}){obra}"

# ==============================================================================
# ARCHIVO 31/100: paciente_ambulatorio.py
# Directorio: entidades/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/paciente_ambulatorio.py
# ==============================================================================

"""
Entidad PacienteAmbulatorio - Paciente de consulta externa.

Representa pacientes que reciben atención sin necesidad de internación.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional, List

from python_hospital.entidades.pacientes.paciente import Paciente

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.pacientes.obra_social import ObraSocial
    from python_hospital.entidades.atencion.consulta import Consulta


class PacienteAmbulatorio(Paciente):
    """Paciente de consulta externa."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            fecha_nacimiento: date,
            tipo_sangre: 'TipoSangre',
            obra_social: Optional['ObraSocial'] = None
    ):
        """
        Inicializa un paciente ambulatorio.

        Args:
            dni: DNI único del paciente
            nombre: Nombre completo
            fecha_nacimiento: Fecha de nacimiento
            tipo_sangre: Tipo sanguíneo
            obra_social: Obra social (opcional)
        """
        super().__init__(dni, nombre, fecha_nacimiento, tipo_sangre, obra_social)
        self._consultas: List['Consulta'] = []
        self._fecha_ultima_consulta: Optional[date] = None
        self._proxima_cita: Optional[date] = None

    def get_consultas(self) -> List['Consulta']:
        """Retorna copia de la lista de consultas."""
        return self._consultas.copy()

    def agregar_consulta(self, consulta: 'Consulta') -> None:
        """
        Agrega una consulta al historial.

        Args:
            consulta: Consulta a agregar
        """
        self._consultas.append(consulta)
        self._fecha_ultima_consulta = consulta.get_fecha()

    def get_fecha_ultima_consulta(self) -> Optional[date]:
        """Retorna la fecha de la última consulta."""
        return self._fecha_ultima_consulta

    def get_proxima_cita(self) -> Optional[date]:
        """Retorna la fecha de la próxima cita programada."""
        return self._proxima_cita

    def programar_proxima_cita(self, fecha: date) -> None:
        """
        Programa la próxima cita.

        Args:
            fecha: Fecha de la próxima cita

        Raises:
            ValueError: Si la fecha es pasada
        """
        if fecha < date.today():
            raise ValueError("La fecha de la cita no puede ser pasada")
        self._proxima_cita = fecha

    def cancelar_proxima_cita(self) -> None:
        """Cancela la próxima cita programada."""
        self._proxima_cita = None

    def __str__(self) -> str:
        """Retorna representación en string."""
        base = super().__str__()
        return f"{base} [Ambulatorio]"

# ==============================================================================
# ARCHIVO 32/100: paciente_internado.py
# Directorio: entidades/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/paciente_internado.py
# ==============================================================================

"""
Entidad PacienteInternado - Paciente con internación hospitalaria.

Representa pacientes que requieren internación con cama asignada.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional, List

from python_hospital.entidades.pacientes.paciente import Paciente

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.pacientes.obra_social import ObraSocial
    from python_hospital.entidades.infraestructura.cama import Cama
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class PacienteInternado(Paciente):
    """Paciente con internación hospitalaria."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            fecha_nacimiento: date,
            tipo_sangre: 'TipoSangre',
            obra_social: Optional['ObraSocial'],
            fecha_ingreso: date,
            diagnostico_ingreso: str
    ):
        """
        Inicializa un paciente internado.

        Args:
            dni: DNI único del paciente
            nombre: Nombre completo
            fecha_nacimiento: Fecha de nacimiento
            tipo_sangre: Tipo sanguíneo
            obra_social: Obra social (opcional)
            fecha_ingreso: Fecha de ingreso a internación
            diagnostico_ingreso: Diagnóstico de ingreso

        Raises:
            ValueError: Si fecha de ingreso es futura
        """
        super().__init__(dni, nombre, fecha_nacimiento, tipo_sangre, obra_social)

        if fecha_ingreso > date.today():
            raise ValueError("La fecha de ingreso no puede ser futura")

        self._fecha_ingreso = fecha_ingreso
        self._diagnostico_ingreso = diagnostico_ingreso
        self._cama_asignada: Optional['Cama'] = None
        self._sala_asignada: Optional['Sala'] = None
        self._tratamientos_activos: List['Tratamiento'] = []
        self._fecha_egreso: Optional[date] = None

    def get_fecha_ingreso(self) -> date:
        """Retorna la fecha de ingreso."""
        return self._fecha_ingreso

    def get_diagnostico_ingreso(self) -> str:
        """Retorna el diagnóstico de ingreso."""
        return self._diagnostico_ingreso

    def set_diagnostico_ingreso(self, diagnostico: str) -> None:
        """Establece el diagnóstico de ingreso."""
        if not diagnostico or not diagnostico.strip():
            raise ValueError("El diagnóstico no puede estar vacío")
        self._diagnostico_ingreso = diagnostico

    def get_cama_asignada(self) -> Optional['Cama']:
        """Retorna la cama asignada."""
        return self._cama_asignada

    def asignar_cama(self, cama: 'Cama') -> None:
        """
        Asigna una cama al paciente.

        Args:
            cama: Cama a asignar
        """
        self._cama_asignada = cama

    def liberar_cama(self) -> None:
        """Libera la cama asignada."""
        self._cama_asignada = None

    def get_sala_asignada(self) -> Optional['Sala']:
        """Retorna la sala asignada."""
        return self._sala_asignada

    def asignar_sala(self, sala: 'Sala') -> None:
        """
        Asigna una sala al paciente.

        Args:
            sala: Sala a asignar
        """
        self._sala_asignada = sala

    def get_tratamientos_activos(self) -> List['Tratamiento']:
        """Retorna copia de la lista de tratamientos activos."""
        return self._tratamientos_activos.copy()

    def agregar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Agrega un tratamiento activo.

        Args:
            tratamiento: Tratamiento a agregar
        """
        self._tratamientos_activos.append(tratamiento)

    def get_fecha_egreso(self) -> Optional[date]:
        """Retorna la fecha de egreso."""
        return self._fecha_egreso

    def registrar_egreso(self, fecha: date) -> None:
        """
        Registra la fecha de egreso.

        Args:
            fecha: Fecha de egreso

        Raises:
            ValueError: Si fecha es anterior al ingreso
        """
        if fecha < self._fecha_ingreso:
            raise ValueError("La fecha de egreso no puede ser anterior al ingreso")
        self._fecha_egreso = fecha

    def calcular_dias_internacion(self) -> int:
        """
        Calcula los días de internación.

        Returns:
            Días de internación (hasta hoy si no hay egreso)
        """
        fecha_fin = self._fecha_egreso if self._fecha_egreso else date.today()
        return (fecha_fin - self._fecha_ingreso).days

    def __str__(self) -> str:
        """Retorna representación en string."""
        base = super().__str__()
        sala = f" - Sala {self._sala_asignada.get_numero()}" if self._sala_asignada else ""
        return f"{base} [Internado]{sala}"

# ==============================================================================
# ARCHIVO 33/100: paciente_uci.py
# Directorio: entidades/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/paciente_uci.py
# ==============================================================================

"""
Entidad PacienteUCI - Paciente en Unidad de Cuidados Intensivos.

Representa pacientes críticos que requieren monitoreo continuo.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional, List

from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.pacientes.obra_social import ObraSocial
    from python_hospital.entidades.infraestructura.equipamiento_medico import EquipamientoMedico


class PacienteUCI(PacienteInternado):
    """Paciente en Unidad de Cuidados Intensivos."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            fecha_nacimiento: date,
            tipo_sangre: 'TipoSangre',
            obra_social: Optional['ObraSocial'],
            fecha_ingreso: date,
            diagnostico_ingreso: str,
            nivel_gravedad: int,
            requiere_ventilacion: bool = False
    ):
        """
        Inicializa un paciente de UCI.

        Args:
            dni: DNI único del paciente
            nombre: Nombre completo
            fecha_nacimiento: Fecha de nacimiento
            tipo_sangre: Tipo sanguíneo
            obra_social: Obra social (opcional)
            fecha_ingreso: Fecha de ingreso a UCI
            diagnostico_ingreso: Diagnóstico de ingreso
            nivel_gravedad: Nivel de gravedad (1-10)
            requiere_ventilacion: Si requiere ventilación mecánica

        Raises:
            ValueError: Si nivel de gravedad no está entre 1 y 10
        """
        super().__init__(
            dni, nombre, fecha_nacimiento, tipo_sangre,
            obra_social, fecha_ingreso, diagnostico_ingreso
        )

        if not 1 <= nivel_gravedad <= 10:
            raise ValueError("El nivel de gravedad debe estar entre 1 y 10")

        self._nivel_gravedad = nivel_gravedad
        self._requiere_ventilacion = requiere_ventilacion
        self._equipamiento_asignado: List['EquipamientoMedico'] = []
        self._monitoreo_activo = True

    def get_nivel_gravedad(self) -> int:
        """Retorna el nivel de gravedad."""
        return self._nivel_gravedad

    def set_nivel_gravedad(self, nivel: int) -> None:
        """
        Establece el nivel de gravedad.

        Args:
            nivel: Nivel de gravedad (1-10)

        Raises:
            ValueError: Si nivel no está entre 1 y 10
        """
        if not 1 <= nivel <= 10:
            raise ValueError("El nivel de gravedad debe estar entre 1 y 10")
        self._nivel_gravedad = nivel

    def requiere_ventilacion(self) -> bool:
        """Retorna si requiere ventilación mecánica."""
        return self._requiere_ventilacion

    def get_requiere_ventilacion(self) -> bool:
        """Retorna si requiere ventilación mecánica (alias de requiere_ventilacion)."""
        return self._requiere_ventilacion

    def set_requiere_ventilacion(self, requiere: bool) -> None:
        """Establece si requiere ventilación mecánica."""
        self._requiere_ventilacion = requiere

    def get_equipamiento_asignado(self) -> List['EquipamientoMedico']:
        """Retorna copia de la lista de equipamiento asignado."""
        return self._equipamiento_asignado.copy()

    def asignar_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Asigna equipamiento médico al paciente.

        Args:
            equipo: Equipamiento a asignar
        """
        if equipo not in self._equipamiento_asignado:
            self._equipamiento_asignado.append(equipo)

    def remover_equipamiento(self, equipo: 'EquipamientoMedico') -> None:
        """
        Remueve equipamiento médico del paciente.

        Args:
            equipo: Equipamiento a remover
        """
        if equipo in self._equipamiento_asignado:
            self._equipamiento_asignado.remove(equipo)

    def tiene_monitoreo_activo(self) -> bool:
        """Retorna si el paciente tiene monitoreo activo."""
        return self._monitoreo_activo

    def activar_monitoreo(self) -> None:
        """Activa el monitoreo continuo."""
        self._monitoreo_activo = True

    def desactivar_monitoreo(self) -> None:
        """Desactiva el monitoreo continuo."""
        self._monitoreo_activo = False

    def __str__(self) -> str:
        """Retorna representación en string."""
        base = super().__str__()
        vent = " [Ventilación]" if self._requiere_ventilacion else ""
        return f"{base.replace('[Internado]', '[UCI]')} - Gravedad {self._nivel_gravedad}/10{vent}"

# ==============================================================================
# ARCHIVO 34/100: signos_vitales.py
# Directorio: entidades/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/signos_vitales.py
# ==============================================================================

"""
Entidad SignosVitales - Registro de signos vitales del paciente.

Almacena las mediciones de signos vitales en un momento específico.
"""

from datetime import datetime


class SignosVitales:
    """Signos vitales del paciente en un momento específico."""

    def __init__(
            self,
            temperatura: float,
            presion_sistolica: int,
            presion_diastolica: int,
            frecuencia_cardiaca: int,
            frecuencia_respiratoria: int,
            saturacion_oxigeno: int
    ):
        """
        Inicializa registro de signos vitales.

        Args:
            temperatura: Temperatura corporal en °C
            presion_sistolica: Presión sistólica en mmHg
            presion_diastolica: Presión diastólica en mmHg
            frecuencia_cardiaca: Frecuencia cardíaca en latidos/min
            frecuencia_respiratoria: Frecuencia respiratoria en respiraciones/min
            saturacion_oxigeno: Saturación de oxígeno en %
        """
        self._temperatura = temperatura
        self._presion_sistolica = presion_sistolica
        self._presion_diastolica = presion_diastolica
        self._frecuencia_cardiaca = frecuencia_cardiaca
        self._frecuencia_respiratoria = frecuencia_respiratoria
        self._saturacion_oxigeno = saturacion_oxigeno
        self._fecha_hora = datetime.now()

    def get_temperatura(self) -> float:
        """Retorna la temperatura corporal."""
        return self._temperatura

    def get_presion_sistolica(self) -> int:
        """Retorna la presión sistólica."""
        return self._presion_sistolica

    def get_presion_diastolica(self) -> int:
        """Retorna la presión diastólica."""
        return self._presion_diastolica

    def get_frecuencia_cardiaca(self) -> int:
        """Retorna la frecuencia cardíaca."""
        return self._frecuencia_cardiaca

    def get_frecuencia_respiratoria(self) -> int:
        """Retorna la frecuencia respiratoria."""
        return self._frecuencia_respiratoria

    def get_saturacion_oxigeno(self) -> int:
        """Retorna la saturación de oxígeno."""
        return self._saturacion_oxigeno

    def get_fecha_hora(self) -> datetime:
        """Retorna la fecha y hora del registro."""
        return self._fecha_hora

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Signos Vitales [{self._fecha_hora.strftime('%Y-%m-%d %H:%M:%S')}]\n"
            f"  Temperatura: {self._temperatura}°C\n"
            f"  Presión: {self._presion_sistolica}/{self._presion_diastolica} mmHg\n"
            f"  Frecuencia Cardíaca: {self._frecuencia_cardiaca} lpm\n"
            f"  Frecuencia Respiratoria: {self._frecuencia_respiratoria} rpm\n"
            f"  Saturación O2: {self._saturacion_oxigeno}%"
        )

# ==============================================================================
# ARCHIVO 35/100: tipo_sangre.py
# Directorio: entidades/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/tipo_sangre.py
# ==============================================================================

"""
Enumeración de tipos de sangre.

Define los tipos sanguíneos del sistema ABO con factor Rh.
"""

from enum import Enum


class TipoSangre(Enum):
    """Tipos de sangre según sistema ABO y factor Rh."""

    A_POSITIVO = "A+"
    A_NEGATIVO = "A-"
    B_POSITIVO = "B+"
    B_NEGATIVO = "B-"
    AB_POSITIVO = "AB+"
    AB_NEGATIVO = "AB-"
    O_POSITIVO = "O+"
    O_NEGATIVO = "O-"

    def __str__(self) -> str:
        """Retorna representación en string del tipo de sangre."""
        return self.value


################################################################################
# DIRECTORIO: entidades/personal
################################################################################

# ==============================================================================
# ARCHIVO 36/100: __init__.py
# Directorio: entidades/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 37/100: enfermero.py
# Directorio: entidades/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/enfermero.py
# ==============================================================================

"""
Entidad Enfermero - Enfermero del hospital.

Representa un enfermero con turno asignado y matrícula profesional.
"""

from typing import TYPE_CHECKING, Optional, List

from python_hospital.entidades.personal.matricula_profesional import MatriculaProfesional
from datetime import date

if TYPE_CHECKING:
    from python_hospital.entidades.personal.turno import Turno
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.pacientes.paciente import Paciente


class Enfermero:
    """Enfermero del hospital."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            numero_matricula: str,
            turno: 'Turno'
    ):
        """
        Inicializa un enfermero.

        Args:
            dni: DNI único del enfermero
            nombre: Nombre completo
            numero_matricula: Número de matrícula profesional
            turno: Turno de trabajo

        Raises:
            ValueError: Si DNI no es positivo
        """
        if dni <= 0:
            raise ValueError("El DNI debe ser un número positivo")

        self._dni = dni
        self._nombre = nombre
        self._matricula = MatriculaProfesional(numero_matricula, date.today())
        self._turno = turno
        self._sala_asignada: Optional['Sala'] = None
        self._pacientes_a_cargo: List['Paciente'] = []

    def get_dni(self) -> int:
        """Retorna el DNI del enfermero."""
        return self._dni

    def get_nombre(self) -> str:
        """Retorna el nombre del enfermero."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre del enfermero."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_matricula(self) -> MatriculaProfesional:
        """Retorna la matrícula profesional."""
        return self._matricula

    def get_turno(self) -> 'Turno':
        """Retorna el turno de trabajo."""
        return self._turno

    def set_turno(self, turno: 'Turno') -> None:
        """Establece el turno de trabajo."""
        self._turno = turno

    def get_sala_asignada(self) -> Optional['Sala']:
        """Retorna la sala asignada."""
        return self._sala_asignada

    def asignar_sala(self, sala: 'Sala') -> None:
        """
        Asigna una sala al enfermero.

        Args:
            sala: Sala a asignar
        """
        self._sala_asignada = sala

    def liberar_sala(self) -> None:
        """Libera la sala asignada."""
        self._sala_asignada = None

    def get_pacientes_a_cargo(self) -> List['Paciente']:
        """Retorna copia de la lista de pacientes a cargo."""
        return self._pacientes_a_cargo.copy()

    def asignar_paciente(self, paciente: 'Paciente') -> None:
        """
        Asigna un paciente al enfermero.

        Args:
            paciente: Paciente a asignar
        """
        if paciente not in self._pacientes_a_cargo:
            self._pacientes_a_cargo.append(paciente)

    def remover_paciente(self, paciente: 'Paciente') -> None:
        """
        Remueve un paciente de la lista.

        Args:
            paciente: Paciente a remover
        """
        if paciente in self._pacientes_a_cargo:
            self._pacientes_a_cargo.remove(paciente)

    def puede_atender(self) -> bool:
        """Verifica si el enfermero puede atender (matrícula vigente)."""
        return self._matricula.esta_vigente()

    def __str__(self) -> str:
        """Retorna representación en string."""
        return f"Lic. {self._nombre} - Turno {self._turno.value} (Mat: {self._matricula.get_numero()})"

# ==============================================================================
# ARCHIVO 38/100: especialidad.py
# Directorio: entidades/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/especialidad.py
# ==============================================================================

"""
Enumeración de especialidades médicas.

Define las especialidades médicas disponibles en el sistema hospitalario.
"""

from enum import Enum


class Especialidad(Enum):
    """Especialidades médicas reconocidas."""

    CARDIOLOGIA = "Cardiología"
    TRAUMATOLOGIA = "Traumatología"
    PEDIATRIA = "Pediatría"
    NEUROLOGIA = "Neurología"
    CIRUGIA_GENERAL = "Cirugía General"
    MEDICINA_INTERNA = "Medicina Interna"
    GINECOLOGIA = "Ginecología y Obstetricia"
    DERMATOLOGIA = "Dermatología"
    OFTALMOLOGIA = "Oftalmología"
    PSIQUIATRIA = "Psiquiatría"
    ONCOLOGIA = "Oncología"
    ENDOCRINOLOGIA = "Endocrinología"

    def __str__(self) -> str:
        """Retorna representación en string de la especialidad."""
        return self.value

# ==============================================================================
# ARCHIVO 39/100: guardia.py
# Directorio: entidades/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/guardia.py
# ==============================================================================

"""
Entidad Guardia - Guardia médica programada.

Representa una guardia médica con médico asignado y turno específico.
"""

from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.personal.turno import Turno
    from python_hospital.entidades.personal.especialidad import Especialidad


class Guardia:
    """Guardia médica programada."""

    def __init__(
            self,
            fecha: date,
            turno: 'Turno',
            medico: 'Medico',
            especialidad_requerida: 'Especialidad'
    ):
        """
        Inicializa una guardia médica.

        Args:
            fecha: Fecha de la guardia
            turno: Turno de la guardia
            medico: Médico de guardia
            especialidad_requerida: Especialidad requerida

        Raises:
            ValueError: Si la especialidad del médico no coincide
        """
        if medico.get_especialidad() != especialidad_requerida:
            raise ValueError(
                f"El médico debe tener la especialidad {especialidad_requerida}"
            )

        self._fecha = fecha
        self._turno = turno
        self._medico = medico
        self._especialidad_requerida = especialidad_requerida
        self._activa = True

    def get_fecha(self) -> date:
        """Retorna la fecha de la guardia."""
        return self._fecha

    def get_turno(self) -> 'Turno':
        """Retorna el turno de la guardia."""
        return self._turno

    def get_medico(self) -> 'Medico':
        """Retorna el médico de guardia."""
        return self._medico

    def get_especialidad_requerida(self) -> 'Especialidad':
        """Retorna la especialidad requerida."""
        return self._especialidad_requerida

    def esta_activa(self) -> bool:
        """Retorna si la guardia está activa."""
        return self._activa

    def finalizar(self) -> None:
        """Finaliza la guardia."""
        self._activa = False

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Activa" if self._activa else "Finalizada"
        return (
            f"Guardia {self._fecha} - {self._turno.value} "
            f"({self._especialidad_requerida}) - {estado}\n"
            f"  Médico: {self._medico.get_nombre()}"
        )

# ==============================================================================
# ARCHIVO 40/100: matricula_profesional.py
# Directorio: entidades/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/matricula_profesional.py
# ==============================================================================

"""
Entidad MatriculaProfesional - Matrícula habilitante del profesional.

Representa la matrícula profesional que habilita a ejercer en el hospital.
"""

from datetime import date


class MatriculaProfesional:
    """Matrícula profesional habilitante."""

    def __init__(
            self,
            numero: str,
            fecha_emision: date,
            vigente: bool = True
    ):
        """
        Inicializa una matrícula profesional.

        Args:
            numero: Número de matrícula
            fecha_emision: Fecha de emisión
            vigente: Si está vigente (default True)
        """
        self._numero = numero
        self._fecha_emision = fecha_emision
        self._vigente = vigente

    def get_numero(self) -> str:
        """Retorna el número de matrícula."""
        return self._numero

    def get_fecha_emision(self) -> date:
        """Retorna la fecha de emisión."""
        return self._fecha_emision

    def esta_vigente(self) -> bool:
        """Retorna si la matrícula está vigente."""
        return self._vigente

    def suspender(self) -> None:
        """Suspende la matrícula."""
        self._vigente = False

    def rehabilitar(self) -> None:
        """Rehabilita la matrícula."""
        self._vigente = True

    def __str__(self) -> str:
        """Retorna representación en string."""
        estado = "Vigente" if self._vigente else "Suspendida"
        return f"Matrícula {self._numero} ({estado})"

# ==============================================================================
# ARCHIVO 41/100: medico.py
# Directorio: entidades/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/medico.py
# ==============================================================================

"""
Entidad Medico - Médico del hospital.

Representa un médico con especialidad y matrícula profesional.
"""

from typing import TYPE_CHECKING, List

from python_hospital.entidades.personal.matricula_profesional import MatriculaProfesional
from datetime import date

if TYPE_CHECKING:
    from python_hospital.entidades.personal.especialidad import Especialidad
    from python_hospital.entidades.pacientes.paciente import Paciente


class Medico:
    """Médico del hospital."""

    def __init__(
            self,
            dni: int,
            nombre: str,
            numero_matricula: str,
            especialidad: 'Especialidad'
    ):
        """
        Inicializa un médico.

        Args:
            dni: DNI único del médico
            nombre: Nombre completo
            numero_matricula: Número de matrícula profesional
            especialidad: Especialidad médica

        Raises:
            ValueError: Si DNI no es positivo
        """
        if dni <= 0:
            raise ValueError("El DNI debe ser un número positivo")

        self._dni = dni
        self._nombre = nombre
        self._matricula = MatriculaProfesional(numero_matricula, date.today())
        self._especialidad = especialidad
        self._pacientes_a_cargo: List['Paciente'] = []

    def get_dni(self) -> int:
        """Retorna el DNI del médico."""
        return self._dni

    def get_nombre(self) -> str:
        """Retorna el nombre del médico."""
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """Establece el nombre del médico."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre

    def get_matricula(self) -> MatriculaProfesional:
        """Retorna la matrícula profesional."""
        return self._matricula

    def get_especialidad(self) -> 'Especialidad':
        """Retorna la especialidad médica."""
        return self._especialidad

    def set_especialidad(self, especialidad: 'Especialidad') -> None:
        """Establece la especialidad médica."""
        self._especialidad = especialidad

    def get_pacientes_a_cargo(self) -> List['Paciente']:
        """Retorna copia de la lista de pacientes a cargo."""
        return self._pacientes_a_cargo.copy()

    def asignar_paciente(self, paciente: 'Paciente') -> None:
        """
        Asigna un paciente al médico.

        Args:
            paciente: Paciente a asignar
        """
        if paciente not in self._pacientes_a_cargo:
            self._pacientes_a_cargo.append(paciente)

    def remover_paciente(self, paciente: 'Paciente') -> None:
        """
        Remueve un paciente de la lista.

        Args:
            paciente: Paciente a remover
        """
        if paciente in self._pacientes_a_cargo:
            self._pacientes_a_cargo.remove(paciente)

    def puede_atender(self) -> bool:
        """Verifica si el médico puede atender (matrícula vigente)."""
        return self._matricula.esta_vigente()

    def __str__(self) -> str:
        """Retorna representación en string."""
        return f"Dr/a. {self._nombre} - {self._especialidad} (Mat: {self._matricula.get_numero()})"

# ==============================================================================
# ARCHIVO 42/100: turno.py
# Directorio: entidades/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/turno.py
# ==============================================================================

"""
Enumeración de turnos de trabajo.

Define los turnos disponibles para el personal hospitalario.
"""

from enum import Enum


class Turno(Enum):
    """Turnos de trabajo del personal."""

    MANANA = "Mañana"
    TARDE = "Tarde"
    NOCHE = "Noche"

    def __str__(self) -> str:
        """Retorna representación en string del turno."""
        return self.value

    def get_horario(self) -> str:
        """
        Retorna el horario del turno.

        Returns:
            String con el horario del turno
        """
        horarios = {
            Turno.MANANA: "07:00 - 15:00",
            Turno.TARDE: "15:00 - 23:00",
            Turno.NOCHE: "23:00 - 07:00"
        }
        return horarios[self]


################################################################################
# DIRECTORIO: excepciones
################################################################################

# ==============================================================================
# ARCHIVO 43/100: __init__.py
# Directorio: excepciones
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 44/100: cama_no_disponible_exception.py
# Directorio: excepciones
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/cama_no_disponible_exception.py
# ==============================================================================

"""
Excepción de cama no disponible.

Se lanza cuando se intenta asignar una cama que no está disponible.
"""

from typing import TYPE_CHECKING, Optional
from python_hospital.excepciones.hospital_exception import HospitalException

if TYPE_CHECKING:
    from python_hospital.entidades.infraestructura.cama import Cama, EstadoCama


class CamaNoDisponibleException(HospitalException):
    """Excepción cuando una cama no está disponible."""

    def __init__(
            self,
            cama: 'Cama',
            estado_actual: 'EstadoCama',
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de cama no disponible.

        Args:
            cama: Cama que no está disponible
            estado_actual: Estado actual de la cama
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = (
            f"La cama {cama.get_numero()} no está disponible. "
            f"Estado actual: {estado_actual.value}"
        )
        mensaje_tecnico = (
            f"Intento de asignar cama {cama.get_numero()} "
            f"en sala {cama.get_sala().get_numero()} "
            f"con estado {estado_actual.value}"
        )

        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._cama = cama
        self._estado_actual = estado_actual

    def get_cama(self) -> 'Cama':
        """
        Retorna la cama involucrada.

        Returns:
            Cama que no está disponible
        """
        return self._cama

    def get_estado_cama(self) -> 'EstadoCama':
        """
        Retorna el estado actual de la cama.

        Returns:
            Estado actual de la cama
        """
        return self._estado_actual

    def get_numero_cama(self) -> str:
        """
        Retorna el número de cama.

        Returns:
            Número de cama
        """
        return self._cama.get_numero()

    def get_sala(self) -> str:
        """
        Retorna el número de sala.

        Returns:
            Número de sala donde está la cama
        """
        return self._cama.get_sala().get_numero()

# ==============================================================================
# ARCHIVO 45/100: credencial_invalida_exception.py
# Directorio: excepciones
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/credencial_invalida_exception.py
# ==============================================================================

"""
Excepción de credencial inválida.

Se lanza cuando un profesional no tiene credenciales válidas para realizar una operación.
"""

from typing import Optional
from python_hospital.excepciones.hospital_exception import HospitalException


class CredencialInvalidaException(HospitalException):
    """Excepción cuando las credenciales de un profesional no son válidas."""

    def __init__(
            self,
            nombre_profesional: str,
            numero_matricula: str,
            motivo: str = "Matrícula suspendida o inválida",
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de credencial inválida.

        Args:
            nombre_profesional: Nombre del profesional
            numero_matricula: Número de matrícula
            motivo: Motivo de invalidez
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = (
            f"El profesional {nombre_profesional} no puede realizar esta operación. "
            f"Motivo: {motivo}"
        )
        mensaje_tecnico = (
            f"Credenciales inválidas para profesional {nombre_profesional} "
            f"con matrícula {numero_matricula}. Motivo: {motivo}"
        )

        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._nombre_profesional = nombre_profesional
        self._numero_matricula = numero_matricula
        self._motivo = motivo

    def get_nombre_profesional(self) -> str:
        """
        Retorna el nombre del profesional.

        Returns:
            Nombre del profesional
        """
        return self._nombre_profesional

    def get_numero_matricula(self) -> str:
        """
        Retorna el número de matrícula.

        Returns:
            Número de matrícula
        """
        return self._numero_matricula

    def get_motivo(self) -> str:
        """
        Retorna el motivo de invalidez.

        Returns:
            Motivo por el cual las credenciales no son válidas
        """
        return self._motivo


class MatriculaSuspendidaException(CredencialInvalidaException):
    """Excepción específica cuando la matrícula está suspendida."""

    def __init__(
            self,
            nombre_profesional: str,
            numero_matricula: str,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de matrícula suspendida.

        Args:
            nombre_profesional: Nombre del profesional
            numero_matricula: Número de matrícula
            causa: Excepción causa (opcional)
        """
        super().__init__(
            nombre_profesional,
            numero_matricula,
            "Matrícula suspendida",
            causa
        )


class MatriculaVencidaException(CredencialInvalidaException):
    """Excepción específica cuando la matrícula está vencida."""

    def __init__(
            self,
            nombre_profesional: str,
            numero_matricula: str,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de matrícula vencida.

        Args:
            nombre_profesional: Nombre del profesional
            numero_matricula: Número de matrícula
            causa: Excepción causa (opcional)
        """
        super().__init__(
            nombre_profesional,
            numero_matricula,
            "Matrícula vencida",
            causa
        )

# ==============================================================================
# ARCHIVO 46/100: hospital_exception.py
# Directorio: excepciones
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/hospital_exception.py
# ==============================================================================

"""
Excepción base del sistema hospitalario.

Clase base para todas las excepciones de dominio del sistema.
"""

from typing import Optional


class HospitalException(Exception):
    """Excepción base para errores del sistema hospitalario."""

    def __init__(
            self,
            mensaje_usuario: str,
            mensaje_tecnico: Optional[str] = None,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa una excepción hospitalaria.

        Args:
            mensaje_usuario: Mensaje para mostrar al usuario final
            mensaje_tecnico: Mensaje técnico para logs (opcional)
            causa: Excepción original que causó este error (opcional)
        """
        super().__init__(mensaje_usuario)
        self._mensaje_usuario = mensaje_usuario
        self._mensaje_tecnico = mensaje_tecnico or mensaje_usuario
        self._causa = causa

    def get_user_message(self) -> str:
        """
        Retorna el mensaje para el usuario.

        Returns:
            Mensaje amigable para el usuario
        """
        return self._mensaje_usuario

    def get_technical_message(self) -> str:
        """
        Retorna el mensaje técnico para logs.

        Returns:
            Mensaje técnico detallado
        """
        return self._mensaje_tecnico

    def get_causa(self) -> Optional[Exception]:
        """
        Retorna la excepción original que causó este error.

        Returns:
            Excepción causa o None
        """
        return self._causa

    def get_full_message(self) -> str:
        """
        Retorna el mensaje completo con detalles técnicos.

        Returns:
            Mensaje completo para debugging
        """
        mensaje = f"Error: {self._mensaje_usuario}\n"
        mensaje += f"Detalles técnicos: {self._mensaje_tecnico}"

        if self._causa:
            mensaje += f"\nCausa original: {str(self._causa)}"

        return mensaje

    def __str__(self) -> str:
        """Retorna representación en string."""
        return self._mensaje_usuario

# ==============================================================================
# ARCHIVO 47/100: medicamento_agotado_exception.py
# Directorio: excepciones
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/medicamento_agotado_exception.py
# ==============================================================================

"""
Excepción de medicamento agotado.

Se lanza cuando se intenta dispensar un medicamento sin stock suficiente.
"""

from typing import TYPE_CHECKING, Optional
from python_hospital.excepciones.hospital_exception import HospitalException

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class MedicamentoAgotadoException(HospitalException):
    """Excepción cuando un medicamento está agotado o con stock insuficiente."""

    def __init__(
            self,
            medicamento: 'Medicamento',
            stock_actual: int,
            cantidad_solicitada: int,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de medicamento agotado.

        Args:
            medicamento: Medicamento sin stock
            stock_actual: Stock actual disponible
            cantidad_solicitada: Cantidad que se intentó dispensar
            causa: Excepción causa (opcional)
        """
        if stock_actual == 0:
            mensaje_usuario = (
                f"El medicamento {medicamento.get_nombre_generico()} está agotado. "
                f"Stock actual: 0 unidades"
            )
        else:
            mensaje_usuario = (
                f"Stock insuficiente de {medicamento.get_nombre_generico()}. "
                f"Disponible: {stock_actual} unidades. "
                f"Solicitado: {cantidad_solicitada} unidades"
            )

        mensaje_tecnico = (
            f"Intento de dispensar {cantidad_solicitada} unidades de "
            f"{medicamento.get_nombre_generico()} (código: {medicamento.get_codigo()}) "
            f"con stock actual de {stock_actual} unidades"
        )

        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._medicamento = medicamento
        self._stock_actual = stock_actual
        self._cantidad_solicitada = cantidad_solicitada

    def get_medicamento(self) -> 'Medicamento':
        """
        Retorna el medicamento involucrado.

        Returns:
            Medicamento sin stock
        """
        return self._medicamento

    def get_stock_actual(self) -> int:
        """
        Retorna el stock actual.

        Returns:
            Cantidad actual en stock
        """
        return self._stock_actual

    def get_cantidad_solicitada(self) -> int:
        """
        Retorna la cantidad solicitada.

        Returns:
            Cantidad que se intentó dispensar
        """
        return self._cantidad_solicitada

    def get_deficit(self) -> int:
        """
        Calcula el déficit de stock.

        Returns:
            Cantidad faltante para cumplir con la solicitud
        """
        return max(0, self._cantidad_solicitada - self._stock_actual)

    def get_codigo_medicamento(self) -> str:
        """
        Retorna el código del medicamento.

        Returns:
            Código del medicamento
        """
        return self._medicamento.get_codigo()

    def get_nombre_medicamento(self) -> str:
        """
        Retorna el nombre genérico del medicamento.

        Returns:
            Nombre genérico
        """
        return self._medicamento.get_nombre_generico()

# ==============================================================================
# ARCHIVO 48/100: paciente_exception.py
# Directorio: excepciones
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/paciente_exception.py
# ==============================================================================

"""
Excepciones relacionadas con pacientes.

Define excepciones específicas para operaciones con pacientes.
"""

from typing import Optional
from python_hospital.excepciones.hospital_exception import HospitalException


class PacienteException(HospitalException):
    """Excepción base para errores relacionados con pacientes."""

    def __init__(
            self,
            dni_paciente: int,
            mensaje_usuario: str,
            mensaje_tecnico: Optional[str] = None,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa una excepción de paciente.

        Args:
            dni_paciente: DNI del paciente involucrado
            mensaje_usuario: Mensaje para el usuario
            mensaje_tecnico: Mensaje técnico (opcional)
            causa: Excepción causa (opcional)
        """
        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._dni_paciente = dni_paciente

    def get_dni_paciente(self) -> int:
        """
        Retorna el DNI del paciente.

        Returns:
            DNI del paciente
        """
        return self._dni_paciente


class PacienteNoEncontradoException(PacienteException):
    """Excepción cuando no se encuentra un paciente."""

    def __init__(self, dni_paciente: int):
        """
        Inicializa excepción de paciente no encontrado.

        Args:
            dni_paciente: DNI del paciente buscado
        """
        mensaje_usuario = f"No se encontró paciente con DNI {dni_paciente}"
        mensaje_tecnico = f"Paciente con DNI {dni_paciente} no existe en el sistema"
        super().__init__(dni_paciente, mensaje_usuario, mensaje_tecnico)


class PacienteDuplicadoException(PacienteException):
    """Excepción cuando se intenta crear un paciente duplicado."""

    def __init__(self, dni_paciente: int):
        """
        Inicializa excepción de paciente duplicado.

        Args:
            dni_paciente: DNI del paciente duplicado
        """
        mensaje_usuario = f"Ya existe un paciente con DNI {dni_paciente}"
        mensaje_tecnico = f"Intento de crear paciente duplicado con DNI {dni_paciente}"
        super().__init__(dni_paciente, mensaje_usuario, mensaje_tecnico)

# ==============================================================================
# ARCHIVO 49/100: persistencia_exception.py
# Directorio: excepciones
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/persistencia_exception.py
# ==============================================================================

"""
Excepción de persistencia.

Se lanza cuando ocurren errores al guardar o leer datos del sistema.
"""

from enum import Enum
from typing import Optional
from python_hospital.excepciones.hospital_exception import HospitalException


class TipoOperacionPersistencia(Enum):
    """Tipos de operaciones de persistencia."""

    GUARDAR = "Guardar"
    LEER = "Leer"
    ACTUALIZAR = "Actualizar"
    ELIMINAR = "Eliminar"

    def __str__(self) -> str:
        """Retorna representación en string."""
        return self.value


class PersistenciaException(HospitalException):
    """Excepción cuando ocurre un error de persistencia."""

    def __init__(
            self,
            nombre_archivo: str,
            tipo_operacion: TipoOperacionPersistencia,
            mensaje_usuario: str,
            mensaje_tecnico: Optional[str] = None,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de persistencia.

        Args:
            nombre_archivo: Nombre del archivo involucrado
            tipo_operacion: Tipo de operación que falló
            mensaje_usuario: Mensaje para el usuario
            mensaje_tecnico: Mensaje técnico (opcional)
            causa: Excepción causa (opcional)
        """
        if not mensaje_tecnico:
            mensaje_tecnico = (
                f"Error al {tipo_operacion.value.lower()} archivo {nombre_archivo}"
            )

        super().__init__(mensaje_usuario, mensaje_tecnico, causa)
        self._nombre_archivo = nombre_archivo
        self._tipo_operacion = tipo_operacion

    def get_nombre_archivo(self) -> str:
        """
        Retorna el nombre del archivo.

        Returns:
            Nombre del archivo involucrado
        """
        return self._nombre_archivo

    def get_tipo_operacion(self) -> TipoOperacionPersistencia:
        """
        Retorna el tipo de operación.

        Returns:
            Tipo de operación que falló
        """
        return self._tipo_operacion


class ArchivoNoEncontradoException(PersistenciaException):
    """Excepción cuando no se encuentra un archivo."""

    def __init__(
            self,
            nombre_archivo: str,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de archivo no encontrado.

        Args:
            nombre_archivo: Nombre del archivo buscado
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = f"No se encontró el archivo: {nombre_archivo}"
        mensaje_tecnico = f"Archivo {nombre_archivo} no existe en el sistema"

        super().__init__(
            nombre_archivo,
            TipoOperacionPersistencia.LEER,
            mensaje_usuario,
            mensaje_tecnico,
            causa
        )


class ArchivoCorruptoException(PersistenciaException):
    """Excepción cuando un archivo está corrupto."""

    def __init__(
            self,
            nombre_archivo: str,
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de archivo corrupto.

        Args:
            nombre_archivo: Nombre del archivo corrupto
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = (
            f"El archivo {nombre_archivo} está corrupto o no se puede leer. "
            f"Es posible que deba restaurarse desde un respaldo."
        )
        mensaje_tecnico = (
            f"Error de deserialización al leer archivo {nombre_archivo}. "
            f"Archivo corrupto o formato inválido."
        )

        super().__init__(
            nombre_archivo,
            TipoOperacionPersistencia.LEER,
            mensaje_usuario,
            mensaje_tecnico,
            causa
        )


class ErrorEscrituraException(PersistenciaException):
    """Excepción cuando falla la escritura de un archivo."""

    def __init__(
            self,
            nombre_archivo: str,
            motivo: str = "Error de permisos o disco lleno",
            causa: Optional[Exception] = None
    ):
        """
        Inicializa excepción de error de escritura.

        Args:
            nombre_archivo: Nombre del archivo
            motivo: Motivo del error
            causa: Excepción causa (opcional)
        """
        mensaje_usuario = (
            f"No se pudo guardar el archivo {nombre_archivo}. "
            f"Motivo: {motivo}"
        )
        mensaje_tecnico = (
            f"Error al escribir archivo {nombre_archivo}. "
            f"Detalles: {motivo}"
        )

        super().__init__(
            nombre_archivo,
            TipoOperacionPersistencia.GUARDAR,
            mensaje_usuario,
            mensaje_tecnico,
            causa
        )


################################################################################
# DIRECTORIO: monitoreo
################################################################################

# ==============================================================================
# ARCHIVO 50/100: __init__.py
# Directorio: monitoreo
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: monitoreo/control
################################################################################

# ==============================================================================
# ARCHIVO 51/100: __init__.py
# Directorio: monitoreo/control
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/control/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 52/100: alerta_critica_task.py
# Directorio: monitoreo/control
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/control/alerta_critica_task.py
# ==============================================================================

"""
Sistema de alertas críticas automáticas.

Thread daemon que observa monitores y genera alertas cuando detecta valores críticos.
"""

import threading
import time
from typing import TYPE_CHECKING, Tuple, Union, Any

from constantes import (
    INTERVALO_EVALUACION_ALERTAS,
    TEMPERATURA_CRITICA_BAJA,
    TEMPERATURA_CRITICA_ALTA,
    PRESION_SISTOLICA_CRITICA_BAJA,
    PRESION_SISTOLICA_CRITICA_ALTA,
    FRECUENCIA_CRITICA_BAJA,
    FRECUENCIA_CRITICA_ALTA
)
from python_hospital.patrones.observer.observer import Observer
from python_hospital.patrones.observer.evento_critico import EventoCritico, TipoAlerta, NivelSeveridad

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI
    from python_hospital.entidades.personal.enfermero import Enfermero
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.monitoreo.sensores.monitor_temperatura_task import MonitorTemperaturaTask
    from python_hospital.monitoreo.sensores.monitor_presion_task import MonitorPresionTask
    from python_hospital.monitoreo.sensores.monitor_frecuencia_task import MonitorFrecuenciaTask


class AlertaCriticaTask(threading.Thread, Observer[Union[float, Tuple[int, int], int]]):
    """Sistema de alertas que observa múltiples monitores."""

    def __init__(
            self,
            monitor_temperatura: 'MonitorTemperaturaTask',
            monitor_presion: 'MonitorPresionTask',
            monitor_frecuencia: 'MonitorFrecuenciaTask',
            paciente: 'PacienteUCI',
            enfermero_cargo: 'Enfermero',
            medico_guardia: 'Medico'
    ):
        """
        Inicializa el sistema de alertas críticas.

        Args:
            monitor_temperatura: Monitor de temperatura a observar
            monitor_presion: Monitor de presión a observar
            monitor_frecuencia: Monitor de frecuencia a observar
            paciente: Paciente UCI monitoreado
            enfermero_cargo: Enfermero a cargo
            medico_guardia: Médico de guardia
        """
        threading.Thread.__init__(self, daemon=True)

        self._paciente = paciente
        self._enfermero = enfermero_cargo
        self._medico = medico_guardia
        self._detenido = threading.Event()

        # Valores actuales
        self._ultima_temperatura: float = 37.0
        self._ultima_presion: Tuple[int, int] = (120, 80)
        self._ultima_frecuencia: int = 75

        # Suscribirse a los monitores
        monitor_temperatura.agregar_observador(self)
        monitor_presion.agregar_observador(self)
        monitor_frecuencia.agregar_observador(self)

    def actualizar(self, evento) -> None:
        """
        Recibe notificaciones de los monitores.

        Args:
            evento: Valor del signo vital (float, tuple o int)
        """
        # Determinar tipo de evento y actualizar valor correspondiente
        if isinstance(evento, float):
            # Temperatura
            self._ultima_temperatura = evento
        elif isinstance(evento, tuple) and len(evento) == 2:
            # Presión arterial
            self._ultima_presion = evento
        elif isinstance(evento, int):
            # Frecuencia cardíaca
            self._ultima_frecuencia = evento

    def run(self) -> None:
        """
        Ejecuta evaluación continua de signos vitales.

        Evalúa cada INTERVALO_EVALUACION_ALERTAS segundos si hay valores críticos.
        """
        print(f"[Sistema Alertas] Iniciado para paciente {self._paciente.get_nombre()}")

        while not self._detenido.is_set():
            # Evaluar si hay valores críticos
            self._evaluar_signos_criticos()

            # Esperar siguiente evaluación
            time.sleep(INTERVALO_EVALUACION_ALERTAS)

        print(f"[Sistema Alertas] Detenido para paciente {self._paciente.get_nombre()}")

    def _evaluar_signos_criticos(self) -> None:
        """Evalúa todos los signos vitales y genera alertas si hay valores críticos."""
        # Evaluar temperatura
        if self._ultima_temperatura < TEMPERATURA_CRITICA_BAJA:
            self._generar_alerta(
                TipoAlerta.TEMPERATURA,
                self._ultima_temperatura,
                NivelSeveridad.CRITICO
            )
        elif self._ultima_temperatura > TEMPERATURA_CRITICA_ALTA:
            self._generar_alerta(
                TipoAlerta.TEMPERATURA,
                self._ultima_temperatura,
                NivelSeveridad.CRITICO
            )

        # Evaluar presión arterial
        sistolica, diastolica = self._ultima_presion
        if sistolica < PRESION_SISTOLICA_CRITICA_BAJA:
            self._generar_alerta(
                TipoAlerta.PRESION,
                self._ultima_presion,
                NivelSeveridad.CRITICO
            )
        elif sistolica > PRESION_SISTOLICA_CRITICA_ALTA:
            self._generar_alerta(
                TipoAlerta.PRESION,
                self._ultima_presion,
                NivelSeveridad.CRITICO
            )

        # Evaluar frecuencia cardíaca
        if self._ultima_frecuencia < FRECUENCIA_CRITICA_BAJA:
            self._generar_alerta(
                TipoAlerta.FRECUENCIA,
                self._ultima_frecuencia,
                NivelSeveridad.CRITICO
            )
        elif self._ultima_frecuencia > FRECUENCIA_CRITICA_ALTA:
            self._generar_alerta(
                TipoAlerta.FRECUENCIA,
                self._ultima_frecuencia,
                NivelSeveridad.CRITICO
            )

    def _generar_alerta(
            self,
            tipo_alerta: TipoAlerta,
            valor_critico: Any,
            nivel: NivelSeveridad
    ) -> None:
        """
        Genera una alerta crítica y notifica al personal.

        Args:
            tipo_alerta: Tipo de alerta
            valor_critico: Valor que generó la alerta
            nivel: Nivel de severidad
        """
        # Crear evento crítico
        evento = EventoCritico(
            tipo_alerta=tipo_alerta,
            paciente=self._paciente,
            valor_critico=valor_critico,
            nivel_severidad=nivel,
            personal_notificado=[self._enfermero, self._medico]
        )

        # Mostrar alerta en consola
        print()
        print("=" * 70)
        print(f"[ALERTA CRITICA] {tipo_alerta.value}")
        print("=" * 70)
        print(str(evento))
        print("=" * 70)
        print()

    def detener(self) -> None:
        """Señaliza al thread que debe detenerse."""
        self._detenido.set()

    def esta_detenido(self) -> bool:
        """
        Verifica si el sistema está detenido.

        Returns:
            True si está detenido, False si no
        """
        return self._detenido.is_set()


################################################################################
# DIRECTORIO: monitoreo/sensores
################################################################################

# ==============================================================================
# ARCHIVO 53/100: __init__.py
# Directorio: monitoreo/sensores
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/sensores/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 54/100: monitor_frecuencia_task.py
# Directorio: monitoreo/sensores
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/sensores/monitor_frecuencia_task.py
# ==============================================================================

"""
Monitor de frecuencia cardíaca en tiempo real.

Thread daemon que lee frecuencia cada 2 segundos y notifica a observadores.
"""

import threading
import time
import random
from typing import TYPE_CHECKING

from constantes import (
    INTERVALO_MONITOR_FRECUENCIA,
    FRECUENCIA_MIN,
    FRECUENCIA_MAX
)
from python_hospital.patrones.observer.observable import Observable

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI


class MonitorFrecuenciaTask(threading.Thread, Observable[int]):
    """Monitor de frecuencia cardíaca que notifica cambios (Observable)."""

    def __init__(self, paciente: 'PacienteUCI'):
        """
        Inicializa el monitor de frecuencia cardíaca.

        Args:
            paciente: Paciente UCI a monitorear
        """
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)

        self._paciente = paciente
        self._detenido = threading.Event()
        self._ultima_lectura: int = 75

    def run(self) -> None:
        """
        Ejecuta el monitoreo continuo de frecuencia cardíaca.

        Lee frecuencia cada INTERVALO_MONITOR_FRECUENCIA segundos
        y notifica a todos los observadores.
        """
        print(f"[Monitor Frecuencia] Iniciado para paciente {self._paciente.get_nombre()}")

        while not self._detenido.is_set():
            # Leer frecuencia cardíaca
            frecuencia = self._leer_frecuencia()
            self._ultima_lectura = frecuencia

            # Notificar a observadores
            self.notificar_observadores(frecuencia)

            # Esperar siguiente lectura
            time.sleep(INTERVALO_MONITOR_FRECUENCIA)

        print(f"[Monitor Frecuencia] Detenido para paciente {self._paciente.get_nombre()}")

    def _leer_frecuencia(self) -> int:
        """
        Simula lectura de sensor de frecuencia cardíaca.

        Returns:
            Frecuencia cardíaca en latidos por minuto
        """
        # Genera frecuencia aleatoria con posibilidad de valores críticos
        if random.random() < 0.1:  # 10% chance de valor crítico
            if random.random() < 0.5:
                # Bradicardia
                frecuencia = random.randint(FRECUENCIA_MIN, 50)
            else:
                # Taquicardia
                frecuencia = random.randint(120, FRECUENCIA_MAX)
        else:
            # Rango normal
            frecuencia = random.randint(60, 100)

        return frecuencia

    def get_ultima_lectura(self) -> int:
        """
        Retorna la última lectura realizada.

        Returns:
            Última frecuencia cardíaca leída
        """
        return self._ultima_lectura

    def detener(self) -> None:
        """Señaliza al thread que debe detenerse."""
        self._detenido.set()

    def esta_detenido(self) -> bool:
        """
        Verifica si el monitor está detenido.

        Returns:
            True si está detenido, False si no
        """
        return self._detenido.is_set()

# ==============================================================================
# ARCHIVO 55/100: monitor_presion_task.py
# Directorio: monitoreo/sensores
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/sensores/monitor_presion_task.py
# ==============================================================================

"""
Monitor de presión arterial en tiempo real.

Thread daemon que lee presión cada 4 segundos y notifica a observadores.
"""

import threading
import time
import random
from typing import TYPE_CHECKING, Tuple

from constantes import (
    INTERVALO_MONITOR_PRESION,
    PRESION_SISTOLICA_MIN,
    PRESION_SISTOLICA_MAX,
    PRESION_DIASTOLICA_MIN,
    PRESION_DIASTOLICA_MAX
)
from python_hospital.patrones.observer.observable import Observable

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI


class MonitorPresionTask(threading.Thread, Observable[Tuple[int, int]]):
    """Monitor de presión arterial que notifica cambios (Observable)."""

    def __init__(self, paciente: 'PacienteUCI'):
        """
        Inicializa el monitor de presión arterial.

        Args:
            paciente: Paciente UCI a monitorear
        """
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)

        self._paciente = paciente
        self._detenido = threading.Event()
        self._ultima_lectura: Tuple[int, int] = (120, 80)

    def run(self) -> None:
        """
        Ejecuta el monitoreo continuo de presión arterial.

        Lee presión cada INTERVALO_MONITOR_PRESION segundos
        y notifica a todos los observadores con tupla (sistólica, diastólica).
        """
        print(f"[Monitor Presión] Iniciado para paciente {self._paciente.get_nombre()}")

        while not self._detenido.is_set():
            # Leer presión
            presion = self._leer_presion()
            self._ultima_lectura = presion

            # Notificar a observadores
            self.notificar_observadores(presion)

            # Esperar siguiente lectura
            time.sleep(INTERVALO_MONITOR_PRESION)

        print(f"[Monitor Presión] Detenido para paciente {self._paciente.get_nombre()}")

    def _leer_presion(self) -> Tuple[int, int]:
        """
        Simula lectura de sensor de presión arterial.

        Returns:
            Tupla (presión sistólica, presión diastólica) en mmHg
        """
        # Genera presión aleatoria con posibilidad de valores críticos
        if random.random() < 0.1:  # 10% chance de valor crítico
            if random.random() < 0.5:
                # Hipotensión
                sistolica = random.randint(PRESION_SISTOLICA_MIN, 90)
                diastolica = random.randint(PRESION_DIASTOLICA_MIN, 60)
            else:
                # Hipertensión
                sistolica = random.randint(180, PRESION_SISTOLICA_MAX)
                diastolica = random.randint(110, PRESION_DIASTOLICA_MAX)
        else:
            # Rango normal
            sistolica = random.randint(110, 140)
            diastolica = random.randint(70, 90)

        return (sistolica, diastolica)

    def get_ultima_lectura(self) -> Tuple[int, int]:
        """
        Retorna la última lectura realizada.

        Returns:
            Tupla con última presión leída (sistólica, diastólica)
        """
        return self._ultima_lectura

    def detener(self) -> None:
        """Señaliza al thread que debe detenerse."""
        self._detenido.set()

    def esta_detenido(self) -> bool:
        """
        Verifica si el monitor está detenido.

        Returns:
            True si está detenido, False si no
        """
        return self._detenido.is_set()

# ==============================================================================
# ARCHIVO 56/100: monitor_temperatura_task.py
# Directorio: monitoreo/sensores
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/monitoreo/sensores/monitor_temperatura_task.py
# ==============================================================================

"""
Monitor de temperatura corporal en tiempo real.

Thread daemon que lee temperatura cada 3 segundos y notifica a observadores.
"""

import threading
import time
import random
from typing import TYPE_CHECKING

from constantes import (
    INTERVALO_MONITOR_TEMPERATURA,
    TEMPERATURA_MIN,
    TEMPERATURA_MAX
)
from python_hospital.patrones.observer.observable import Observable

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI


class MonitorTemperaturaTask(threading.Thread, Observable[float]):
    """Monitor de temperatura corporal que notifica cambios (Observable)."""

    def __init__(self, paciente: 'PacienteUCI'):
        """
        Inicializa el monitor de temperatura.

        Args:
            paciente: Paciente UCI a monitorear
        """
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)

        self._paciente = paciente
        self._detenido = threading.Event()
        self._ultima_lectura: float = 37.0

    def run(self) -> None:
        """
        Ejecuta el monitoreo continuo de temperatura.

        Lee temperatura cada INTERVALO_MONITOR_TEMPERATURA segundos
        y notifica a todos los observadores.
        """
        print(f"[Monitor Temperatura] Iniciado para paciente {self._paciente.get_nombre()}")

        while not self._detenido.is_set():
            # Leer temperatura
            temperatura = self._leer_temperatura()
            self._ultima_lectura = temperatura

            # Notificar a observadores
            self.notificar_observadores(temperatura)

            # Esperar siguiente lectura
            time.sleep(INTERVALO_MONITOR_TEMPERATURA)

        print(f"[Monitor Temperatura] Detenido para paciente {self._paciente.get_nombre()}")

    def _leer_temperatura(self) -> float:
        """
        Simula lectura de sensor de temperatura.

        Returns:
            Temperatura corporal en °C
        """
        # Genera temperatura aleatoria en rango normal con posibilidad de valores críticos
        if random.random() < 0.1:  # 10% chance de valor crítico
            if random.random() < 0.5:
                # Hipotermia
                temperatura = random.uniform(TEMPERATURA_MIN, 36.0)
            else:
                # Hipertermia
                temperatura = random.uniform(38.5, TEMPERATURA_MAX)
        else:
            # Rango normal
            temperatura = random.uniform(36.0, 37.5)

        return round(temperatura, 1)

    def get_ultima_lectura(self) -> float:
        """
        Retorna la última lectura realizada.

        Returns:
            Última temperatura leída
        """
        return self._ultima_lectura

    def detener(self) -> None:
        """Señaliza al thread que debe detenerse."""
        self._detenido.set()

    def esta_detenido(self) -> bool:
        """
        Verifica si el monitor está detenido.

        Returns:
            True si está detenido, False si no
        """
        return self._detenido.is_set()


################################################################################
# DIRECTORIO: patrones
################################################################################

# ==============================================================================
# ARCHIVO 57/100: __init__.py
# Directorio: patrones
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones/factory
################################################################################

# ==============================================================================
# ARCHIVO 58/100: __init__.py
# Directorio: patrones/factory
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/factory/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 59/100: paciente_factory.py
# Directorio: patrones/factory
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/factory/paciente_factory.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 60/100: tratamiento_factory.py
# Directorio: patrones/factory
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/factory/tratamiento_factory.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: patrones/observer
################################################################################

# ==============================================================================
# ARCHIVO 61/100: __init__.py
# Directorio: patrones/observer
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/observer/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 62/100: evento_critico.py
# Directorio: patrones/observer
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/observer/evento_critico.py
# ==============================================================================

"""
EventoCritico - Eventos inmutables para el sistema de alertas

Este módulo define la estructura de eventos críticos generados por el
sistema de monitoreo de signos vitales en UCI.
"""

from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING, List, Any

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente


class NivelSeveridad(Enum):
    """
    Nivel de severidad de un evento crítico.

    Attributes:
        ADVERTENCIA: Evento que requiere atención pero no es inmediato
        CRITICO: Evento que requiere atención inmediata
        EMERGENCIA: Evento que representa riesgo vital inmediato
    """
    ADVERTENCIA = "Advertencia"
    CRITICO = "Crítico"
    EMERGENCIA = "Emergencia"


class TipoAlerta(Enum):
    """
    Tipo de alerta según el signo vital afectado.

    Attributes:
        TEMPERATURA: Alerta por temperatura corporal anormal
        PRESION: Alerta por presión arterial anormal
        FRECUENCIA: Alerta por frecuencia cardíaca anormal
    """
    TEMPERATURA = "Temperatura"
    PRESION = "Presión Arterial"
    FRECUENCIA = "Frecuencia Cardíaca"


class EventoCritico:
    """
    Evento crítico inmutable para alertas médicas.

    Encapsula toda la información de un evento crítico detectado por el
    sistema de monitoreo, incluyendo tipo, paciente, valores y personal notificado.

    Attributes:
        _timestamp: Momento exacto del evento (inmutable)
        _tipo_alerta: Tipo de alerta (temperatura, presión, frecuencia)
        _paciente: Paciente que generó la alerta
        _valor_critico: Valor del signo vital que disparó la alerta
        _nivel_severidad: Nivel de severidad del evento
        _personal_notificado: Lista de personal médico notificado
    """

    def __init__(
            self,
            tipo_alerta: TipoAlerta,
            paciente: 'Paciente',
            valor_critico: Any,
            nivel_severidad: NivelSeveridad,
            personal_notificado: List[Any]
    ):
        """
        Crea un nuevo evento crítico.

        Args:
            tipo_alerta: Tipo de alerta (temperatura, presión, frecuencia)
            paciente: Paciente afectado
            valor_critico: Valor del signo vital que disparó la alerta
            nivel_severidad: Nivel de severidad del evento
            personal_notificado: Lista de personal médico notificado

        Note:
            El timestamp se asigna automáticamente al momento de crear el evento.
            El objeto es inmutable después de la creación.
        """
        self._timestamp: datetime = datetime.now()
        self._tipo_alerta: TipoAlerta = tipo_alerta
        self._paciente: 'Paciente' = paciente
        self._valor_critico: Any = valor_critico
        self._nivel_severidad: NivelSeveridad = nivel_severidad
        # Defensive copy de la lista
        self._personal_notificado: List[Any] = personal_notificado.copy()

    # === GETTERS (sin setters - objeto inmutable) ===

    def get_timestamp(self) -> datetime:
        """
        Obtiene el timestamp del evento.

        Returns:
            Momento exacto en que ocurrió el evento
        """
        return self._timestamp

    def get_tipo_alerta(self) -> TipoAlerta:
        """
        Obtiene el tipo de alerta.

        Returns:
            Tipo de alerta (temperatura, presión, frecuencia)
        """
        return self._tipo_alerta

    def get_paciente(self) -> 'Paciente':
        """
        Obtiene el paciente afectado.

        Returns:
            Paciente que generó la alerta
        """
        return self._paciente

    def get_valor_critico(self) -> Any:
        """
        Obtiene el valor crítico que disparó la alerta.

        Returns:
            Valor del signo vital (float, int, tuple, etc.)
        """
        return self._valor_critico

    def get_nivel_severidad(self) -> NivelSeveridad:
        """
        Obtiene el nivel de severidad.

        Returns:
            Nivel de severidad del evento
        """
        return self._nivel_severidad

    def get_personal_notificado(self) -> List[Any]:
        """
        Obtiene la lista de personal notificado.

        Returns:
            Copia de la lista de personal médico notificado (defensive copy)
        """
        return self._personal_notificado.copy()

    # === UTILIDADES ===

    def __str__(self) -> str:
        """
        Representación en string del evento crítico.

        Returns:
            String formateado con toda la información del evento
        """
        return (
            f"[{self._nivel_severidad.value}] {self._tipo_alerta.value}\n"
            f"Paciente: {self._paciente.get_nombre()} (DNI: {self._paciente.get_dni()})\n"
            f"Valor: {self._valor_critico}\n"
            f"Timestamp: {self._timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"Personal notificado: {len(self._personal_notificado)}"
        )

    def __repr__(self) -> str:
        """
        Representación técnica del evento.

        Returns:
            String con representación técnica
        """
        return (
            f"EventoCritico("
            f"tipo={self._tipo_alerta.value}, "
            f"paciente_dni={self._paciente.get_dni()}, "
            f"severidad={self._nivel_severidad.value})"
        )

# ==============================================================================
# ARCHIVO 63/100: observable.py
# Directorio: patrones/observer
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/observer/observable.py
# ==============================================================================

"""
Clase Observable genérica.

Implementa el patrón Observable para notificar cambios a múltiples observadores.
"""

from abc import ABC
from typing import Generic, TypeVar, List

from python_hospital.patrones.observer.observer import Observer

T = TypeVar('T')


class Observable(Generic[T], ABC):
    """Clase base para objetos observables tipo-seguros."""

    def __init__(self):
        """Inicializa un observable sin observadores."""
        self._observadores: List[Observer[T]] = []

    def agregar_observador(self, observador: Observer[T]) -> None:
        """
        Agrega un observador a la lista.

        Args:
            observador: Observador a agregar
        """
        if observador not in self._observadores:
            self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """
        Elimina un observador de la lista.

        Args:
            observador: Observador a eliminar
        """
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """
        Notifica a todos los observadores con el evento.

        Args:
            evento: Valor del evento a notificar (tipo T)
        """
        for observador in self._observadores:
            observador.actualizar(evento)

    def contar_observadores(self) -> int:
        """
        Retorna la cantidad de observadores suscritos.

        Returns:
            Número de observadores
        """
        return len(self._observadores)

# ==============================================================================
# ARCHIVO 64/100: observer.py
# Directorio: patrones/observer
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/observer/observer.py
# ==============================================================================

"""
Interfaz Observer genérica.

Define la interfaz para objetos que observan cambios en un Observable.
"""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar('T')


class Observer(Generic[T], ABC):
    """Interfaz para observadores tipo-seguros."""

    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """
        Método llamado cuando el Observable notifica un cambio.

        Args:
            evento: Valor del evento notificado (tipo T)
        """
        pass


################################################################################
# DIRECTORIO: patrones/singleton
################################################################################

# ==============================================================================
# ARCHIVO 65/100: __init__.py
# Directorio: patrones/singleton
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/singleton/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 66/100: registro_hospitalario.py
# Directorio: patrones/singleton
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/singleton/registro_hospitalario.py
# ==============================================================================

"""
Patrón Singleton: RegistroHospitalario

Este módulo implementa el patrón Singleton para garantizar una única instancia
del registro hospitalario central, compartida por todo el sistema.

Características:
- Thread-safe mediante Lock
- Double-checked locking para optimización
- Inicialización perezosa (lazy initialization)
- Punto único de acceso para todos los servicios
"""

from threading import Lock
from typing import Dict, TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.personal.enfermero import Enfermero
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.administracion.historia_clinica import HistoriaClinica


class RegistroHospitalario:
    """
    Registro hospitalario centralizado (Singleton).

    Garantiza una única instancia compartida por todo el sistema hospitalario,
    conteniendo pacientes, personal médico, salas e historias clínicas.

    Attributes:
        _instance: Instancia única del singleton
        _lock: Lock para garantizar thread-safety
        _pacientes: Diccionario de pacientes (DNI -> Paciente)
        _medicos: Diccionario de médicos (DNI -> Medico)
        _enfermeros: Diccionario de enfermeros (DNI -> Enfermero)
        _salas: Diccionario de salas (numero_sala -> Sala)
        _historias_clinicas: Diccionario de historias clínicas (DNI paciente -> HistoriaClinica)
    """

    _instance: Optional['RegistroHospitalario'] = None
    _lock: Lock = Lock()

    def __new__(cls) -> 'RegistroHospitalario':
        """
        Controla la creación de instancias usando patrón Singleton.

        Implementa double-checked locking para optimización thread-safe:
        1. Primera verificación sin lock (rápida)
        2. Adquirir lock solo si no existe instancia
        3. Segunda verificación dentro del lock (segura)

        Returns:
            La única instancia de RegistroHospitalario
        """
        if cls._instance is None:
            with cls._lock:  # Thread-safe: adquirir lock
                if cls._instance is None:  # Double-checked locking
                    cls._instance = super().__new__(cls)
                    cls._instance._inicializar()
        return cls._instance

    def _inicializar(self) -> None:
        """
        Inicializa las estructuras de datos del registro.

        Solo se ejecuta una vez, cuando se crea la instancia singleton.
        """
        self._pacientes: Dict[int, 'Paciente'] = {}
        self._medicos: Dict[int, 'Medico'] = {}
        self._enfermeros: Dict[int, 'Enfermero'] = {}
        self._salas: Dict[str, 'Sala'] = {}
        self._historias_clinicas: Dict[int, 'HistoriaClinica'] = {}

    @classmethod
    def get_instance(cls) -> 'RegistroHospitalario':
        """
        Método alternativo para obtener la instancia singleton.

        Returns:
            La única instancia de RegistroHospitalario
        """
        if cls._instance is None:
            cls()
        return cls._instance

    # === GESTIÓN DE PACIENTES ===

    def registrar_paciente(self, paciente: 'Paciente') -> None:
        """
        Registra un paciente en el sistema.

        Args:
            paciente: Paciente a registrar

        Raises:
            ValueError: Si ya existe un paciente con ese DNI
        """
        dni = paciente.get_dni()
        if dni in self._pacientes:
            raise ValueError(f"Ya existe un paciente registrado con DNI {dni}")
        self._pacientes[dni] = paciente

    def buscar_paciente(self, dni: int) -> Optional['Paciente']:
        """
        Busca un paciente por DNI.

        Args:
            dni: DNI del paciente

        Returns:
            Paciente encontrado o None si no existe
        """
        return self._pacientes.get(dni)

    def get_pacientes(self) -> Dict[int, 'Paciente']:
        """
        Obtiene todos los pacientes registrados.

        Returns:
            Copia del diccionario de pacientes (defensive copy)
        """
        return self._pacientes.copy()

    # === GESTIÓN DE MÉDICOS ===

    def registrar_medico(self, medico: 'Medico') -> None:
        """
        Registra un médico en el sistema.

        Args:
            medico: Médico a registrar

        Raises:
            ValueError: Si ya existe un médico con ese DNI
        """
        dni = medico.get_dni()
        if dni in self._medicos:
            raise ValueError(f"Ya existe un médico registrado con DNI {dni}")
        self._medicos[dni] = medico

    def buscar_medico(self, dni: int) -> Optional['Medico']:
        """
        Busca un médico por DNI.

        Args:
            dni: DNI del médico

        Returns:
            Médico encontrado o None si no existe
        """
        return self._medicos.get(dni)

    def get_medicos(self) -> Dict[int, 'Medico']:
        """
        Obtiene todos los médicos registrados.

        Returns:
            Copia del diccionario de médicos
        """
        return self._medicos.copy()

    # === GESTIÓN DE ENFERMEROS ===

    def registrar_enfermero(self, enfermero: 'Enfermero') -> None:
        """
        Registra un enfermero en el sistema.

        Args:
            enfermero: Enfermero a registrar

        Raises:
            ValueError: Si ya existe un enfermero con ese DNI
        """
        dni = enfermero.get_dni()
        if dni in self._enfermeros:
            raise ValueError(f"Ya existe un enfermero registrado con DNI {dni}")
        self._enfermeros[dni] = enfermero

    def buscar_enfermero(self, dni: int) -> Optional['Enfermero']:
        """
        Busca un enfermero por DNI.

        Args:
            dni: DNI del enfermero

        Returns:
            Enfermero encontrado o None si no existe
        """
        return self._enfermeros.get(dni)

    def get_enfermeros(self) -> Dict[int, 'Enfermero']:
        """
        Obtiene todos los enfermeros registrados.

        Returns:
            Copia del diccionario de enfermeros
        """
        return self._enfermeros.copy()

    # === GESTIÓN DE SALAS ===

    def registrar_sala(self, sala: 'Sala') -> None:
        """
        Registra una sala en el sistema.

        Args:
            sala: Sala a registrar

        Raises:
            ValueError: Si ya existe una sala con ese número
        """
        numero_sala = sala.get_numero()  # CORREGIDO: era get_numero_sala()
        if numero_sala in self._salas:
            raise ValueError(f"Ya existe una sala registrada con número {numero_sala}")
        self._salas[numero_sala] = sala

    def buscar_sala(self, numero_sala: str) -> Optional['Sala']:
        """
        Busca una sala por número.

        Args:
            numero_sala: Número de la sala

        Returns:
            Sala encontrada o None si no existe
        """
        return self._salas.get(numero_sala)

    def get_salas(self) -> Dict[str, 'Sala']:
        """
        Obtiene todas las salas registradas.

        Returns:
            Copia del diccionario de salas
        """
        return self._salas.copy()

    # === GESTIÓN DE HISTORIAS CLÍNICAS ===

    def registrar_historia_clinica(self, dni_paciente: int, historia: 'HistoriaClinica') -> None:
        """
        Registra una historia clínica.

        Args:
            dni_paciente: DNI del paciente
            historia: Historia clínica a registrar

        Raises:
            ValueError: Si ya existe una historia para ese paciente
        """
        if dni_paciente in self._historias_clinicas:
            raise ValueError(f"Ya existe una historia clínica para el paciente con DNI {dni_paciente}")
        self._historias_clinicas[dni_paciente] = historia

    def buscar_historia_clinica(self, dni_paciente: int) -> Optional['HistoriaClinica']:
        """
        Busca la historia clínica de un paciente.

        Args:
            dni_paciente: DNI del paciente

        Returns:
            Historia clínica encontrada o None si no existe
        """
        return self._historias_clinicas.get(dni_paciente)

    def get_historias_clinicas(self) -> Dict[int, 'HistoriaClinica']:
        """
        Obtiene todas las historias clínicas.

        Returns:
            Copia del diccionario de historias clínicas
        """
        return self._historias_clinicas.copy()

    # === UTILIDADES ===

    def limpiar_registro(self) -> None:
        """
        Limpia todos los datos del registro.

        ADVERTENCIA: Esta operación elimina todos los datos.
        Solo usar en testing o casos excepcionales.
        """
        self._pacientes.clear()
        self._medicos.clear()
        self._enfermeros.clear()
        self._salas.clear()
        self._historias_clinicas.clear()

    def __str__(self) -> str:
        """
        Representación en string del registro.

        Returns:
            Resumen del contenido del registro
        """
        return (
            f"RegistroHospitalario:\n"
            f"  - Pacientes: {len(self._pacientes)}\n"
            f"  - Médicos: {len(self._medicos)}\n"
            f"  - Enfermeros: {len(self._enfermeros)}\n"
            f"  - Salas: {len(self._salas)}\n"
            f"  - Historias clínicas: {len(self._historias_clinicas)}"
        )


################################################################################
# DIRECTORIO: patrones/strategy
################################################################################

# ==============================================================================
# ARCHIVO 67/100: __init__.py
# Directorio: patrones/strategy
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 68/100: tratamiento_ambulatorio.py
# Directorio: patrones/strategy
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/tratamiento_ambulatorio.py
# ==============================================================================

"""
Estrategia concreta: TratamientoAmbulatorio

Implementa el protocolo de tratamiento para pacientes ambulatorios
(consultas externas, sin internación).
"""

from typing import TYPE_CHECKING
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy

# Importar constantes sin causarlas de imports circulares
try:
    from constantes import (
        MIN_MEDICAMENTOS_AMBULATORIO,
        MAX_MEDICAMENTOS_AMBULATORIO
    )
except ImportError:
    # Valores por defecto si constantes.py no está disponible
    MIN_MEDICAMENTOS_AMBULATORIO = 1
    MAX_MEDICAMENTOS_AMBULATORIO = 2

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class TratamientoAmbulatorio(TratamientoStrategy):
    """
    Estrategia para tratamientos ambulatorios.

    Protocolo ambulatorio:
    - Medicamentos: 1-2 (tratamientos simples)
    - Seguimiento: Semanal en consultorio
    - Sin internación requerida
    - Paciente se autogestiona en domicilio

    Ejemplos de uso:
    - Tratamiento de hipertensión leve
    - Infecciones menores
    - Control de enfermedades crónicas estables
    """

    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento ambulatorio.

        Protocolo:
        1. Validar cantidad de medicamentos (1-2)
        2. Prescribir medicamentos para administración domiciliaria
        3. Indicar seguimiento semanal en consultorio

        Args:
            tratamiento: Tratamiento a aplicar

        Raises:
            ValueError: Si la cantidad de medicamentos está fuera del protocolo
        """
        print(f"\nIniciando tratamiento ambulatorio: {tratamiento.get_descripcion()}")
        print("=" * 70)
        print("Protocolo: Seguimiento semanal en consultorio")

        # Validar medicamentos
        if not self.validar_medicamentos(tratamiento):
            raise ValueError(
                f"Cantidad de medicamentos fuera de protocolo ambulatorio. "
                f"Se requieren entre {MIN_MEDICAMENTOS_AMBULATORIO} y "
                f"{MAX_MEDICAMENTOS_AMBULATORIO} medicamentos. "
                f"Cantidad actual: {len(tratamiento.get_medicamentos())}"
            )

        # Aplicar medicamentos
        medicamentos = tratamiento.get_medicamentos()
        if medicamentos:
            print("\nMedicamentos prescritos:")
            for medicamento in medicamentos:
                print(f"  - Prescribir: {medicamento.get_nombre_generico()}")
                print(f"    Presentación: {medicamento.get_presentacion().value}")
                print(f"    Administración: Domiciliaria según indicación médica")

        # Indicaciones
        print("\nIndicaciones para el paciente:")
        print("  - Tomar medicamentos según prescripción")
        print("  - Control semanal en consultorio")
        print("  - Consultar ante efectos adversos")
        print("=" * 70)

    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida que la cantidad de medicamentos esté dentro del protocolo ambulatorio.

        Protocolo: Entre 1 y 2 medicamentos

        Args:
            tratamiento: Tratamiento a validar

        Returns:
            True si la cantidad es válida (1-2), False si no
        """
        cantidad = len(tratamiento.get_medicamentos())
        return MIN_MEDICAMENTOS_AMBULATORIO <= cantidad <= MAX_MEDICAMENTOS_AMBULATORIO

    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Obtiene la frecuencia de seguimiento para tratamientos ambulatorios.

        Returns:
            "Semanal" - Control una vez por semana en consultorio
        """
        return "Semanal"

    def __str__(self) -> str:
        """
        Representación en string de la estrategia.

        Returns:
            Nombre de la estrategia
        """
        return "TratamientoAmbulatorio"

# ==============================================================================
# ARCHIVO 69/100: tratamiento_intensivo.py
# Directorio: patrones/strategy
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/tratamiento_intensivo.py
# ==============================================================================

"""
Estrategia concreta: TratamientoIntensivo

Implementa el protocolo de tratamiento para pacientes en UCI
(Unidad de Cuidados Intensivos).
"""

from typing import TYPE_CHECKING
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy

# Importar constantes
try:
    from constantes import (
        MIN_MEDICAMENTOS_UCI,
        MAX_MEDICAMENTOS_UCI
    )
except ImportError:
    # Valores por defecto
    MIN_MEDICAMENTOS_UCI = 5
    MAX_MEDICAMENTOS_UCI = 10

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class TratamientoIntensivo(TratamientoStrategy):
    """
    Estrategia para tratamientos intensivos en UCI.

    Protocolo intensivo:
    - Medicamentos: 5-10 (politerapia compleja)
    - Seguimiento: Continuo 24/7
    - Monitoreo: Signos vitales en tiempo real
    - Equipo: Multidisciplinario (médicos, enfermeros, especialistas)
    - Tecnología: Ventiladores, monitores, bombas de infusión
    - Ratio: 1 enfermero cada 2 pacientes

    Ejemplos de uso:
    - Insuficiencia respiratoria aguda
    - Shock séptico
    - Post-operatorio de cirugías mayores
    - Politraumatismos graves
    - Falla multiorgánica
    """

    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento intensivo.

        Protocolo:
        1. Validar cantidad de medicamentos (5-10)
        2. Infusión continua con bombas programables
        3. Monitoreo continuo de signos vitales
        4. Equipo multidisciplinario
        5. Evaluación constante y ajustes inmediatos

        Args:
            tratamiento: Tratamiento a aplicar

        Raises:
            ValueError: Si la cantidad de medicamentos está fuera del protocolo
        """
        print(f"\nIniciando tratamiento intensivo (UCI): {tratamiento.get_descripcion()}")
        print("=" * 70)
        print("Protocolo: Monitoreo continuo 24/7, equipo multidisciplinario")

        # Validar medicamentos
        if not self.validar_medicamentos(tratamiento):
            raise ValueError(
                f"Cantidad de medicamentos fuera de protocolo UCI. "
                f"Se requieren entre {MIN_MEDICAMENTOS_UCI} y "
                f"{MAX_MEDICAMENTOS_UCI} medicamentos. "
                f"Cantidad actual: {len(tratamiento.get_medicamentos())}"
            )

        # Aplicar medicamentos con bomba de infusión
        medicamentos = tratamiento.get_medicamentos()
        if medicamentos:
            print("\nMedicamentos - Infusión continua:")
            for i, medicamento in enumerate(medicamentos, 1):
                print(f"  {i}. {medicamento.get_nombre_generico()}")
                print(f"     Presentación: {medicamento.get_presentacion().value}")
                print(f"     Vía: Endovenosa con bomba de infusión")
                print(f"     Monitoreo: Cada 30 minutos")
                print(f"     Ajuste: Según respuesta clínica")

        # Protocolo UCI
        print("\nProtocolo UCI:")
        print("  - Activar monitoreo de signos vitales (temperatura, presión, FC)")
        print("  - Asignar enfermero dedicado (ratio 1:2)")
        print("  - Evaluación médica cada 2-4 horas")
        print("  - Laboratorios seriados según protocolo")
        print("  - Soporte ventilatorio si es necesario")
        print("  - Balance hídrico estricto")
        print("  - Equipo multidisciplinario disponible")
        print("  - Registro continuo en historia clínica")

        print("\n[SISTEMA] Sistemas de monitoreo automático activados")
        print("[SISTEMA] Alertas críticas configuradas")
        print("=" * 70)

    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida que la cantidad de medicamentos esté dentro del protocolo UCI.

        Protocolo: Entre 5 y 10 medicamentos (politerapia intensiva)

        Args:
            tratamiento: Tratamiento a validar

        Returns:
            True si la cantidad es válida (5-10), False si no
        """
        cantidad = len(tratamiento.get_medicamentos())
        return MIN_MEDICAMENTOS_UCI <= cantidad <= MAX_MEDICAMENTOS_UCI

    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Obtiene la frecuencia de seguimiento para tratamientos intensivos.

        Returns:
            "Continuo" - Monitoreo 24/7 con evaluaciones constantes
        """
        return "Continuo"

    def __str__(self) -> str:
        """
        Representación en string de la estrategia.

        Returns:
            Nombre de la estrategia
        """
        return "TratamientoIntensivo"

# ==============================================================================
# ARCHIVO 70/100: tratamiento_internacion.py
# Directorio: patrones/strategy
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/tratamiento_internacion.py
# ==============================================================================

"""
Estrategia concreta: TratamientoInternacion

Implementa el protocolo de tratamiento para pacientes internados
en salas de internación general.
"""

from typing import TYPE_CHECKING
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy

# Importar constantes
try:
    from constantes import (
        MIN_MEDICAMENTOS_INTERNACION,
        MAX_MEDICAMENTOS_INTERNACION
    )
except ImportError:
    # Valores por defecto
    MIN_MEDICAMENTOS_INTERNACION = 3
    MAX_MEDICAMENTOS_INTERNACION = 5

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class TratamientoInternacion(TratamientoStrategy):
    """
    Estrategia para tratamientos de internación general.

    Protocolo de internación:
    - Medicamentos: 3-5 (tratamientos complejos)
    - Seguimiento: Diario por equipo médico
    - Enfermería: 24 horas
    - Administración: Vía oral y/o endovenosa
    - Control estricto de evolución

    Ejemplos de uso:
    - Neumonía bilateral
    - Infecciones sistémicas
    - Descompensaciones de enfermedades crónicas
    - Post-operatorios complejos
    """

    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento de internación.

        Protocolo:
        1. Validar cantidad de medicamentos (3-5)
        2. Administrar medicamentos con horarios estrictos
        3. Monitoreo diario por equipo médico
        4. Enfermería 24 horas

        Args:
            tratamiento: Tratamiento a aplicar

        Raises:
            ValueError: Si la cantidad de medicamentos está fuera del protocolo
        """
        print(f"\nIniciando tratamiento de internación: {tratamiento.get_descripcion()}")
        print("=" * 70)
        print("Protocolo: Seguimiento diario, enfermería 24h")

        # Validar medicamentos
        if not self.validar_medicamentos(tratamiento):
            raise ValueError(
                f"Cantidad de medicamentos fuera de protocolo de internación. "
                f"Se requieren entre {MIN_MEDICAMENTOS_INTERNACION} y "
                f"{MAX_MEDICAMENTOS_INTERNACION} medicamentos. "
                f"Cantidad actual: {len(tratamiento.get_medicamentos())}"
            )

        # Aplicar medicamentos con horarios
        medicamentos = tratamiento.get_medicamentos()
        if medicamentos:
            print("\nMedicamentos a administrar:")
            for i, medicamento in enumerate(medicamentos, 1):
                print(f"  {i}. {medicamento.get_nombre_generico()}")
                print(f"     Presentación: {medicamento.get_presentacion().value}")
                print(f"     Vía: Endovenosa / Oral según indicación")
                print(f"     Horarios: Cada 8 horas")

        # Protocolo de seguimiento
        print("\nProtocolo de seguimiento:")
        print("  - Evaluación médica diaria")
        print("  - Control de signos vitales cada 6 horas")
        print("  - Registro de evolución en historia clínica")
        print("  - Enfermería disponible 24 horas")
        print("  - Ajuste de tratamiento según evolución")
        print("=" * 70)

    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida que la cantidad de medicamentos esté dentro del protocolo de internación.

        Protocolo: Entre 3 y 5 medicamentos

        Args:
            tratamiento: Tratamiento a validar

        Returns:
            True si la cantidad es válida (3-5), False si no
        """
        cantidad = len(tratamiento.get_medicamentos())
        return MIN_MEDICAMENTOS_INTERNACION <= cantidad <= MAX_MEDICAMENTOS_INTERNACION

    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Obtiene la frecuencia de seguimiento para tratamientos de internación.

        Returns:
            "Diario" - Evaluación diaria por equipo médico
        """
        return "Diario"

    def __str__(self) -> str:
        """
        Representación en string de la estrategia.

        Returns:
            Nombre de la estrategia
        """
        return "TratamientoInternacion"

# ==============================================================================
# ARCHIVO 71/100: tratamiento_strategy.py
# Directorio: patrones/strategy
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/strategy/tratamiento_strategy.py
# ==============================================================================

"""
Patrón Strategy: TratamientoStrategy

Este módulo define la interfaz Strategy para algoritmos de tratamiento intercambiables.
Permite implementar diferentes protocolos de atención según el tipo de paciente.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.tratamiento import Tratamiento


class TratamientoStrategy(ABC):
    """
    Interfaz Strategy para algoritmos de tratamiento.

    Define el contrato que deben cumplir todas las estrategias concretas
    de tratamiento (Ambulatorio, Internación, Intensivo).

    Cada estrategia implementa:
    - Aplicación del tratamiento según protocolo específico
    - Validación de medicamentos según cantidades permitidas
    - Frecuencia de seguimiento requerida
    """

    @abstractmethod
    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento según la estrategia específica.

        Este método encapsula el algoritmo de aplicación del tratamiento,
        incluyendo validaciones, indicaciones y protocolos específicos.

        Args:
            tratamiento: Tratamiento a aplicar

        Raises:
            ValueError: Si el tratamiento no cumple con el protocolo
        """
        pass

    @abstractmethod
    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida la cantidad de medicamentos según protocolo.

        Cada tipo de tratamiento tiene límites específicos:
        - Ambulatorio: 1-2 medicamentos
        - Internación: 3-5 medicamentos
        - Intensivo: 5-10 medicamentos

        Args:
            tratamiento: Tratamiento a validar

        Returns:
            True si la cantidad de medicamentos es válida, False si no
        """
        pass

    @abstractmethod
    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Retorna la frecuencia de seguimiento requerida.

        Define con qué frecuencia debe evaluarse el paciente:
        - Ambulatorio: "Semanal"
        - Internación: "Diario"
        - Intensivo: "Continuo"

        Returns:
            Descripción de la frecuencia de seguimiento
        """
        pass


################################################################################
# DIRECTORIO: servicios
################################################################################

# ==============================================================================
# ARCHIVO 72/100: __init__.py
# Directorio: servicios
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: servicios/administreacion
################################################################################

# ==============================================================================
# ARCHIVO 73/100: __init__.py
# Directorio: servicios/administreacion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/administreacion/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 74/100: facturacion_service.py
# Directorio: servicios/administreacion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/administreacion/facturacion_service.py
# ==============================================================================

"""
Servicio de facturación de servicios médicos.

Proporciona operaciones para generar facturas.
"""

from typing import TYPE_CHECKING
from datetime import date

from python_hospital.entidades.administracion.facturacion import Facturacion
from constantes import (
    TARIFA_CONSULTA_AMBULATORIA,
    TARIFA_INTERNACION_GENERAL,
    TARIFA_UCI
)

if TYPE_CHECKING:
    from python_hospital.entidades.pacientes.paciente import Paciente
    from python_hospital.entidades.atencion.consulta import Consulta
    from python_hospital.entidades.atencion.internacion import Internacion


class FacturacionService:
    """Servicio para facturación de servicios médicos."""

    def generar_factura_consulta(
            self,
            consulta: 'Consulta',
            paciente: 'Paciente'
    ) -> Facturacion:
        """
        Genera una factura por consulta médica.

        Args:
            consulta: Consulta realizada
            paciente: Paciente

        Returns:
            Factura generada
        """
        factura = Facturacion(
            paciente=paciente,
            fecha_emision=date.today()
        )

        # Agregar consulta
        factura.agregar_item(
            f"Consulta médica - {consulta.get_medico().get_especialidad()}",
            TARIFA_CONSULTA_AMBULATORIA
        )

        # Aplicar obra social si corresponde
        if paciente.tiene_obra_social():
            factura.aplicar_cobertura_obra_social(paciente.get_obra_social())

        print(f"[OK] Factura {factura.get_numero_factura()} generada")
        return factura

    def generar_factura_internacion(
            self,
            internacion: 'Internacion',
            paciente: 'Paciente'
    ) -> Facturacion:
        """
        Genera una factura por internación.

        Args:
            internacion: Internación realizada
            paciente: Paciente

        Returns:
            Factura generada
        """
        factura = Facturacion(
            paciente=paciente,
            fecha_emision=date.today()
        )

        # Calcular días de internación
        dias = internacion.calcular_dias_internacion()

        # Determinar tarifa (UCI o general)
        # Verificar si es paciente UCI
        from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI
        if isinstance(paciente, PacienteUCI):
            tarifa = TARIFA_UCI
            descripcion = f"Internación UCI - {dias} día(s)"
        else:
            tarifa = TARIFA_INTERNACION_GENERAL
            descripcion = f"Internación general - {dias} día(s)"

        # Agregar internación
        factura.agregar_item(descripcion, tarifa * dias)

        # Aplicar obra social si corresponde
        if paciente.tiene_obra_social():
            factura.aplicar_cobertura_obra_social(paciente.get_obra_social())

        print(f"[OK] Factura {factura.get_numero_factura()} generada")
        return factura

    def calcular_total_con_cobertura(
            self,
            monto_base: float,
            paciente: 'Paciente'
    ) -> dict:
        """
        Calcula el total considerando cobertura de obra social.

        Args:
            monto_base: Monto base del servicio
            paciente: Paciente

        Returns:
            Diccionario con detalle del cálculo
        """
        if not paciente.tiene_obra_social():
            return {
                'monto_base': monto_base,
                'descuento': 0.0,
                'total': monto_base
            }

        obra_social = paciente.get_obra_social()
        porcentaje = obra_social.get_porcentaje_cobertura()
        descuento = monto_base * (porcentaje / 100)
        total = monto_base - descuento

        return {
            'monto_base': monto_base,
            'descuento': descuento,
            'porcentaje_cobertura': porcentaje,
            'total': total
        }


# ==============================================================================
# ARCHIVO 75/100: persistencia_service.py
# Directorio: servicios/administreacion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/administreacion/persistencia_service.py
# ==============================================================================

"""
Servicio de persistencia de datos.

Proporciona operaciones para guardar y recuperar datos del sistema.
"""

import pickle
import os
from typing import Optional

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario
from python_hospital.excepciones.persistencia_exception import (
    PersistenciaException,
    ArchivoNoEncontradoException,
    ArchivoCorruptoException,
    ErrorEscrituraException,
    TipoOperacionPersistencia
)
from constantes import DIRECTORIO_DATA, NOMBRE_ARCHIVO_REGISTRO


class PersistenciaService:
    """Servicio para persistencia de datos."""

    @staticmethod
    def _obtener_ruta_archivo() -> str:
        """
        Obtiene la ruta completa del archivo de datos.

        Returns:
            Ruta del archivo
        """
        return os.path.join(DIRECTORIO_DATA, NOMBRE_ARCHIVO_REGISTRO)

    @staticmethod
    def _crear_directorio() -> None:
        """Crea el directorio de datos si no existe."""
        if not os.path.exists(DIRECTORIO_DATA):
            os.makedirs(DIRECTORIO_DATA)
            print(f"[OK] Directorio {DIRECTORIO_DATA}/ creado")

    @staticmethod
    def persistir_registro(registro: RegistroHospitalario) -> None:
        """
        Guarda el registro hospitalario en disco.

        Args:
            registro: Registro hospitalario a guardar

        Raises:
            ErrorEscrituraException: Si ocurre un error al guardar
        """
        try:
            # Crear directorio si no existe
            PersistenciaService._crear_directorio()

            # Obtener ruta del archivo
            ruta = PersistenciaService._obtener_ruta_archivo()

            # Serializar y guardar
            with open(ruta, 'wb') as archivo:
                pickle.dump(registro, archivo)

            print(f"[OK] Registro hospitalario guardado en {ruta}")

        except IOError as e:
            raise ErrorEscrituraException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                motivo="Error de escritura en disco",
                causa=e
            )
        except Exception as e:
            raise ErrorEscrituraException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                motivo=str(e),
                causa=e
            )

    @staticmethod
    def leer_registro() -> Optional[RegistroHospitalario]:
        """
        Lee el registro hospitalario desde disco.

        Returns:
            Registro hospitalario recuperado o None si no existe

        Raises:
            ArchivoNoEncontradoException: Si no existe el archivo
            ArchivoCorruptoException: Si el archivo está corrupto
        """
        ruta = PersistenciaService._obtener_ruta_archivo()

        # Verificar que existe el archivo
        if not os.path.exists(ruta):
            raise ArchivoNoEncontradoException(NOMBRE_ARCHIVO_REGISTRO)

        try:
            # Deserializar
            with open(ruta, 'rb') as archivo:
                registro = pickle.load(archivo)

            print(f"[OK] Registro hospitalario cargado desde {ruta}")
            return registro

        except pickle.UnpicklingError as e:
            raise ArchivoCorruptoException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                causa=e
            )
        except Exception as e:
            raise PersistenciaException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                tipo_operacion=TipoOperacionPersistencia.LEER,
                mensaje_usuario="Error al leer el archivo de datos",
                mensaje_tecnico=str(e),
                causa=e
            )

    @staticmethod
    def existe_registro() -> bool:
        """
        Verifica si existe un archivo de registro guardado.

        Returns:
            True si existe el archivo, False si no
        """
        ruta = PersistenciaService._obtener_ruta_archivo()
        return os.path.exists(ruta)

    @staticmethod
    def eliminar_registro() -> None:
        """
        Elimina el archivo de registro guardado.

        Raises:
            ArchivoNoEncontradoException: Si no existe el archivo
        """
        ruta = PersistenciaService._obtener_ruta_archivo()

        if not os.path.exists(ruta):
            raise ArchivoNoEncontradoException(NOMBRE_ARCHIVO_REGISTRO)

        try:
            os.remove(ruta)
            print(f"[OK] Archivo {ruta} eliminado")
        except Exception as e:
            raise PersistenciaException(
                nombre_archivo=NOMBRE_ARCHIVO_REGISTRO,
                tipo_operacion=TipoOperacionPersistencia.ELIMINAR,
                mensaje_usuario="No se pudo eliminar el archivo",
                mensaje_tecnico=str(e),
                causa=e
            )

    @staticmethod
    def crear_backup(nombre_backup: str = None) -> None:
        """
        Crea una copia de seguridad del registro.

        Args:
            nombre_backup: Nombre del archivo de backup (opcional)

        Raises:
            ArchivoNoEncontradoException: Si no existe el registro
        """
        import shutil
        from datetime import datetime

        ruta_original = PersistenciaService._obtener_ruta_archivo()

        if not os.path.exists(ruta_original):
            raise ArchivoNoEncontradoException(NOMBRE_ARCHIVO_REGISTRO)

        # Generar nombre del backup
        if nombre_backup is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_backup = f"registro_backup_{timestamp}.dat"

        ruta_backup = os.path.join(DIRECTORIO_DATA, nombre_backup)

        try:
            shutil.copy2(ruta_original, ruta_backup)
            print(f" Backup creado: {ruta_backup}")
        except Exception as e:
            raise ErrorEscrituraException(
                nombre_archivo=nombre_backup,
                motivo="Error al crear backup",
                causa=e
            )

# ==============================================================================
# ARCHIVO 76/100: registro_service.py
# Directorio: servicios/administreacion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/administreacion/registro_service.py
# ==============================================================================

"""
Servicio de gestión del registro hospitalario.

Proporciona operaciones de alto nivel sobre el registro singleton.
"""

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario


class RegistroService:
    """Servicio para operaciones del registro hospitalario."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registro = RegistroHospitalario.get_instance()

    def obtener_estadisticas(self) -> dict:
        """
        Obtiene estadísticas generales del hospital.

        Returns:
            Diccionario con estadísticas
        """
        return {
            'pacientes_totales': len(self._registro.get_pacientes()),
            'medicos_totales': len(self._registro.get_medicos()),
            'enfermeros_totales': len(self._registro.get_enfermeros()),
            'salas_totales': len(self._registro.get_salas()),
            'historias_clinicas': len(self._registro.get_historias_clinicas())
        }

    def mostrar_resumen(self) -> None:
        """Muestra un resumen del estado del hospital."""
        stats = self.obtener_estadisticas()

        print("=" * 70)
        print("RESUMEN DEL SISTEMA HOSPITALARIO")
        print("=" * 70)
        print(f"Pacientes registrados:     {stats['pacientes_totales']}")
        print(f"Médicos registrados:       {stats['medicos_totales']}")
        print(f"Enfermeros registrados:    {stats['enfermeros_totales']}")
        print(f"Salas registradas:         {stats['salas_totales']}")
        print(f"Historias clínicas:        {stats['historias_clinicas']}")
        print("=" * 70)

    def limpiar_sistema(self) -> None:
        """
        Limpia todos los datos del sistema.

        ADVERTENCIA: Esta operación elimina todos los datos.
        """
        confirmacion = input("¿Está seguro de limpiar todos los datos? (si/no): ")
        if confirmacion.lower() == 'si':
            self._registro.limpiar_registro()
            print("[OK] Sistema limpiado correctamente")
        else:
            print("Operación cancelada")


################################################################################
# DIRECTORIO: servicios/atencion
################################################################################

# ==============================================================================
# ARCHIVO 77/100: __init__.py
# Directorio: servicios/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/atencion/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 78/100: consulta_service.py
# Directorio: servicios/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/atencion/consulta_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 79/100: internacion_service.py
# Directorio: servicios/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/atencion/internacion_service.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 80/100: tratamiento_service.py
# Directorio: servicios/atencion
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/atencion/tratamiento_service.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: servicios/farmacia
################################################################################

# ==============================================================================
# ARCHIVO 81/100: __init__.py
# Directorio: servicios/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/farmacia/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 82/100: administracion_service.py
# Directorio: servicios/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/farmacia/administracion_service.py
# ==============================================================================

"""
Servicio de administración/dispensación de medicamentos.

Proporciona operaciones para dispensar medicamentos con recetas.
"""

from typing import TYPE_CHECKING

from python_hospital.entidades.farmacia.administracion import Administracion
from python_hospital.excepciones.medicamento_agotado_exception import MedicamentoAgotadoException

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.receta_medica import RecetaMedica


class AdministracionService:
    """Servicio para dispensación de medicamentos."""

    def __init__(self, stock_service):
        """
        Inicializa el servicio.

        Args:
            stock_service: Servicio de stock
        """
        self._stock_service = stock_service

    def dispensar_receta(
            self,
            receta: 'RecetaMedica',
            farmaceutico: str
    ) -> Administracion:
        """
        Dispensa medicamentos de una receta.

        Args:
            receta: Receta médica a dispensar
            farmaceutico: Nombre del farmacéutico

        Returns:
            Administración/dispensación realizada

        Raises:
            ValueError: Si la receta no está vigente
            MedicamentoAgotadoException: Si no hay stock suficiente
        """
        # Validar receta vigente
        if not receta.esta_vigente():
            raise ValueError("La receta no está vigente o ya fue dispensada")

        # Crear administración
        administracion = Administracion(
            receta=receta,
            farmaceutico=farmaceutico
        )

        # Dispensar cada medicamento
        for medicamento, dosis, duracion in receta.get_medicamentos():
            # Verificar stock (asumimos 1 unidad por medicamento)
            cantidad_necesaria = 1
            stock_actual = self._stock_service.obtener_stock(medicamento)

            if stock_actual < cantidad_necesaria:
                raise MedicamentoAgotadoException(
                    medicamento=medicamento,
                    stock_actual=stock_actual,
                    cantidad_solicitada=cantidad_necesaria
                )

            # Dispensar
            self._stock_service.registrar_salida(medicamento, cantidad_necesaria)
            administracion.agregar_medicamento_dispensado(medicamento, cantidad_necesaria)

        # Marcar receta como dispensada
        receta.marcar_como_dispensada()

        print(f"[OK] Receta {receta.get_numero_receta()} dispensada correctamente")

        return administracion

    def validar_receta(self, receta: 'RecetaMedica') -> bool:
        """
        Valida una receta médica.

        Args:
            receta: Receta a validar

        Returns:
            True si la receta es válida
        """
        # Verificar vigencia
        if not receta.esta_vigente():
            return False

        # Verificar matrícula del médico
        medico = receta.get_medico()
        if not medico.puede_atender():
            return False

        return True

# ==============================================================================
# ARCHIVO 83/100: medicamento_service.py
# Directorio: servicios/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/farmacia/medicamento_service.py
# ==============================================================================

"""
Servicio de gestión de medicamentos.

Proporciona operaciones para gestionar el catálogo de medicamentos.
"""

from typing import List, Dict, TYPE_CHECKING

from python_hospital.entidades.farmacia.medicamento import Medicamento

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.tipo_medicamento import TipoMedicamento
    from python_hospital.entidades.farmacia.presentacion import Presentacion


class MedicamentoService:
    """Servicio para gestión de medicamentos."""

    def __init__(self):
        """Inicializa el servicio."""
        self._catalogo: Dict[str, Medicamento] = {}

    def registrar_medicamento(
            self,
            codigo: str,
            nombre_generico: str,
            nombre_comercial: str,
            tipo: 'TipoMedicamento',
            presentacion: 'Presentacion',
            concentracion: str,
            requiere_receta: bool = True
    ) -> Medicamento:
        """
        Registra un medicamento en el catálogo.

        Args:
            codigo: Código único del medicamento
            nombre_generico: Nombre genérico (DCI)
            nombre_comercial: Nombre comercial
            tipo: Tipo de medicamento
            presentacion: Presentación farmacéutica
            concentracion: Concentración/dosis
            requiere_receta: Si requiere receta médica

        Returns:
            Medicamento registrado

        Raises:
            ValueError: Si el código ya existe
        """
        if codigo in self._catalogo:
            raise ValueError(f"Ya existe un medicamento con código {codigo}")

        medicamento = Medicamento(
            codigo=codigo,
            nombre_generico=nombre_generico,
            nombre_comercial=nombre_comercial,
            tipo=tipo,
            presentacion=presentacion,
            concentracion=concentracion,
            requiere_receta=requiere_receta
        )

        self._catalogo[codigo] = medicamento
        return medicamento

    def buscar_medicamento(self, codigo: str) -> Medicamento:
        """
        Busca un medicamento por código.

        Args:
            codigo: Código del medicamento

        Returns:
            Medicamento encontrado

        Raises:
            ValueError: Si no existe el medicamento
        """
        medicamento = self._catalogo.get(codigo)
        if medicamento is None:
            raise ValueError(f"No existe medicamento con código {codigo}")
        return medicamento

    def listar_medicamentos(self) -> List[Medicamento]:
        """
        Lista todos los medicamentos del catálogo.

        Returns:
            Lista de medicamentos
        """
        return list(self._catalogo.values())

    def buscar_por_nombre(self, nombre: str) -> List[Medicamento]:
        """
        Busca medicamentos por nombre (genérico o comercial).

        Args:
            nombre: Nombre a buscar (parcial)

        Returns:
            Lista de medicamentos que coinciden
        """
        nombre_lower = nombre.lower()
        resultado = []

        for medicamento in self._catalogo.values():
            if (nombre_lower in medicamento.get_nombre_generico().lower() or
                    nombre_lower in medicamento.get_nombre_comercial().lower()):
                resultado.append(medicamento)

        return resultado


# ==============================================================================
# ARCHIVO 84/100: stock_service.py
# Directorio: servicios/farmacia
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/farmacia/stock_service.py
# ==============================================================================

"""
Servicio de gestión de stock de farmacia.

Proporciona operaciones para controlar inventario y vencimientos.
"""

from typing import List, Dict, TYPE_CHECKING
from datetime import date, timedelta

from python_hospital.entidades.farmacia.stock_farmacia import StockFarmacia
from constantes import DIAS_ALERTA_VENCIMIENTO

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class StockService:
    """Servicio para gestión de stock de medicamentos."""

    def __init__(self):
        """Inicializa el servicio."""
        self._stocks: Dict[str, StockFarmacia] = {}

    def registrar_ingreso(
            self,
            medicamento: 'Medicamento',
            cantidad: int,
            lote: str,
            fecha_vencimiento: date,
            stock_minimo: int = 10,
            stock_maximo: int = 1000
    ) -> StockFarmacia:
        """
        Registra un ingreso de stock.

        Args:
            medicamento: Medicamento
            cantidad: Cantidad a ingresar
            lote: Número de lote
            fecha_vencimiento: Fecha de vencimiento
            stock_minimo: Stock mínimo
            stock_maximo: Stock máximo

        Returns:
            Stock registrado
        """
        codigo = medicamento.get_codigo()

        # Si ya existe, aumentar stock
        if codigo in self._stocks:
            stock = self._stocks[codigo]
            stock.aumentar_stock(cantidad)
            print(f"[OK] Stock actualizado: {medicamento.get_nombre_generico()} (+{cantidad})")
        else:
            # Crear nuevo registro
            stock = StockFarmacia(
                medicamento=medicamento,
                cantidad_disponible=cantidad,
                lote=lote,
                fecha_vencimiento=fecha_vencimiento,
                stock_minimo=stock_minimo,
                stock_maximo=stock_maximo
            )
            self._stocks[codigo] = stock
            print(f"[OK] Stock registrado: {medicamento.get_nombre_generico()} ({cantidad} unidades)")

        # Verificar alertas
        self._verificar_alertas(stock)

        return stock

    def registrar_salida(
            self,
            medicamento: 'Medicamento',
            cantidad: int
    ) -> None:
        """
        Registra una salida de stock (dispensación).

        Args:
            medicamento: Medicamento
            cantidad: Cantidad a disminuir

        Raises:
            ValueError: Si no hay stock o es insuficiente
        """
        codigo = medicamento.get_codigo()

        if codigo not in self._stocks:
            raise ValueError(f"No hay stock registrado de {medicamento.get_nombre_generico()}")

        stock = self._stocks[codigo]
        stock.disminuir_stock(cantidad)

        print(f"[OK] Stock actualizado: {medicamento.get_nombre_generico()} (-{cantidad})")

        # Verificar alertas
        self._verificar_alertas(stock)

    def verificar_stock_bajo(self, medicamento: 'Medicamento') -> bool:
        """
        Verifica si un medicamento tiene stock bajo.

        Args:
            medicamento: Medicamento a verificar

        Returns:
            True si el stock está bajo el mínimo
        """
        codigo = medicamento.get_codigo()
        if codigo not in self._stocks:
            return True

        stock = self._stocks[codigo]
        return stock.esta_bajo_minimo()

    def obtener_stock(self, medicamento: 'Medicamento') -> int:
        """
        Obtiene la cantidad disponible de un medicamento.

        Args:
            medicamento: Medicamento

        Returns:
            Cantidad disponible
        """
        codigo = medicamento.get_codigo()
        if codigo not in self._stocks:
            return 0

        return self._stocks[codigo].get_cantidad_disponible()

    def obtener_proximos_vencer(self, dias: int = DIAS_ALERTA_VENCIMIENTO) -> List[StockFarmacia]:
        """
        Obtiene medicamentos próximos a vencer.

        Args:
            dias: Días de anticipación (default 30)

        Returns:
            Lista de stocks próximos a vencer
        """
        resultado = []
        fecha_limite = date.today() + timedelta(days=dias)

        for stock in self._stocks.values():
            if stock.get_fecha_vencimiento() <= fecha_limite:
                resultado.append(stock)

        return resultado

    def _verificar_alertas(self, stock: StockFarmacia) -> None:
        """
        Verifica y muestra alertas de stock.

        Args:
            stock: Stock a verificar
        """
        if stock.esta_bajo_minimo():
            print(f" ALERTA: Stock bajo de {stock.get_medicamento().get_nombre_generico()}")
            print(f"   Cantidad: {stock.get_cantidad_disponible()} (mínimo: {stock.get_stock_minimo()})")

        if stock.esta_vencido():
            print(f" ALERTA: Medicamento vencido: {stock.get_medicamento().get_nombre_generico()}")
            print(f"   Vencimiento: {stock.get_fecha_vencimiento()}")
        elif stock.dias_para_vencimiento() <= DIAS_ALERTA_VENCIMIENTO:
            print(f" ALERTA: Próximo a vencer: {stock.get_medicamento().get_nombre_generico()}")
            print(f"   Días restantes: {stock.dias_para_vencimiento()}")


################################################################################
# DIRECTORIO: servicios/infraestructura
################################################################################

# ==============================================================================
# ARCHIVO 85/100: __init__.py
# Directorio: servicios/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/infraestructura/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 86/100: cama_service.py
# Directorio: servicios/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/infraestructura/cama_service.py
# ==============================================================================

"""
Servicio de gestión de camas hospitalarias.

Proporciona operaciones para gestionar camas del hospital.
"""

from typing import List, TYPE_CHECKING

from python_hospital.entidades.infraestructura.cama import Cama
from python_hospital.excepciones.cama_no_disponible_exception import CamaNoDisponibleException

if TYPE_CHECKING:
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado


class CamaService:
    """Servicio para gestión de camas."""

    def registrar_cama(
            self,
            numero_cama: str,
            sala: 'Sala'
    ) -> Cama:
        """
        Registra una nueva cama.

        Args:
            numero_cama: Número único de cama
            sala: Sala donde está ubicada

        Returns:
            Cama registrada
        """
        cama = Cama(
            numero=numero_cama,
            sala=sala
        )

        # Agregar cama a la sala
        sala.agregar_cama(cama)

        print(f"[OK] Cama {numero_cama} registrada en sala {sala.get_numero()}")

        return cama

    def asignar_paciente(
            self,
            cama: Cama,
            paciente: 'PacienteInternado'
    ) -> None:
        """
        Asigna un paciente a una cama.

        Args:
            cama: Cama a asignar
            paciente: Paciente a asignar

        Raises:
            CamaNoDisponibleException: Si la cama no está disponible
        """
        if not cama.esta_disponible():
            raise CamaNoDisponibleException(cama, cama.get_estado())

        cama.asignar_paciente(paciente)
        print(f"[OK] Paciente {paciente.get_nombre()} asignado a cama {cama.get_numero()}")

    def liberar_cama(self, cama: Cama) -> None:
        """
        Libera una cama ocupada.

        Args:
            cama: Cama a liberar

        Raises:
            ValueError: Si la cama no está ocupada
        """
        cama.liberar()
        print(f"[OK] Cama {cama.get_numero()} liberada - Estado: Limpieza")

    def marcar_disponible(self, cama: Cama) -> None:
        """
        Marca una cama como disponible después de limpieza.

        Args:
            cama: Cama

        Raises:
            ValueError: Si no está en estado limpieza
        """
        cama.marcar_como_disponible()
        print(f"[OK] Cama {cama.get_numero()} disponible")

    def poner_en_mantenimiento(self, cama: Cama) -> None:
        """
        Pone una cama en mantenimiento.

        Args:
            cama: Cama

        Raises:
            ValueError: Si la cama está ocupada
        """
        cama.poner_en_mantenimiento()
        print(f"[OK] Cama {cama.get_numero()} en mantenimiento")

    def finalizar_mantenimiento(self, cama: Cama) -> None:
        """
        Finaliza el mantenimiento de una cama.

        Args:
            cama: Cama
        """
        cama.finalizar_mantenimiento()
        print(f"[OK] Cama {cama.get_numero()} disponible (mantenimiento finalizado)")

    def buscar_disponibles_en_sala(self, sala: 'Sala') -> List[Cama]:
        """
        Busca camas disponibles en una sala.

        Args:
            sala: Sala

        Returns:
            Lista de camas disponibles
        """
        camas = sala.get_camas()

# ==============================================================================
# ARCHIVO 87/100: equipamiento_service.py
# Directorio: servicios/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/infraestructura/equipamiento_service.py
# ==============================================================================

"""
Servicio de gestión de equipamiento médico.

Proporciona operaciones para gestionar equipamiento del hospital.
"""

from typing import List, Dict
from datetime import date, timedelta

from python_hospital.entidades.infraestructura.equipamiento_medico import EquipamientoMedico


class EquipamientoService:
    """Servicio para gestión de equipamiento médico."""

    def __init__(self):
        """Inicializa el servicio."""
        self._equipos: Dict[str, EquipamientoMedico] = {}

    def registrar_equipamiento(
            self,
            codigo: str,
            nombre: str,
            tipo: str,
            marca: str,
            modelo: str,
            numero_serie: str
    ) -> EquipamientoMedico:
        """
        Registra un nuevo equipamiento médico.

        Args:
            codigo: Código de inventario único
            nombre: Nombre del equipo
            tipo: Tipo de equipamiento
            marca: Marca del fabricante
            modelo: Modelo del equipo
            numero_serie: Número de serie

        Returns:
            Equipamiento registrado

        Raises:
            ValueError: Si el código ya existe
        """
        if codigo in self._equipos:
            raise ValueError(f"Ya existe equipamiento con código {codigo}")

        equipo = EquipamientoMedico(
            codigo=codigo,
            nombre=nombre,
            tipo=tipo,
            marca=marca,
            modelo=modelo,
            numero_serie=numero_serie
        )

        self._equipos[codigo] = equipo
        print(f"[OK] Equipamiento {codigo} registrado: {nombre}")

        return equipo

    def buscar_equipamiento(self, codigo: str) -> EquipamientoMedico:
        """
        Busca equipamiento por código.

        Args:
            codigo: Código de inventario

        Returns:
            Equipamiento encontrado

        Raises:
            ValueError: Si no existe el equipamiento
        """
        equipo = self._equipos.get(codigo)
        if equipo is None:
            raise ValueError(f"No existe equipamiento con código {codigo}")
        return equipo

    def listar_equipamiento(self) -> List[EquipamientoMedico]:
        """
        Lista todo el equipamiento registrado.

        Returns:
            Lista de equipamiento
        """
        return list(self._equipos.values())

    def registrar_mantenimiento(
            self,
            equipo: EquipamientoMedico,
            tipo_mantenimiento: str,
            fecha: date,
            proximo_mantenimiento: date
    ) -> None:
        """
        Registra un mantenimiento realizado.

        Args:
            equipo: Equipamiento
            tipo_mantenimiento: Tipo de mantenimiento realizado
            fecha: Fecha del mantenimiento
            proximo_mantenimiento: Fecha del próximo mantenimiento
        """
        equipo.finalizar_mantenimiento(proximo_mantenimiento)
        print(f"[OK] Mantenimiento {tipo_mantenimiento} registrado para {equipo.get_codigo()}")
        print(f"  Próximo mantenimiento: {proximo_mantenimiento}")

    def obtener_proximos_mantenimiento(self, dias: int = 15) -> List[EquipamientoMedico]:
        """
        Obtiene equipos con mantenimiento próximo.

        Args:
            dias: Días de anticipación

        Returns:
            Lista de equipos que requieren mantenimiento próximamente
        """
        resultado = []
        fecha_limite = date.today() + timedelta(days=dias)

        for equipo in self._equipos.values():
            fecha_proximo = equipo.get_fecha_proximo_mantenimiento()
            if fecha_proximo and fecha_proximo <= fecha_limite:
                resultado.append(equipo)

        return resultado

    def asignar_ubicacion(self, equipo: EquipamientoMedico, ubicacion: str) -> None:
        """
        Asigna una ubicación al equipamiento.

        Args:
            equipo: Equipamiento
            ubicacion: Ubicación (sala, UCI, etc.)
        """
        equipo.set_ubicacion(ubicacion)
        print(f"[OK] Equipamiento {equipo.get_codigo()} asignado a {ubicacion}")


# ==============================================================================
# ARCHIVO 88/100: sala_service.py
# Directorio: servicios/infraestructura
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/infraestructura/sala_service.py
# ==============================================================================

"""
Servicio de gestión de salas hospitalarias.

Proporciona operaciones para gestionar salas del hospital.
"""

from typing import List, TYPE_CHECKING

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario
from python_hospital.entidades.infraestructura.sala import Sala

if TYPE_CHECKING:
    from python_hospital.entidades.infraestructura.tipo_sala import TipoSala


class SalaService:
    """Servicio para gestión de salas."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registro = RegistroHospitalario.get_instance()

    def registrar_sala(
            self,
            numero_sala: str,
            nombre: str,
            tipo: 'TipoSala',
            piso: int,
            capacidad: int
    ) -> Sala:
        """
        Registra una nueva sala.

        Args:
            numero_sala: Número único de sala
            nombre: Nombre/descripción
            tipo: Tipo de sala
            piso: Piso donde está ubicada
            capacidad: Capacidad de camas

        Returns:
            Sala registrada

        Raises:
            ValueError: Si ya existe una sala con ese número
        """
        sala = Sala(
            numero=numero_sala,
            nombre=nombre,
            tipo=tipo,
            piso=piso,
            capacidad=capacidad
        )

        self._registro.registrar_sala(sala)
        print(f"[OK] Sala {numero_sala} registrada - Capacidad: {capacidad} camas")

        return sala

    def buscar_sala(self, numero_sala: str) -> Sala:
        """
        Busca una sala por número.

        Args:
            numero_sala: Número de sala

        Returns:
            Sala encontrada

        Raises:
            ValueError: Si no existe la sala
        """
        sala = self._registro.buscar_sala(numero_sala)
        if sala is None:
            raise ValueError(f"No existe sala con número {numero_sala}")
        return sala

    def listar_salas(self) -> List[Sala]:
        """
        Lista todas las salas registradas.

        Returns:
            Lista de salas
        """
        return list(self._registro.get_salas().values())

    def listar_por_tipo(self, tipo: 'TipoSala') -> List[Sala]:
        """
        Lista salas por tipo.

        Args:
            tipo: Tipo de sala

        Returns:
            Lista de salas de ese tipo
        """
        todas = self.listar_salas()
        return [s for s in todas if s.get_tipo() == tipo]

    def obtener_disponibilidad(self, sala: Sala) -> dict:
        """
        Obtiene información de disponibilidad de una sala.

        Args:
            sala: Sala

        Returns:
            Diccionario con información de disponibilidad
        """
        return {
            'numero': sala.get_numero(),
            'nombre': sala.get_nombre(),
            'tipo': sala.get_tipo().value,
            'capacidad': sala.get_capacidad(),
            'camas_totales': len(sala.get_camas()),
            'disponibles': sala.contar_camas_disponibles(),
            'ocupadas': sala.contar_camas_ocupadas(),
            'operativa': sala.esta_operativa()
        }


################################################################################
# DIRECTORIO: servicios/pacientes
################################################################################

# ==============================================================================
# ARCHIVO 89/100: __init__.py
# Directorio: servicios/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/pacientes/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 90/100: historia_clinica_service.py
# Directorio: servicios/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/pacientes/historia_clinica_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 91/100: paciente_service.py
# Directorio: servicios/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/pacientes/paciente_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 92/100: signos_vitales_service.py
# Directorio: servicios/pacientes
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/pacientes/signos_vitales_service.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: servicios/personal
################################################################################

# ==============================================================================
# ARCHIVO 93/100: __init__.py
# Directorio: servicios/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/personal/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 94/100: enfermero_service.py
# Directorio: servicios/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/personal/enfermero_service.py
# ==============================================================================

"""
Servicio de gestión de enfermeros.

Proporciona operaciones de negocio para la gestión de enfermeros.
"""

from typing import List, TYPE_CHECKING

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario
from python_hospital.entidades.personal.enfermero import Enfermero

if TYPE_CHECKING:
    from python_hospital.entidades.personal.turno import Turno
    from python_hospital.entidades.infraestructura.sala import Sala
    from python_hospital.entidades.pacientes.paciente import Paciente


class EnfermeroService:
    """Servicio para gestión de enfermeros."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registro = RegistroHospitalario.get_instance()

    def registrar_enfermero(
            self,
            dni: int,
            nombre: str,
            numero_matricula: str,
            turno: 'Turno'
    ) -> Enfermero:
        """
        Registra un nuevo enfermero.

        Args:
            dni: DNI del enfermero
            nombre: Nombre completo
            numero_matricula: Número de matrícula profesional
            turno: Turno de trabajo

        Returns:
            Enfermero registrado

        Raises:
            ValueError: Si ya existe un enfermero con ese DNI
        """
        if self._registro.buscar_enfermero(dni) is not None:
            raise ValueError(f"Ya existe un enfermero con DNI {dni}")

        enfermero = Enfermero(
            dni=dni,
            nombre=nombre,
            numero_matricula=numero_matricula,
            turno=turno
        )

        self._registro.registrar_enfermero(enfermero)
        return enfermero

    def buscar_enfermero(self, dni: int) -> Enfermero:
        """
        Busca un enfermero por DNI.

        Args:
            dni: DNI del enfermero

        Returns:
            Enfermero encontrado

        Raises:
            ValueError: Si no existe el enfermero
        """
        enfermero = self._registro.buscar_enfermero(dni)
        if enfermero is None:
            raise ValueError(f"No existe enfermero con DNI {dni}")
        return enfermero

    def listar_enfermeros(self) -> List[Enfermero]:
        """
        Lista todos los enfermeros registrados.

        Returns:
            Lista de enfermeros
        """
        return list(self._registro.get_enfermeros().values())

    def listar_por_turno(self, turno: 'Turno') -> List[Enfermero]:
        """
        Lista enfermeros por turno.

        Args:
            turno: Turno a filtrar

        Returns:
            Lista de enfermeros de ese turno
        """
        todos = self.listar_enfermeros()
        return [e for e in todos if e.get_turno() == turno]

    def asignar_sala(self, enfermero: Enfermero, sala: 'Sala') -> None:
        """
        Asigna una sala a un enfermero.

        Args:
            enfermero: Enfermero
            sala: Sala a asignar
        """
        if not enfermero.puede_atender():
            raise ValueError(f"Enfermero {enfermero.get_nombre()} no puede atender (matrícula inválida)")

        enfermero.asignar_sala(sala)

    def cambiar_turno(self, enfermero: Enfermero, nuevo_turno: 'Turno') -> None:
        """
        Cambia el turno de un enfermero.

        Args:
            enfermero: Enfermero
            nuevo_turno: Nuevo turno
        """
        enfermero.set_turno(nuevo_turno)


# ==============================================================================
# ARCHIVO 95/100: guardia_service.py
# Directorio: servicios/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/personal/guardia_service.py
# ==============================================================================

"""
Servicio de gestión de guardias médicas.

Proporciona operaciones para organizar guardias médicas 24/7.
"""

from typing import List, Dict, TYPE_CHECKING
from datetime import date, timedelta

from python_hospital.entidades.personal.guardia import Guardia

if TYPE_CHECKING:
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.personal.turno import Turno
    from python_hospital.entidades.personal.especialidad import Especialidad


class GuardiaService:
    """Servicio para gestión de guardias médicas."""

    def __init__(self):
        """Inicializa el servicio."""
        self._guardias: List[Guardia] = []

    def asignar_guardia(
            self,
            medico: 'Medico',
            fecha: date,
            turno: 'Turno',
            especialidad: 'Especialidad'
    ) -> Guardia:
        """
        Asigna una guardia a un médico.

        Args:
            medico: Médico de guardia
            fecha: Fecha de la guardia
            turno: Turno de la guardia
            especialidad: Especialidad requerida

        Returns:
            Guardia asignada

        Raises:
            ValueError: Si hay conflicto de guardias
        """
        # Verificar que el médico no tenga otra guardia ese día
        if self._tiene_guardia_ese_dia(medico, fecha):
            raise ValueError(f"Médico {medico.get_nombre()} ya tiene guardia asignada el {fecha}")

        # Crear guardia
        guardia = Guardia(
            fecha=fecha,
            turno=turno,
            medico=medico,
            especialidad_requerida=especialidad
        )

        self._guardias.append(guardia)
        return guardia

    def _tiene_guardia_ese_dia(self, medico: 'Medico', fecha: date) -> bool:
        """
        Verifica si un médico tiene guardia en una fecha.

        Args:
            medico: Médico
            fecha: Fecha a verificar

        Returns:
            True si tiene guardia, False si no
        """
        for guardia in self._guardias:
            if guardia.get_medico().get_dni() == medico.get_dni():
                if guardia.get_fecha() == fecha and guardia.esta_activa():
                    return True
        return False

    def listar_guardias(self, fecha_desde: date = None, fecha_hasta: date = None) -> List[Guardia]:
        """
        Lista guardias en un rango de fechas.

        Args:
            fecha_desde: Fecha inicial (opcional)
            fecha_hasta: Fecha final (opcional)

        Returns:
            Lista de guardias
        """
        if fecha_desde is None and fecha_hasta is None:
            return self._guardias.copy()

        resultado = []
        for guardia in self._guardias:
            fecha_guardia = guardia.get_fecha()
            if fecha_desde and fecha_guardia < fecha_desde:
                continue
            if fecha_hasta and fecha_guardia > fecha_hasta:
                continue
            resultado.append(guardia)

        return resultado

    def generar_cronograma_mensual(
            self,
            mes: int,
            anio: int,
            especialidad: 'Especialidad'
    ) -> Dict[date, List[Guardia]]:
        """
        Genera un cronograma mensual de guardias.

        Args:
            mes: Mes (1-12)
            anio: Año
            especialidad: Especialidad a filtrar

        Returns:
            Diccionario fecha -> lista de guardias
        """
        from calendar import monthrange

        # Obtener días del mes
        dias_mes = monthrange(anio, mes)[1]

        cronograma = {}
        for dia in range(1, dias_mes + 1):
            fecha = date(anio, mes, dia)
            guardias_dia = [
                g for g in self._guardias
                if g.get_fecha() == fecha
                   and g.get_especialidad_requerida() == especialidad
            ]
            if guardias_dia:
                cronograma[fecha] = guardias_dia

        return cronograma

# ==============================================================================
# ARCHIVO 96/100: medico_service.py
# Directorio: servicios/personal
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/personal/medico_service.py
# ==============================================================================

"""
Servicio de gestión de médicos.

Proporciona operaciones de negocio para la gestión de médicos.
"""

from typing import List, TYPE_CHECKING
from datetime import date

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario
from python_hospital.entidades.personal.medico import Medico

if TYPE_CHECKING:
    from python_hospital.entidades.personal.especialidad import Especialidad
    from python_hospital.entidades.pacientes.paciente import Paciente


class MedicoService:
    """Servicio para gestión de médicos."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registro = RegistroHospitalario.get_instance()

    def registrar_medico(
            self,
            dni: int,
            nombre: str,
            numero_matricula: str,
            especialidad: 'Especialidad'
    ) -> Medico:
        """
        Registra un nuevo médico.

        Args:
            dni: DNI del médico
            nombre: Nombre completo
            numero_matricula: Número de matrícula profesional
            especialidad: Especialidad médica

        Returns:
            Médico registrado

        Raises:
            ValueError: Si ya existe un médico con ese DNI
        """
        if self._registro.buscar_medico(dni) is not None:
            raise ValueError(f"Ya existe un médico con DNI {dni}")

        medico = Medico(
            dni=dni,
            nombre=nombre,
            numero_matricula=numero_matricula,
            especialidad=especialidad
        )

        self._registro.registrar_medico(medico)
        return medico

    def buscar_medico(self, dni: int) -> Medico:
        """
        Busca un médico por DNI.

        Args:
            dni: DNI del médico

        Returns:
            Médico encontrado

        Raises:
            ValueError: Si no existe el médico
        """
        medico = self._registro.buscar_medico(dni)
        if medico is None:
            raise ValueError(f"No existe médico con DNI {dni}")
        return medico

    def listar_medicos(self) -> List[Medico]:
        """
        Lista todos los médicos registrados.

        Returns:
            Lista de médicos
        """
        return list(self._registro.get_medicos().values())

    def listar_por_especialidad(self, especialidad: 'Especialidad') -> List[Medico]:
        """
        Lista médicos por especialidad.

        Args:
            especialidad: Especialidad a filtrar

        Returns:
            Lista de médicos de esa especialidad
        """
        todos = self.listar_medicos()
        return [m for m in todos if m.get_especialidad() == especialidad]

    def asignar_paciente(self, medico: Medico, paciente: 'Paciente') -> None:
        """
        Asigna un paciente a un médico.

        Args:
            medico: Médico
            paciente: Paciente a asignar
        """
        if not medico.puede_atender():
            raise ValueError(f"Médico {medico.get_nombre()} no puede atender (matrícula inválida)")

        medico.asignar_paciente(paciente)



################################################################################
# DIRECTORIO: utils
################################################################################

# ==============================================================================
# ARCHIVO 97/100: __init__.py
# Directorio: utils
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/utils/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 98/100: formateadores.py
# Directorio: utils
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/utils/formateadores.py
# ==============================================================================

"""
Utilidades de formateo.

Proporciona funciones auxiliares para formatear datos del sistema.
"""

from datetime import date, datetime
from typing import Optional

from constantes import FORMATO_FECHA, FORMATO_FECHA_HORA


def formatear_fecha(fecha: date, formato: str = FORMATO_FECHA) -> str:
    """
    Formatea una fecha.

    Args:
        fecha: Fecha a formatear
        formato: Formato deseado

    Returns:
        Fecha formateada
    """
    return fecha.strftime(formato)


def formatear_fecha_hora(fecha_hora: datetime, formato: str = FORMATO_FECHA_HORA) -> str:
    """
    Formatea una fecha con hora.

    Args:
        fecha_hora: Fecha y hora a formatear
        formato: Formato deseado

    Returns:
        Fecha y hora formateadas
    """
    return fecha_hora.strftime(formato)


def formatear_dni(dni: int) -> str:
    """
    Formatea un DNI con puntos.

    Args:
        dni: DNI a formatear

    Returns:
        DNI formateado (ej: 43.888.734)
    """
    dni_str = str(dni)
    if len(dni_str) <= 3:
        return dni_str

    # Insertar puntos cada 3 dígitos desde la derecha
    resultado = []
    for i, digito in enumerate(reversed(dni_str)):
        if i > 0 and i % 3 == 0:
            resultado.append('.')
        resultado.append(digito)

    return ''.join(reversed(resultado))


def formatear_dinero(monto: float, simbolo: str = "$") -> str:
    """
    Formatea un monto de dinero.

    Args:
        monto: Monto a formatear
        simbolo: Símbolo de moneda

    Returns:
        Monto formateado (ej: $15.000,00)
    """
    # Separar parte entera y decimal
    partes = f"{monto:.2f}".split('.')
    parte_entera = partes[0]
    parte_decimal = partes[1]

    # Formatear parte entera con puntos de miles
    entera_formateada = ""
    for i, digito in enumerate(reversed(parte_entera)):
        if i > 0 and i % 3 == 0:
            entera_formateada = "." + entera_formateada
        entera_formateada = digito + entera_formateada

    return f"{simbolo}{entera_formateada},{parte_decimal}"


def formatear_temperatura(temperatura: float) -> str:
    """
    Formatea una temperatura con su unidad.

    Args:
        temperatura: Temperatura en °C

    Returns:
        Temperatura formateada (ej: 37.2°C)
    """
    return f"{temperatura:.1f}°C"


def formatear_presion(sistolica: int, diastolica: int) -> str:
    """
    Formatea una presión arterial.

    Args:
        sistolica: Presión sistólica
        diastolica: Presión diastólica

    Returns:
        Presión formateada (ej: 120/80 mmHg)
    """
    return f"{sistolica}/{diastolica} mmHg"


def formatear_nombre_completo(nombre: str, apellido: str) -> str:
    """
    Formatea un nombre completo.

    Args:
        nombre: Nombre
        apellido: Apellido

    Returns:
        Nombre formateado (Apellido, Nombre)
    """
    return f"{apellido.upper()}, {nombre.title()}"


def acortar_texto(texto: str, longitud: int = 50, sufijo: str = "...") -> str:
    """
    Acorta un texto a una longitud máxima.

    Args:
        texto: Texto a acortar
        longitud: Longitud máxima
        sufijo: Sufijo a agregar si se acorta

    Returns:
        Texto acortado
    """
    if len(texto) <= longitud:
        return texto

    return texto[:longitud - len(sufijo)] + sufijo


# ==============================================================================
# ARCHIVO 99/100: generadores.py
# Directorio: utils
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/utils/generadores.py
# ==============================================================================

"""
Utilidades de generación de datos.

Proporciona funciones auxiliares para generar datos del sistema.
"""

import random
import string
from datetime import date, timedelta
from typing import List


def generar_dni() -> int:
    """
    Genera un DNI aleatorio válido.

    Returns:
        DNI generado
    """
    return random.randint(20000000, 45000000)


def generar_matricula(prefijo: str = "MP") -> str:
    """
    Genera un número de matrícula profesional.

    Args:
        prefijo: Prefijo de la matrícula (MP para médico, LE para enfermero)

    Returns:
        Matrícula generada (ej: MP-12345)
    """
    numero = random.randint(10000, 99999)
    return f"{prefijo}-{numero}"


def generar_numero_receta(anio: int = None) -> str:
    """
    Genera un número de receta único.

    Args:
        anio: Año de la receta (default: año actual)

    Returns:
        Número de receta (ej: R-2025-000123)
    """
    if anio is None:
        anio = date.today().year

    numero = random.randint(1, 999999)
    return f"R-{anio}-{numero:06d}"


def generar_codigo_medicamento(categoria: str = "MED") -> str:
    """
    Genera un código de medicamento.

    Args:
        categoria: Categoría del medicamento

    Returns:
        Código generado (ej: MED-0123)
    """
    numero = random.randint(1, 9999)
    return f"{categoria}-{numero:04d}"


def generar_lote_medicamento() -> str:
    """
    Genera un número de lote para medicamento.

    Returns:
        Número de lote (ej: L2025-001)
    """
    anio = date.today().year
    numero = random.randint(1, 999)
    return f"L{anio}-{numero:03d}"


def generar_fecha_aleatoria(
        fecha_inicio: date,
        fecha_fin: date
) -> date:
    """
    Genera una fecha aleatoria entre dos fechas.

    Args:
        fecha_inicio: Fecha inicial
        fecha_fin: Fecha final

    Returns:
        Fecha aleatoria
    """
    dias_diferencia = (fecha_fin - fecha_inicio).days
    dias_aleatorios = random.randint(0, dias_diferencia)
    return fecha_inicio + timedelta(days=dias_aleatorios)


def generar_password(longitud: int = 12) -> str:
    """
    Genera una contraseña aleatoria segura.

    Args:
        longitud: Longitud de la contraseña

    Returns:
        Contraseña generada
    """
    caracteres = string.ascii_letters + string.digits + "!@#$%&*"
    return ''.join(random.choice(caracteres) for _ in range(longitud))


def generar_datos_paciente_prueba() -> dict:
    """
    Genera datos de un paciente de prueba.

    Returns:
        Diccionario con datos del paciente
    """
    nombres = ["Juan", "María", "Carlos", "Ana", "Pedro", "Laura", "Diego", "Sofia"]
    apellidos = ["García", "Rodríguez", "Martínez", "López", "González", "Pérez", "Sánchez"]

    nombre_completo = f"{random.choice(nombres)} {random.choice(apellidos)}"

    # Fecha de nacimiento entre 0 y 90 años
    edad_dias = random.randint(0, 90 * 365)
    fecha_nacimiento = date.today() - timedelta(days=edad_dias)

    return {
        'dni': generar_dni(),
        'nombre': nombre_completo,
        'fecha_nacimiento': fecha_nacimiento
    }


def generar_signos_vitales_normales() -> dict:
    """
    Genera signos vitales en rangos normales.

    Returns:
        Diccionario con signos vitales
    """
    return {
        'temperatura': round(random.uniform(36.0, 37.5), 1),
        'presion_sistolica': random.randint(110, 130),
        'presion_diastolica': random.randint(70, 85),
        'frecuencia_cardiaca': random.randint(60, 90),
        'frecuencia_respiratoria': random.randint(12, 20),
        'saturacion_oxigeno': random.randint(95, 100)
    }


def generar_signos_vitales_criticos() -> dict:
    """
    Genera signos vitales en rangos críticos.

    Returns:
        Diccionario con signos vitales críticos
    """
    critico_temp = random.choice([
        round(random.uniform(35.0, 35.9), 1),  # Hipotermia
        round(random.uniform(38.6, 40.0), 1)   # Hipertermia
    ])

    critico_presion = random.choice([
        (random.randint(80, 89), random.randint(50, 60)),    # Hipotensión
        (random.randint(181, 200), random.randint(110, 120)) # Hipertensión
    ])

    critico_fc = random.choice([
        random.randint(40, 49),   # Bradicardia
        random.randint(121, 150)  # Taquicardia
    ])

    return {
        'temperatura': critico_temp,
        'presion_sistolica': critico_presion[0],
        'presion_diastolica': critico_presion[1],
        'frecuencia_cardiaca': critico_fc,
        'frecuencia_respiratoria': random.randint(12, 25),
        'saturacion_oxigeno': random.randint(88, 100)
    }

# ==============================================================================
# ARCHIVO 100/100: validadores.py
# Directorio: utils
# Ruta completa: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/utils/validadores.py
# ==============================================================================

"""
Utilidades de validación.

Proporciona funciones auxiliares para validar datos del sistema.
"""

from datetime import date
from typing import Optional

from constantes import (
    EDAD_MINIMA_PACIENTE,
    EDAD_MAXIMA_PACIENTE,
    NIVEL_GRAVEDAD_MIN,
    NIVEL_GRAVEDAD_MAX
)


def validar_dni(dni: int) -> bool:
    """
    Valida un número de DNI.

    Args:
        dni: DNI a validar

    Returns:
        True si es válido, False si no
    """
    if not isinstance(dni, int):
        return False
    if dni <= 0:
        return False
    if dni > 99999999:  # DNI argentino máximo
        return False
    return True


def validar_fecha_nacimiento(fecha: date) -> tuple[bool, Optional[str]]:
    """
    Valida una fecha de nacimiento.

    Args:
        fecha: Fecha a validar

    Returns:
        Tupla (es_valida, mensaje_error)
    """
    if fecha > date.today():
        return False, "La fecha de nacimiento no puede ser futura"

    # Calcular edad
    hoy = date.today()
    edad = hoy.year - fecha.year
    if (hoy.month, hoy.day) < (fecha.month, fecha.day):
        edad -= 1

    if edad < EDAD_MINIMA_PACIENTE:
        return False, f"Edad mínima: {EDAD_MINIMA_PACIENTE} años"

    if edad > EDAD_MAXIMA_PACIENTE:
        return False, f"Edad máxima: {EDAD_MAXIMA_PACIENTE} años"

    return True, None


def validar_nivel_gravedad(nivel: int) -> tuple[bool, Optional[str]]:
    """
    Valida un nivel de gravedad.

    Args:
        nivel: Nivel de gravedad (1-10)

    Returns:
        Tupla (es_valido, mensaje_error)
    """
    if not isinstance(nivel, int):
        return False, "El nivel de gravedad debe ser un número entero"

    if nivel < NIVEL_GRAVEDAD_MIN or nivel > NIVEL_GRAVEDAD_MAX:
        return False, f"El nivel debe estar entre {NIVEL_GRAVEDAD_MIN} y {NIVEL_GRAVEDAD_MAX}"

    return True, None


def validar_temperatura(temperatura: float) -> tuple[bool, Optional[str]]:
    """
    Valida una temperatura corporal.

    Args:
        temperatura: Temperatura en °C

    Returns:
        Tupla (es_valida, mensaje_error)
    """
    if temperatura < 30.0:
        return False, "Temperatura demasiado baja (< 30°C)"

    if temperatura > 45.0:
        return False, "Temperatura demasiado alta (> 45°C)"

    return True, None


def validar_presion_arterial(sistolica: int, diastolica: int) -> tuple[bool, Optional[str]]:
    """
    Valida una presión arterial.

    Args:
        sistolica: Presión sistólica en mmHg
        diastolica: Presión diastólica en mmHg

    Returns:
        Tupla (es_valida, mensaje_error)
    """
    if sistolica <= diastolica:
        return False, "La presión sistólica debe ser mayor a la diastólica"

    if sistolica < 50 or sistolica > 250:
        return False, "Presión sistólica fuera de rango (50-250 mmHg)"

    if diastolica < 30 or diastolica > 150:
        return False, "Presión diastólica fuera de rango (30-150 mmHg)"

    return True, None


def validar_email(email: str) -> bool:
    """
    Valida un email (validación básica).

    Args:
        email: Email a validar

    Returns:
        True si es válido, False si no
    """
    if not email or '@' not in email:
        return False

    partes = email.split('@')
    if len(partes) != 2:
        return False

    usuario, dominio = partes
    if not usuario or not dominio:
        return False

    if '.' not in dominio:
        return False

    return True


def validar_telefono(telefono: str) -> bool:
    """
    Valida un número de teléfono (formato argentino).

    Args:
        telefono: Teléfono a validar

    Returns:
        True si es válido, False si no
    """
    # Remover espacios y guiones
    telefono_limpio = telefono.replace(' ', '').replace('-', '')

    # Debe contener solo dígitos
    if not telefono_limpio.isdigit():
        return False

    # Longitud válida (10 dígitos para Argentina)
    if len(telefono_limpio) < 10 or len(telefono_limpio) > 13:
        return False

    return True



################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 100
# Generado: 2025-11-04 15:43:11
################################################################################

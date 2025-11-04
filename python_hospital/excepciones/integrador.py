"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 7
"""

# ================================================================================
# ARCHIVO 1/7: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/7: cama_no_disponible_exception.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/cama_no_disponible_exception.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/7: credencial_invalida_exception.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/credencial_invalida_exception.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/7: hospital_exception.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/hospital_exception.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 5/7: medicamento_agotado_exception.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/medicamento_agotado_exception.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 6/7: paciente_exception.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/paciente_exception.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 7/7: persistencia_exception.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/excepciones/persistencia_exception.py
# ================================================================================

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


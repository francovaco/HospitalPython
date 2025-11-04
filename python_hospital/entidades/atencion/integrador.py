"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 7
"""

# ================================================================================
# ARCHIVO 1/7: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/7: consulta.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/consulta.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/7: diagnostico.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/diagnostico.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/7: estado_atencion.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/estado_atencion.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 5/7: internacion.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/internacion.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 6/7: receta_medica.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/receta_medica.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 7/7: tratamiento.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/atencion/tratamiento.py
# ================================================================================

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


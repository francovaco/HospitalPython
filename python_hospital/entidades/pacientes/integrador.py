"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 8
"""

# ================================================================================
# ARCHIVO 1/8: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/8: obra_social.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/obra_social.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/8: paciente.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/paciente.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/8: paciente_ambulatorio.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/paciente_ambulatorio.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 5/8: paciente_internado.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/paciente_internado.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 6/8: paciente_uci.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/paciente_uci.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 7/8: signos_vitales.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/signos_vitales.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 8/8: tipo_sangre.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/pacientes/tipo_sangre.py
# ================================================================================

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


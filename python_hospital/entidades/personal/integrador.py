"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 7
"""

# ================================================================================
# ARCHIVO 1/7: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/7: enfermero.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/enfermero.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/7: especialidad.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/especialidad.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/7: guardia.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/guardia.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 5/7: matricula_profesional.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/matricula_profesional.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 6/7: medico.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/medico.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 7/7: turno.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/personal/turno.py
# ================================================================================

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


"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/personal
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/personal/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: enfermero_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/personal/enfermero_service.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/4: guardia_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/personal/guardia_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/4: medico_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/personal/medico_service.py
# ================================================================================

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



"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/singleton
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/singleton/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: registro_hospitalario.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/patrones/singleton/registro_hospitalario.py
# ================================================================================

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


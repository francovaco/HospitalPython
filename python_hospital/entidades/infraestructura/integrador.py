"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 7
"""

# ================================================================================
# ARCHIVO 1/7: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/7: cama.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/cama.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/7: equipamiento_medico.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/equipamiento_medico.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/7: quirofano.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/quirofano.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 5/7: sala.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/sala.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 6/7: tipo_sala.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/tipo_sala.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 7/7: uci.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/infraestructura/uci.py
# ================================================================================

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


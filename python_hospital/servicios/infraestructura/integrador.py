"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/infraestructura
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/infraestructura/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: cama_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/infraestructura/cama_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/4: equipamiento_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/infraestructura/equipamiento_service.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 4/4: sala_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/infraestructura/sala_service.py
# ================================================================================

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


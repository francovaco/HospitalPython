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

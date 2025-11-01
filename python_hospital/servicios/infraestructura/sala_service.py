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
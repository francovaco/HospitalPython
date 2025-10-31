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
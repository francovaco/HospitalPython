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
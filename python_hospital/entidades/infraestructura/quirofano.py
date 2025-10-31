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
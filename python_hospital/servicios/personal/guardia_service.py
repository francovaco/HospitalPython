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
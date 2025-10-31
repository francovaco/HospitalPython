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
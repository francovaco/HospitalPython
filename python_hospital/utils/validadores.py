"""
Utilidades de validación.

Proporciona funciones auxiliares para validar datos del sistema.
"""

from datetime import date
from typing import Optional

from constantes import (
    EDAD_MINIMA_PACIENTE,
    EDAD_MAXIMA_PACIENTE,
    NIVEL_GRAVEDAD_MIN,
    NIVEL_GRAVEDAD_MAX
)


def validar_dni(dni: int) -> bool:
    """
    Valida un número de DNI.

    Args:
        dni: DNI a validar

    Returns:
        True si es válido, False si no
    """
    if not isinstance(dni, int):
        return False
    if dni <= 0:
        return False
    if dni > 99999999:  # DNI argentino máximo
        return False
    return True


def validar_fecha_nacimiento(fecha: date) -> tuple[bool, Optional[str]]:
    """
    Valida una fecha de nacimiento.

    Args:
        fecha: Fecha a validar

    Returns:
        Tupla (es_valida, mensaje_error)
    """
    if fecha > date.today():
        return False, "La fecha de nacimiento no puede ser futura"

    # Calcular edad
    hoy = date.today()
    edad = hoy.year - fecha.year
    if (hoy.month, hoy.day) < (fecha.month, fecha.day):
        edad -= 1

    if edad < EDAD_MINIMA_PACIENTE:
        return False, f"Edad mínima: {EDAD_MINIMA_PACIENTE} años"

    if edad > EDAD_MAXIMA_PACIENTE:
        return False, f"Edad máxima: {EDAD_MAXIMA_PACIENTE} años"

    return True, None


def validar_nivel_gravedad(nivel: int) -> tuple[bool, Optional[str]]:
    """
    Valida un nivel de gravedad.

    Args:
        nivel: Nivel de gravedad (1-10)

    Returns:
        Tupla (es_valido, mensaje_error)
    """
    if not isinstance(nivel, int):
        return False, "El nivel de gravedad debe ser un número entero"

    if nivel < NIVEL_GRAVEDAD_MIN or nivel > NIVEL_GRAVEDAD_MAX:
        return False, f"El nivel debe estar entre {NIVEL_GRAVEDAD_MIN} y {NIVEL_GRAVEDAD_MAX}"

    return True, None


def validar_temperatura(temperatura: float) -> tuple[bool, Optional[str]]:
    """
    Valida una temperatura corporal.

    Args:
        temperatura: Temperatura en °C

    Returns:
        Tupla (es_valida, mensaje_error)
    """
    if temperatura < 30.0:
        return False, "Temperatura demasiado baja (< 30°C)"

    if temperatura > 45.0:
        return False, "Temperatura demasiado alta (> 45°C)"

    return True, None


def validar_presion_arterial(sistolica: int, diastolica: int) -> tuple[bool, Optional[str]]:
    """
    Valida una presión arterial.

    Args:
        sistolica: Presión sistólica en mmHg
        diastolica: Presión diastólica en mmHg

    Returns:
        Tupla (es_valida, mensaje_error)
    """
    if sistolica <= diastolica:
        return False, "La presión sistólica debe ser mayor a la diastólica"

    if sistolica < 50 or sistolica > 250:
        return False, "Presión sistólica fuera de rango (50-250 mmHg)"

    if diastolica < 30 or diastolica > 150:
        return False, "Presión diastólica fuera de rango (30-150 mmHg)"

    return True, None


def validar_email(email: str) -> bool:
    """
    Valida un email (validación básica).

    Args:
        email: Email a validar

    Returns:
        True si es válido, False si no
    """
    if not email or '@' not in email:
        return False

    partes = email.split('@')
    if len(partes) != 2:
        return False

    usuario, dominio = partes
    if not usuario or not dominio:
        return False

    if '.' not in dominio:
        return False

    return True


def validar_telefono(telefono: str) -> bool:
    """
    Valida un número de teléfono (formato argentino).

    Args:
        telefono: Teléfono a validar

    Returns:
        True si es válido, False si no
    """
    # Remover espacios y guiones
    telefono_limpio = telefono.replace(' ', '').replace('-', '')

    # Debe contener solo dígitos
    if not telefono_limpio.isdigit():
        return False

    # Longitud válida (10 dígitos para Argentina)
    if len(telefono_limpio) < 10 or len(telefono_limpio) > 13:
        return False

    return True

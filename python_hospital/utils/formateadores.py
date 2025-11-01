"""
Utilidades de formateo.

Proporciona funciones auxiliares para formatear datos del sistema.
"""

from datetime import date, datetime
from typing import Optional

from constantes import FORMATO_FECHA, FORMATO_FECHA_HORA


def formatear_fecha(fecha: date, formato: str = FORMATO_FECHA) -> str:
    """
    Formatea una fecha.

    Args:
        fecha: Fecha a formatear
        formato: Formato deseado

    Returns:
        Fecha formateada
    """
    return fecha.strftime(formato)


def formatear_fecha_hora(fecha_hora: datetime, formato: str = FORMATO_FECHA_HORA) -> str:
    """
    Formatea una fecha con hora.

    Args:
        fecha_hora: Fecha y hora a formatear
        formato: Formato deseado

    Returns:
        Fecha y hora formateadas
    """
    return fecha_hora.strftime(formato)


def formatear_dni(dni: int) -> str:
    """
    Formatea un DNI con puntos.

    Args:
        dni: DNI a formatear

    Returns:
        DNI formateado (ej: 43.888.734)
    """
    dni_str = str(dni)
    if len(dni_str) <= 3:
        return dni_str

    # Insertar puntos cada 3 dígitos desde la derecha
    resultado = []
    for i, digito in enumerate(reversed(dni_str)):
        if i > 0 and i % 3 == 0:
            resultado.append('.')
        resultado.append(digito)

    return ''.join(reversed(resultado))


def formatear_dinero(monto: float, simbolo: str = "$") -> str:
    """
    Formatea un monto de dinero.

    Args:
        monto: Monto a formatear
        simbolo: Símbolo de moneda

    Returns:
        Monto formateado (ej: $15.000,00)
    """
    # Separar parte entera y decimal
    partes = f"{monto:.2f}".split('.')
    parte_entera = partes[0]
    parte_decimal = partes[1]

    # Formatear parte entera con puntos de miles
    entera_formateada = ""
    for i, digito in enumerate(reversed(parte_entera)):
        if i > 0 and i % 3 == 0:
            entera_formateada = "." + entera_formateada
        entera_formateada = digito + entera_formateada

    return f"{simbolo}{entera_formateada},{parte_decimal}"


def formatear_temperatura(temperatura: float) -> str:
    """
    Formatea una temperatura con su unidad.

    Args:
        temperatura: Temperatura en °C

    Returns:
        Temperatura formateada (ej: 37.2°C)
    """
    return f"{temperatura:.1f}°C"


def formatear_presion(sistolica: int, diastolica: int) -> str:
    """
    Formatea una presión arterial.

    Args:
        sistolica: Presión sistólica
        diastolica: Presión diastólica

    Returns:
        Presión formateada (ej: 120/80 mmHg)
    """
    return f"{sistolica}/{diastolica} mmHg"


def formatear_nombre_completo(nombre: str, apellido: str) -> str:
    """
    Formatea un nombre completo.

    Args:
        nombre: Nombre
        apellido: Apellido

    Returns:
        Nombre formateado (Apellido, Nombre)
    """
    return f"{apellido.upper()}, {nombre.title()}"


def acortar_texto(texto: str, longitud: int = 50, sufijo: str = "...") -> str:
    """
    Acorta un texto a una longitud máxima.

    Args:
        texto: Texto a acortar
        longitud: Longitud máxima
        sufijo: Sufijo a agregar si se acorta

    Returns:
        Texto acortado
    """
    if len(texto) <= longitud:
        return texto

    return texto[:longitud - len(sufijo)] + sufijo

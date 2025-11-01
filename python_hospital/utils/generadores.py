"""
Utilidades de generación de datos.

Proporciona funciones auxiliares para generar datos del sistema.
"""

import random
import string
from datetime import date, timedelta
from typing import List


def generar_dni() -> int:
    """
    Genera un DNI aleatorio válido.

    Returns:
        DNI generado
    """
    return random.randint(20000000, 45000000)


def generar_matricula(prefijo: str = "MP") -> str:
    """
    Genera un número de matrícula profesional.

    Args:
        prefijo: Prefijo de la matrícula (MP para médico, LE para enfermero)

    Returns:
        Matrícula generada (ej: MP-12345)
    """
    numero = random.randint(10000, 99999)
    return f"{prefijo}-{numero}"


def generar_numero_receta(anio: int = None) -> str:
    """
    Genera un número de receta único.

    Args:
        anio: Año de la receta (default: año actual)

    Returns:
        Número de receta (ej: R-2025-000123)
    """
    if anio is None:
        anio = date.today().year

    numero = random.randint(1, 999999)
    return f"R-{anio}-{numero:06d}"


def generar_codigo_medicamento(categoria: str = "MED") -> str:
    """
    Genera un código de medicamento.

    Args:
        categoria: Categoría del medicamento

    Returns:
        Código generado (ej: MED-0123)
    """
    numero = random.randint(1, 9999)
    return f"{categoria}-{numero:04d}"


def generar_lote_medicamento() -> str:
    """
    Genera un número de lote para medicamento.

    Returns:
        Número de lote (ej: L2025-001)
    """
    anio = date.today().year
    numero = random.randint(1, 999)
    return f"L{anio}-{numero:03d}"


def generar_fecha_aleatoria(
        fecha_inicio: date,
        fecha_fin: date
) -> date:
    """
    Genera una fecha aleatoria entre dos fechas.

    Args:
        fecha_inicio: Fecha inicial
        fecha_fin: Fecha final

    Returns:
        Fecha aleatoria
    """
    dias_diferencia = (fecha_fin - fecha_inicio).days
    dias_aleatorios = random.randint(0, dias_diferencia)
    return fecha_inicio + timedelta(days=dias_aleatorios)


def generar_password(longitud: int = 12) -> str:
    """
    Genera una contraseña aleatoria segura.

    Args:
        longitud: Longitud de la contraseña

    Returns:
        Contraseña generada
    """
    caracteres = string.ascii_letters + string.digits + "!@#$%&*"
    return ''.join(random.choice(caracteres) for _ in range(longitud))


def generar_datos_paciente_prueba() -> dict:
    """
    Genera datos de un paciente de prueba.

    Returns:
        Diccionario con datos del paciente
    """
    nombres = ["Juan", "María", "Carlos", "Ana", "Pedro", "Laura", "Diego", "Sofia"]
    apellidos = ["García", "Rodríguez", "Martínez", "López", "González", "Pérez", "Sánchez"]

    nombre_completo = f"{random.choice(nombres)} {random.choice(apellidos)}"

    # Fecha de nacimiento entre 0 y 90 años
    edad_dias = random.randint(0, 90 * 365)
    fecha_nacimiento = date.today() - timedelta(days=edad_dias)

    return {
        'dni': generar_dni(),
        'nombre': nombre_completo,
        'fecha_nacimiento': fecha_nacimiento
    }


def generar_signos_vitales_normales() -> dict:
    """
    Genera signos vitales en rangos normales.

    Returns:
        Diccionario con signos vitales
    """
    return {
        'temperatura': round(random.uniform(36.0, 37.5), 1),
        'presion_sistolica': random.randint(110, 130),
        'presion_diastolica': random.randint(70, 85),
        'frecuencia_cardiaca': random.randint(60, 90),
        'frecuencia_respiratoria': random.randint(12, 20),
        'saturacion_oxigeno': random.randint(95, 100)
    }


def generar_signos_vitales_criticos() -> dict:
    """
    Genera signos vitales en rangos críticos.

    Returns:
        Diccionario con signos vitales críticos
    """
    critico_temp = random.choice([
        round(random.uniform(35.0, 35.9), 1),  # Hipotermia
        round(random.uniform(38.6, 40.0), 1)   # Hipertermia
    ])

    critico_presion = random.choice([
        (random.randint(80, 89), random.randint(50, 60)),    # Hipotensión
        (random.randint(181, 200), random.randint(110, 120)) # Hipertensión
    ])

    critico_fc = random.choice([
        random.randint(40, 49),   # Bradicardia
        random.randint(121, 150)  # Taquicardia
    ])

    return {
        'temperatura': critico_temp,
        'presion_sistolica': critico_presion[0],
        'presion_diastolica': critico_presion[1],
        'frecuencia_cardiaca': critico_fc,
        'frecuencia_respiratoria': random.randint(12, 25),
        'saturacion_oxigeno': random.randint(88, 100)
    }
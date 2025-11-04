"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/utils
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/utils/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: formateadores.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/utils/formateadores.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/4: generadores.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/utils/generadores.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/4: validadores.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/utils/validadores.py
# ================================================================================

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



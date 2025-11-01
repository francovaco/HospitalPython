"""
Constantes del Sistema Hospitalario

Este módulo centraliza todas las constantes utilizadas en el sistema,
evitando valores mágicos hardcodeados en el código.

REGLA: NUNCA hardcodear valores directamente. Siempre usar constantes.
"""

# ========================================================================
# INTERVALOS DE MONITOREO (segundos)
# ========================================================================

# Frecuencia de lectura de cada monitor de signos vitales
INTERVALO_MONITOR_TEMPERATURA = 3.0  # Lectura cada 3 segundos
INTERVALO_MONITOR_PRESION = 4.0      # Lectura cada 4 segundos
INTERVALO_MONITOR_FRECUENCIA = 2.0   # Lectura cada 2 segundos

# Frecuencia de evaluación del sistema de alertas
INTERVALO_EVALUACION_ALERTAS = 2.5   # Evaluación cada 2.5 segundos


# ========================================================================
# RANGOS DE SIGNOS VITALES
# ========================================================================

# === TEMPERATURA CORPORAL (°C) ===
TEMPERATURA_MIN = 35.0               # Temperatura mínima simulada
TEMPERATURA_MAX = 42.0               # Temperatura máxima simulada
TEMPERATURA_CRITICA_BAJA = 36.0      # Hipotermia - alerta crítica
TEMPERATURA_CRITICA_ALTA = 38.5      # Hipertermia - alerta crítica

# === PRESIÓN ARTERIAL (mmHg) ===
# Presión sistólica
PRESION_SISTOLICA_MIN = 80           # Mínima simulada
PRESION_SISTOLICA_MAX = 200          # Máxima simulada
PRESION_SISTOLICA_CRITICA_BAJA = 90  # Hipotensión crítica
PRESION_SISTOLICA_CRITICA_ALTA = 180 # Hipertensión crítica

# Presión diastólica
PRESION_DIASTOLICA_MIN = 50          # Mínima simulada
PRESION_DIASTOLICA_MAX = 120         # Máxima simulada

# === FRECUENCIA CARDÍACA (latidos por minuto) ===
FRECUENCIA_MIN = 40                  # Bradicardia severa
FRECUENCIA_MAX = 180                 # Taquicardia severa
FRECUENCIA_CRITICA_BAJA = 50         # Bradicardia crítica - alerta
FRECUENCIA_CRITICA_ALTA = 120        # Taquicardia crítica - alerta


# ========================================================================
# PROTOCOLOS DE TRATAMIENTO
# ========================================================================

# === TRATAMIENTO AMBULATORIO ===
MIN_MEDICAMENTOS_AMBULATORIO = 1     # Mínimo de medicamentos
MAX_MEDICAMENTOS_AMBULATORIO = 2     # Máximo de medicamentos
FRECUENCIA_SEGUIMIENTO_AMBULATORIO = "Semanal"

# === TRATAMIENTO INTERNACIÓN ===
MIN_MEDICAMENTOS_INTERNACION = 3     # Mínimo de medicamentos
MAX_MEDICAMENTOS_INTERNACION = 5     # Máximo de medicamentos
FRECUENCIA_SEGUIMIENTO_INTERNACION = "Diario"

# === TRATAMIENTO INTENSIVO (UCI) ===
MIN_MEDICAMENTOS_UCI = 5             # Mínimo de medicamentos
MAX_MEDICAMENTOS_UCI = 10            # Máximo de medicamentos
FRECUENCIA_SEGUIMIENTO_UCI = "Continuo"


# ========================================================================
# FACTURACIÓN
# ========================================================================

# Tarifas base por tipo de atención (en pesos argentinos)
TARIFA_CONSULTA_AMBULATORIA = 5000.00    # Por consulta
TARIFA_INTERNACION_GENERAL = 15000.00    # Por día
TARIFA_UCI = 45000.00                    # Por día
TARIFA_QUIROFANO = 80000.00              # Por cirugía


# ========================================================================
# CAPACIDADES Y RATIOS
# ========================================================================

# === CAMAS ===
CAMAS_POR_SALA_GENERAL = 6           # Capacidad estándar de sala general
CAMAS_POR_UCI = 8                    # Capacidad estándar de UCI

# === RATIOS ENFERMERO/PACIENTE ===
RATIO_ENFERMERO_PACIENTE_UCI = 2     # 1 enfermero cada 2 pacientes (UCI)
RATIO_ENFERMERO_PACIENTE_GENERAL = 4 # 1 enfermero cada 4 pacientes (sala general)


# ========================================================================
# PERSISTENCIA
# ========================================================================

# Configuración de archivos de datos
DIRECTORIO_DATA = "data"                           # Directorio de datos
NOMBRE_ARCHIVO_REGISTRO = "registro_hospitalario.dat"  # Archivo de registro


# ========================================================================
# THREADING
# ========================================================================

# Timeouts para threads
THREAD_JOIN_TIMEOUT = 2.0            # Timeout en segundos para join()


# ========================================================================
# VALIDACIONES
# ========================================================================

# Rangos válidos para validaciones
EDAD_MINIMA_PACIENTE = 0             # Edad mínima permitida
EDAD_MAXIMA_PACIENTE = 120           # Edad máxima permitida

# Nivel de gravedad (escala 1-10)
NIVEL_GRAVEDAD_MIN = 1               # Gravedad mínima
NIVEL_GRAVEDAD_MAX = 10              # Gravedad máxima

# Stock de medicamentos
STOCK_MINIMO_DEFAULT = 10            # Stock mínimo por defecto
STOCK_MAXIMO_DEFAULT = 1000          # Stock máximo por defecto
DIAS_ALERTA_VENCIMIENTO = 30         # Días antes de vencimiento para alertar

# Recetas médicas
VALIDEZ_RECETA_DIAS = 30             # Validez por defecto de una receta en días


# ========================================================================
# MENSAJES DEL SISTEMA
# ========================================================================

# Mensajes de éxito
MSG_PACIENTE_REGISTRADO = "Paciente registrado exitosamente"
MSG_MEDICO_REGISTRADO = "Médico registrado exitosamente"
MSG_TRATAMIENTO_INICIADO = "Tratamiento iniciado correctamente"

# Mensajes de error
MSG_DNI_DUPLICADO = "Ya existe un registro con ese DNI"
MSG_CAMA_NO_DISPONIBLE = "La cama no está disponible"
MSG_MEDICAMENTO_AGOTADO = "Medicamento agotado en farmacia"
MSG_STOCK_INSUFICIENTE = "Stock insuficiente para dispensar"


# ========================================================================
# FORMATO Y VISUALIZACIÓN
# ========================================================================

# Formato de fechas
FORMATO_FECHA = "%d/%m/%Y"           # Formato: 31/10/2025
FORMATO_FECHA_HORA = "%d/%m/%Y %H:%M:%S"  # Formato: 31/10/2025 14:30:00

# Anchos de línea para impresión
ANCHO_SEPARADOR = 70                 # Ancho de líneas separadoras
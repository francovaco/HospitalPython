# Sistema de Gestión Hospitalaria

[![Python Version](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Code Style](https://img.shields.io/badge/code%20style-PEP%208-orange.svg)](https://www.python.org/dev/peps/pep-0008/)

Sistema integral de gestión hospitalaria que demuestra la implementación de múltiples patrones de diseño de software con enfoque educativo y profesional en el dominio de la salud.

---

## Tabla de Contenidos

- [Contexto del Dominio](#contexto-del-dominio)
- [Características Principales](#características-principales)
- [Arquitectura del Sistema](#arquitectura-del-sistema)
- [Patrones de Diseño Implementados](#patrones-de-diseño-implementados)
- [Requisitos del Sistema](#requisitos-del-sistema)
- [Instalación](#instalación)
- [Uso del Sistema](#uso-del-sistema)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Módulos del Sistema](#módulos-del-sistema)
- [Documentación Técnica](#documentación-técnica)
- [Testing y Validación](#testing-y-validación)
- [Contribución](#contribución)
- [Licencia](#licencia)

---

## Contexto del Dominio

### Problema que Resuelve

El sistema **PythonHospital** aborda los desafíos de la gestión moderna de instituciones de salud, un dominio que requiere:

1. **Gestión Integral de Pacientes**
    - Pacientes ambulatorios con consultas externas
    - Pacientes internados con seguimiento continuo
    - Pacientes en UCI con monitoreo crítico 24/7
    - Historias clínicas completas y trazables

2. **Monitoreo de Signos Vitales en Tiempo Real**
    - Temperatura corporal cada 3 segundos
    - Presión arterial cada 4 segundos
    - Frecuencia cardíaca cada 2 segundos
    - Sistema de alertas críticas automáticas

3. **Gestión de Personal Médico**
    - Médicos con especialidades y matrículas profesionales
    - Enfermeros con turnos rotativos (Mañana, Tarde, Noche)
    - Sistema de guardias médicas 24/7
    - Asignación dinámica de personal a pacientes

4. **Farmacia Hospitalaria**
    - Control de stock con alertas de nivel bajo
    - Dispensación controlada con validación de recetas
    - Gestión de vencimientos y lotes
    - Tipos y presentaciones de medicamentos

5. **Infraestructura Hospitalaria**
    - Salas por tipo (Internación, UCI, Quirófanos, Emergencias)
    - Control de disponibilidad de camas en tiempo real
    - Equipamiento médico con mantenimiento programado
    - Optimización de uso de recursos

6. **Administración y Facturación**
    - Facturación diferenciada por tipo de atención
    - Integración con obras sociales
    - Sistema de auditoría completo
    - Persistencia de registros hospitalarios

### Actores del Sistema

- **Paciente**: Recibe atención médica (ambulatoria, internado, UCI)
- **Médico**: Realiza consultas, diagnósticos y prescribe tratamientos
- **Enfermero**: Ejecuta tratamientos, registra signos vitales, monitorea pacientes
- **Farmacéutico**: Dispensa medicamentos, controla stock
- **Administrativo**: Gestiona facturación, admisión, registros
- **Sistema de Monitoreo**: Opera autónomamente en UCI, genera alertas críticas

### Flujo de Operaciones Típico

```
1. ADMISIÓN --> Paciente registrado con datos personales y obra social
2. CONSULTA --> Médico realiza diagnóstico y prescribe tratamiento
3. TRATAMIENTO --> Se aplica estrategia según tipo (Ambulatorio/Internación/UCI)
4. FARMACIA --> Dispensa medicamentos validando receta y stock
5. INTERNACIÓN --> Si requiere, se asigna cama y sala
6. MONITOREO UCI --> Sistema automático vigila signos vitales 24/7
7. ALERTAS --> Sistema detecta valores críticos y notifica personal
8. EVOLUCIÓN --> Personal médico registra evolución diaria
9. ALTA --> Paciente egresa con resumen de alta
10. FACTURACIÓN --> Se genera factura con cobertura de obra social
11. AUDITORÍA --> Todo queda registrado para trazabilidad
12. PERSISTENCIA --> Datos guardados para consultas futuras
```

---

## Características Principales

### Funcionalidades del Sistema

#### 1. Gestión de Pacientes

- **Creación dinámica** de 3 tipos de pacientes mediante Factory Pattern
    - **Paciente Ambulatorio**: Consultas externas, sin internación
    - **Paciente Internado**: Con cama asignada, tratamiento hospitalario
    - **Paciente UCI**: Cuidados intensivos, monitoreo continuo

- **Historia clínica completa**
    - Consultas con fechas y médicos tratantes
    - Diagnósticos históricos con códigos CIE-10
    - Tratamientos aplicados y medicamentos suministrados
    - Alergias y antecedentes familiares
    - Exportable para derivaciones

- **Signos vitales registrados**
    - Temperatura corporal (°C)
    - Presión arterial (sistólica/diastólica mmHg)
    - Frecuencia cardíaca (latidos/min)
    - Frecuencia respiratoria (respiraciones/min)
    - Saturación de oxígeno (%)

#### 2. Sistema de Monitoreo en Tiempo Real

- **Monitores en threads daemon** (patrón Observer)
    - Monitor de temperatura: lecturas cada 3 segundos
    - Monitor de presión arterial: lecturas cada 4 segundos
    - Monitor de frecuencia cardíaca: lecturas cada 2 segundos
    - Rangos: 35-42°C, 80-200/50-120 mmHg, 40-180 lpm

- **Sistema de alertas críticas automatizado**
    - Se activa cuando:
        - Temperatura < 36°C o > 38.5°C, O
        - Presión sistólica < 90 mmHg o > 180 mmHg, O
        - Frecuencia cardíaca < 50 lpm o > 120 lpm
    - Control cada 2.5 segundos
    - Notifica automáticamente a enfermero y médico de guardia

- **Eventos tipados**
    - EventoCritico inmutable con timestamp
    - Nivel de severidad (Advertencia, Crítico, Emergencia)
    - Personal notificado registrado
    - Tipo-seguro con Generics (Observable[float], Observable[tuple])

#### 3. Gestión de Personal Médico

- **Médicos con especialidad**
    - Matrícula profesional única
    - Especialidades: Cardiología, Traumatología, Pediatría, Neurología, etc.
    - Pacientes asignados
    - Turnos y guardias

- **Enfermeros con turnos rotativos**
    - Turnos: Mañana, Tarde, Noche
    - Sala asignada
    - Ratio enfermero/paciente controlado (1:2 en UCI, 1:4 en sala general)

- **Sistema de guardias 24/7**
    - Cobertura continua por especialidad
    - Sin solapamiento de guardias
    - Cronograma mensual automático

#### 4. Atención Médica

- **Consultas médicas**
    - Motivo de consulta
    - Diagnóstico preliminar y definitivo
    - Estado: Programada, En curso, Finalizada
    - Integración automática con historia clínica

- **Diagnósticos con CIE-10**
    - Código internacional de enfermedades
    - Gravedad: Leve, Moderado, Grave
    - Estado: Activo, Resuelto
    - Múltiples diagnósticos simultáneos

- **Tratamientos diferenciados** (Strategy Pattern)
    - **Ambulatorio**: 1-2 medicamentos, seguimiento semanal
    - **Internación**: 3-5 medicamentos, seguimiento diario, enfermería 24h
    - **Intensivo (UCI)**: 5-10 medicamentos, monitoreo continuo, equipo multidisciplinario

- **Recetas médicas**
    - Número único de receta
    - Múltiples medicamentos con dosis
    - Validez configurable (default 30 días)
    - Validación de matrícula del médico

#### 5. Farmacia Hospitalaria

- **Catálogo de medicamentos**
    - Código único
    - Nombre genérico y comercial
    - Tipos: Analgésico, Antibiótico, Antihipertensivo, etc.
    - Presentaciones: Comprimido, Jarabe, Inyectable, etc.
    - Concentración/dosis
    - Requiere receta (sí/no)

- **Control de stock inteligente**
    - Stock mínimo y máximo por medicamento
    - Alerta automática si stock < mínimo
    - Alerta de vencimientos próximos (30 días)
    - Registro de movimientos (entradas/salidas)
    - Control de lotes

- **Dispensación controlada**
    - Validación de receta médica obligatoria
    - Verificación de stock disponible
    - Actualización automática de inventario
    - Excepción si medicamento agotado
    - Comprobante de entrega

#### 6. Infraestructura Hospitalaria

- **Salas diferenciadas**
    - Internación General
    - UCI (Unidad de Cuidados Intensivos)
    - Quirófanos
    - Emergencias
    - Maternidad
    - Pediatría
    - Consultorios Externos

- **Control de camas**
    - Estados: Disponible, Ocupada, Mantenimiento
    - Asignación/liberación automática
    - Búsqueda de disponibles por sala
    - Excepción si cama no disponible

- **UCI especializada**
    - Capacidad: 8 camas (configurable)
    - Equipamiento crítico por cama obligatorio
    - Ratio enfermero/paciente 1:2
    - Nivel de complejidad (I, II, III)

- **Quirófanos con agenda**
    - Tipo de cirugía
    - Equipamiento quirúrgico
    - Reservas con fecha/hora
    - Control de disponibilidad

- **Equipamiento médico**
    - Código de inventario único
    - Ventiladores, monitores, bombas de infusión, etc.
    - Mantenimiento preventivo programado
    - Alertas de calibración
    - Historial de uso

#### 7. Administración y Facturación

- **Facturación diferenciada**
    - Consulta ambulatoria: $5,000
    - Internación general: $15,000/día
    - UCI: $45,000/día
    - Quirófano: $80,000/cirugía

- **Integración con obras sociales**
    - Cobertura automática según plan
    - Descuentos aplicados
    - Coseguro calculado

- **Auditoría completa**
    - Timestamp de cada operación
    - Usuario ejecutor
    - Acción realizada
    - Entidad afectada
    - Resultado (Éxito/Error)
    - Inmutable para trazabilidad

#### 8. Persistencia de Datos

- **Serialización con Pickle**
    - Guardado completo de RegistroHospitalario
    - Directorio configurable (default: `data/`)
    - Nombre de archivo: `registro_hospitalario.dat`

- **Recuperación de datos**
    - Lectura de registros persistidos
    - Validación de integridad
    - Manejo de excepciones específicas
    - Recuperación automática en caso de error

---

## Arquitectura del Sistema

### Principios Arquitectónicos

El sistema está diseñado siguiendo principios SOLID:

- **Single Responsibility**: Cada clase tiene una única razón para cambiar
    - Entidades: Solo contienen datos (DTOs)
    - Servicios: Solo contienen lógica de negocio
    - Patrones: Implementaciones aisladas y reutilizables

- **Open/Closed**: Abierto a extensión, cerrado a modificación
    - Nuevos tipos de pacientes: Agregar sin modificar factory existente
    - Nuevas estrategias de tratamiento: Implementar interfaz sin cambiar servicios
    - Nuevos monitores: Implementar Observable sin modificar sistema de alertas

- **Liskov Substitution**: Subtipos intercambiables
    - Todos los pacientes son Paciente (polimorfismo)
    - Todas las estrategias implementan TratamientoStrategy
    - Todos los monitores son Observable[T]

- **Interface Segregation**: Interfaces específicas
    - Observer[T]: Genérico para cualquier tipo de evento
    - TratamientoStrategy: Específico para tratamientos
    - PacienteFactory: Específico para creación de pacientes

- **Dependency Inversion**: Dependencias de abstracciones
    - Servicios dependen de Strategy (abstracción), no implementaciones
    - Factory retorna Paciente (interfaz), no tipos concretos
    - Alertas observan Observable (interfaz), no clases concretas

### Separación de Capas

```
+----------------------------------+
|        PRESENTACIÓN              |
|  (main.py - Demostración CLI)    |
+----------------------------------+
                |
                v
+----------------------------------+
|      SERVICIOS DE NEGOCIO        |
|  (TratamientoService, etc.)      |
+----------------------------------+
                |
                v
+----------------------------------+
|      SERVICIOS DE DOMINIO        |
|  (PacienteService, etc.)         |
+----------------------------------+
                |
                v
+----------------------------------+
|          ENTIDADES               |
|  (Paciente, Medico, Consulta)    |
+----------------------------------+
                |
                v
+----------------------------------+
|      PATRONES / UTILIDADES       |
|  (Factory, Strategy, Observer)   |
+----------------------------------+
```

### Inyección de Dependencias

El sistema utiliza inyección manual de dependencias:

```python
# Estrategia inyectada en factory
class TratamientoFactory:
    @staticmethod
    def _crear_intensivo(**kwargs):
        tratamiento = Tratamiento(...)
        # Inyección de estrategia
        tratamiento.set_estrategia(TratamientoIntensivo())
        return tratamiento

# Monitores inyectados en sistema de alertas
sistema_alertas = AlertaCriticaTask(
    monitor_temperatura=monitor_temp,  # Dependencia inyectada
    monitor_presion=monitor_presion,   # Dependencia inyectada
    monitor_frecuencia=monitor_fc,     # Dependencia inyectada
    paciente=paciente_uci,
    enfermero_cargo=enfermero,
    medico_guardia=medico
)
```

---

## Patrones de Diseño Implementados

### 1. SINGLETON Pattern

**Ubicación**: `python_hospital/patrones/singleton/registro_hospitalario.py`

**Problema que resuelve**:
- Garantizar una única instancia del registro hospitalario central
- Compartir estado entre todos los servicios del sistema
- Evitar múltiples registros inconsistentes
- Punto único de acceso a pacientes, médicos, salas, etc.

**Implementación**:
```python
from threading import Lock

class RegistroHospitalario:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:  # Thread-safe double-checked locking
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._inicializar()
        return cls._instance

    def _inicializar(self):
        self._pacientes = {}
        self._medicos = {}
        self._enfermeros = {}
        self._salas = {}
        self._historias_clinicas = {}

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls()
        return cls._instance
```

**Uso en el sistema**:
```python
# Todos los servicios comparten el mismo registro
registro1 = RegistroHospitalario.get_instance()
registro2 = RegistroHospitalario()

assert registro1 is registro2  # True - misma instancia
```

**Ventajas**:
- Thread-safe mediante Lock
- Inicialización perezosa (lazy initialization)
- Punto único de control
- Estado compartido consistente

---

### 2. FACTORY METHOD Pattern (Pacientes)

**Ubicación**: `python_hospital/patrones/factory/paciente_factory.py`

**Problema que resuelve**:
- Creación de pacientes sin conocer clases concretas
- Encapsulación de lógica de construcción compleja
- Extensibilidad para nuevos tipos de pacientes
- Centralización de validaciones

**Implementación**:
```python
class PacienteFactory:
    @staticmethod
    def crear_paciente(tipo: str, **kwargs) -> Paciente:
        factories = {
            "Ambulatorio": PacienteFactory._crear_ambulatorio,
            "Internado": PacienteFactory._crear_internado,
            "UCI": PacienteFactory._crear_uci
        }

        if tipo not in factories:
            raise ValueError(f"Tipo de paciente desconocido: {tipo}")

        return factories[tipo](**kwargs)

    @staticmethod
    def _crear_ambulatorio(**kwargs) -> PacienteAmbulatorio:
        from python_hospital.entidades.pacientes.paciente_ambulatorio import PacienteAmbulatorio
        return PacienteAmbulatorio(
            dni=kwargs['dni'],
            nombre=kwargs['nombre'],
            fecha_nacimiento=kwargs['fecha_nacimiento'],
            tipo_sangre=kwargs['tipo_sangre'],
            obra_social=kwargs.get('obra_social')
        )

    @staticmethod
    def _crear_uci(**kwargs) -> PacienteUCI:
        from python_hospital.entidades.pacientes.paciente_uci import PacienteUCI
        return PacienteUCI(
            dni=kwargs['dni'],
            nombre=kwargs['nombre'],
            fecha_nacimiento=kwargs['fecha_nacimiento'],
            tipo_sangre=kwargs['tipo_sangre'],
            obra_social=kwargs.get('obra_social'),
            fecha_ingreso=kwargs['fecha_ingreso'],
            diagnostico_ingreso=kwargs['diagnostico_ingreso'],
            nivel_gravedad=kwargs['nivel_gravedad'],
            requiere_ventilacion=kwargs.get('requiere_ventilacion', False)
        )
```

**Uso en el sistema**:
```python
# Cliente NO conoce clases concretas
paciente = PacienteFactory.crear_paciente(
    tipo="UCI",
    dni=38555666,
    nombre="Carlos Gómez",
    fecha_nacimiento=date(1975, 3, 10),
    tipo_sangre=TipoSangre.AB_POSITIVO,
    fecha_ingreso=date.today(),
    diagnostico_ingreso="Insuficiencia respiratoria aguda",
    nivel_gravedad=8,
    requiere_ventilacion=True
)
# Retorna Paciente (interfaz), no PacienteUCI (concreto)
```

**Ventajas**:
- Código cliente independiente de clases concretas
- Fácil agregar nuevos tipos de pacientes
- Validación centralizada
- NO usa lambdas (métodos estáticos dedicados)

---

### 3. FACTORY METHOD Pattern (Tratamientos)

**Ubicación**: `python_hospital/patrones/factory/tratamiento_factory.py`

**Problema que resuelve**:
- Creación de tratamientos con estrategias inyectadas
- Acoplamiento de Factory con Strategy Pattern
- Construcción compleja de objetos con dependencias

**Implementación**:
```python
class TratamientoFactory:
    @staticmethod
    def crear_tratamiento(tipo: str, **kwargs) -> Tratamiento:
        factories = {
            "Ambulatorio": TratamientoFactory._crear_ambulatorio,
            "Internacion": TratamientoFactory._crear_internacion,
            "Intensivo": TratamientoFactory._crear_intensivo
        }

        if tipo not in factories:
            raise ValueError(f"Tipo de tratamiento desconocido: {tipo}")

        return factories[tipo](**kwargs)

    @staticmethod
    def _crear_intensivo(**kwargs) -> Tratamiento:
        from python_hospital.entidades.atencion.tratamiento import Tratamiento
        from python_hospital.patrones.strategy.tratamiento_intensivo import TratamientoIntensivo
        
        tratamiento = Tratamiento(
            descripcion=kwargs['descripcion'],
            paciente=kwargs['paciente'],
            medico=kwargs['medico']
        )
        # Inyectar estrategia intensiva
        tratamiento.set_estrategia(TratamientoIntensivo())
        return tratamiento
```

**Uso en el sistema**:
```python
# Factory crea tratamiento con Strategy ya inyectada
tratamiento = TratamientoFactory.crear_tratamiento(
    tipo="Intensivo",
    descripcion="Soporte ventilatorio y antibióticos IV",
    paciente=paciente_uci,
    medico=medico_intensivista
)

# Strategy ya está inyectada, lista para usar
tratamiento_service.iniciar_tratamiento(tratamiento)
```

---

### 4. OBSERVER Pattern

**Ubicación**: `python_hospital/patrones/observer/`

**Problema que resuelve**:
- Notificación automática a múltiples observadores
- Desacoplamiento entre sensores y consumidores
- Sistema de eventos tipo-seguro con Generics
- Monitoreo en tiempo real sin polling

**Implementación**:
```python
from typing import Generic, TypeVar, List
from abc import ABC, abstractmethod

T = TypeVar('T')

class Observer(Generic[T], ABC):
    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """Método llamado cuando Observable notifica."""
        pass

class Observable(Generic[T], ABC):
    def __init__(self):
        self._observadores: List[Observer[T]] = []

    def agregar_observador(self, observador: Observer[T]) -> None:
        if observador not in self._observadores:
            self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        for observador in self._observadores:
            observador.actualizar(evento)
```

**Uso en el sistema**:
```python
# Monitor es Observable[float]
class MonitorTemperaturaTask(threading.Thread, Observable[float]):
    def run(self):
        while not self._detenido.is_set():
            temperatura = self._leer_temperatura()
            # Notifica a todos los observadores
            self.notificar_observadores(temperatura)
            time.sleep(INTERVALO_MONITOR_TEMPERATURA)

# Sistema de alertas es Observer[float]
class AlertaCriticaTask(Observer[float]):
    def actualizar(self, evento: float) -> None:
        # Recibe notificación automáticamente
        self._ultima_temperatura = evento
        self._evaluar_alerta()
```

**Ventajas**:
- Tipo-seguro con Generics (Observable[float], Observable[tuple], etc.)
- Desacoplamiento total entre monitores y alertas
- Múltiples observadores permitidos
- Notificación automática en tiempo real

---

### 5. STRATEGY Pattern

**Ubicación**: `python_hospital/patrones/strategy/`

**Problema que resuelve**:
- Algoritmos de tratamiento intercambiables
- Eliminar condicionales tipo if/else
- Permitir cambios de estrategia en tiempo de ejecución
- Protocolos diferenciados por tipo de paciente

**Implementación**:
```python
from abc import ABC, abstractmethod

class TratamientoStrategy(ABC):
    @abstractmethod
    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        pass

    @abstractmethod
    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        pass

    @abstractmethod
    def obtener_frecuencia_seguimiento(self) -> str:
        pass

# Estrategia 1: Ambulatorio
class TratamientoAmbulatorio(TratamientoStrategy):
    def aplicar_tratamiento(self, tratamiento):
        print("Protocolo: Seguimiento semanal en consultorio")
        if not self.validar_medicamentos(tratamiento):
            raise ValueError("Cantidad de medicamentos fuera de protocolo")
        # 1-2 medicamentos, control semanal

    def validar_medicamentos(self, tratamiento):
        cantidad = len(tratamiento.get_medicamentos())
        return 1 <= cantidad <= 2

    def obtener_frecuencia_seguimiento(self):
        return "Semanal"

# Estrategia 2: Intensivo (UCI)
class TratamientoIntensivo(TratamientoStrategy):
    def aplicar_tratamiento(self, tratamiento):
        print("Protocolo: Monitoreo continuo 24/7, equipo multidisciplinario")
        if not self.validar_medicamentos(tratamiento):
            raise ValueError("Cantidad de medicamentos fuera de protocolo")
        # 5-10 medicamentos, monitoreo continuo

    def validar_medicamentos(self, tratamiento):
        cantidad = len(tratamiento.get_medicamentos())
        return 5 <= cantidad <= 10

    def obtener_frecuencia_seguimiento(self):
        return "Continuo"
```

**Uso en el sistema**:
```python
# Inyección de estrategia en factory (ver patrón Factory)
# TratamientoFactory inyecta la estrategia apropiada

# Servicio delega a estrategia
class TratamientoService:
    def iniciar_tratamiento(self, tratamiento: Tratamiento) -> None:
        estrategia = tratamiento.get_estrategia()
        # Delegación al algoritmo
        estrategia.aplicar_tratamiento(tratamiento)
```

**Ventajas**:
- Algoritmos intercambiables sin modificar código cliente
- Sin condicionales if/elif
- Testeable independientemente
- Protocolos claros por tipo de atención

---

## Requisitos del Sistema

### Requisitos de Software

- **Python 3.13** o superior
- **Sistema Operativo**: Windows, Linux, macOS
- **Módulos Estándar**: Solo biblioteca estándar de Python (sin dependencias externas)

### Requisitos de Hardware

- **RAM**: Mínimo 512 MB
- **Disco**: 100 MB libres
- **Procesador**: Cualquier procesador moderno (1 GHz+)

---

## Instalación

### 1. Clonar el Repositorio

```bash
git clone https://github.com/usuario/python-hospital.git
cd python-hospital
```

### 2. Crear Entorno Virtual

#### Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

#### Linux/macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Verificar Instalación

```bash
python --version
# Debe mostrar Python 3.13 o superior
```

### 4. Ejecutar Sistema

```bash
python main.py
```

**Salida esperada**:
```
======================================================================
     SISTEMA DE GESTIÓN HOSPITALARIA - PATRONES DE DISEÑO
======================================================================

----------------------------------------------------------------------
  PATRÓN SINGLETON: Inicializando registro hospitalario
----------------------------------------------------------------------
[OK] Ambas referencias apuntan a la misma instancia

1. Configurando personal médico y enfermería...
[OK] Personal médico registrado

2. Configurando salas y camas...
[OK] Infraestructura configurada

----------------------------------------------------------------------
  PATRÓN FACTORY METHOD: Creación de paciente UCI
----------------------------------------------------------------------
[OK] Paciente UCI creado: Carlos Gómez
     DNI: 38555666
     Nivel de gravedad: 8/10

----------------------------------------------------------------------
  PATRÓN FACTORY + STRATEGY: Tratamiento intensivo
----------------------------------------------------------------------
[OK] Tratamiento intensivo creado con Strategy inyectada

Iniciando tratamiento (Strategy Pattern en acción):
Iniciando tratamiento intensivo: Soporte ventilatorio y antibióticos IV
Protocolo: Monitoreo continuo 24/7, equipo multidisciplinario
  - Infusión continua: Vancomicina
  - Infusión continua: Ceftriaxona
  ...

----------------------------------------------------------------------
  PATRÓN OBSERVER: Sistema de monitoreo de signos vitales
----------------------------------------------------------------------
Iniciando monitores (Observable) en threads daemon...
[OK] Monitores iniciados:
     - Monitor temperatura: cada 3.0s
     - Monitor presión: cada 4.0s
     - Monitor frecuencia: cada 2.0s
     - Sistema alertas: evaluación cada 2.5s

Monitoreando signos vitales por 20 segundos...
(Observa las notificaciones del patrón Observer)

[Monitor Temperatura] Lectura: 37.2°C
[Monitor Presión] Lectura: 125/80 mmHg
[Monitor Frecuencia] Lectura: 78 lpm
...

----------------------------------------------------------------------
  GRACEFUL SHUTDOWN: Deteniendo sistema de monitoreo
----------------------------------------------------------------------
[OK] Todos los threads finalizaron correctamente

======================================================================
              EJEMPLO COMPLETADO EXITOSAMENTE
======================================================================
  [OK] SINGLETON   - RegistroHospitalario (instancia única)
  [OK] FACTORY     - PacienteFactory, TratamientoFactory
  [OK] OBSERVER    - Monitores y sistema de alertas
  [OK] STRATEGY    - Tratamientos diferenciados
======================================================================
```

---

## Uso del Sistema

### Ejemplo Básico: Consulta Ambulatoria

```python
from python_hospital.patrones.factory.paciente_factory import PacienteFactory
from python_hospital.servicios.atencion.consulta_service import ConsultaService
from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
from datetime import date

# 1. Crear paciente ambulatorio (usa Factory Method)
paciente = PacienteFactory.crear_paciente(
    tipo="Ambulatorio",
    dni=43888734,
    nombre="Juan Pérez",
    fecha_nacimiento=date(1990, 5, 15),
    tipo_sangre=TipoSangre.O_POSITIVO
)

# 2. Crear consulta médica
consulta_service = ConsultaService()
consulta = consulta_service.crear_consulta(
    paciente=paciente,
    medico=medico_cardiologo,
    motivo="Dolor de pecho intermitente",
    fecha=date.today()
)

# 3. Finalizar con diagnóstico
consulta_service.finalizar_consulta(
    consulta=consulta,
    diagnostico="Angina de pecho estable",
    tratamiento="Reposo y medicación antihipertensiva"
)
```

### Ejemplo: Internación en UCI con Monitoreo

```python
from python_hospital.monitoreo.sensores.monitor_temperatura_task import MonitorTemperaturaTask
from python_hospital.monitoreo.sensores.monitor_presion_task import MonitorPresionTask
from python_hospital.monitoreo.sensores.monitor_frecuencia_task import MonitorFrecuenciaTask
from python_hospital.monitoreo.control.alerta_critica_task import AlertaCriticaTask

# 1. Crear paciente UCI (usa Factory Method)
paciente_uci = PacienteFactory.crear_paciente(
    tipo="UCI",
    dni=38555666,
    nombre="Carlos Gómez",
    fecha_nacimiento=date(1975, 3, 10),
    tipo_sangre=TipoSangre.AB_POSITIVO,
    fecha_ingreso=date.today(),
    diagnostico_ingreso="Insuficiencia respiratoria aguda",
    nivel_gravedad=8,
    requiere_ventilacion=True
)

# 2. Crear tratamiento intensivo (usa Factory + Strategy)
from python_hospital.patrones.factory.tratamiento_factory import TratamientoFactory

tratamiento = TratamientoFactory.crear_tratamiento(
    tipo="Intensivo",
    descripcion="Soporte ventilatorio y antibióticos IV",
    paciente=paciente_uci,
    medico=medico_intensivista
)

# 3. Iniciar tratamiento (ejecuta TratamientoIntensivo Strategy)
tratamiento_service.iniciar_tratamiento(tratamiento)

# 4. Iniciar monitoreo continuo (usa Observer Pattern)
# Crear monitores (Observable)
monitor_temp = MonitorTemperaturaTask(paciente_uci)
monitor_presion = MonitorPresionTask(paciente_uci)
monitor_fc = MonitorFrecuenciaTask(paciente_uci)

# Crear sistema de alertas (Observer)
sistema_alertas = AlertaCriticaTask(
    monitor_temperatura=monitor_temp,
    monitor_presion=monitor_presion,
    monitor_frecuencia=monitor_fc,
    paciente=paciente_uci,
    enfermero_cargo=enfermero_uci,
    medico_guardia=medico_intensivista
)

# Iniciar threads daemon
monitor_temp.start()
monitor_presion.start()
monitor_fc.start()
sistema_alertas.start()

# 5. Sistema funciona automáticamente
time.sleep(30)  # Monitorear por 30 segundos

# 6. Detener sistema de forma segura (Graceful Shutdown)
monitor_temp.detener()
monitor_presion.detener()
monitor_fc.detener()
sistema_alertas.detener()

monitor_temp.join(timeout=2.0)
monitor_presion.join(timeout=2.0)
monitor_fc.join(timeout=2.0)
sistema_alertas.join(timeout=2.0)
```

### Ejemplo: Dispensación de Medicamentos

```python
from python_hospital.servicios.farmacia.administracion_service import AdministracionService

# 1. Crear receta médica
receta = RecetaMedica(
    numero_receta="R-2025-0001",
    fecha_emision=date.today(),
    paciente=paciente,
    medico=medico_cardiologo,
    validez_dias=30
)

receta.agregar_medicamento(
    medicamento=atenolol,
    dosis="50mg cada 24 horas",
    duracion="30 días"
)

# 2. Dispensar en farmacia
admin_service = AdministracionService()

try:
    dispensacion = admin_service.dispensar_receta(
        receta=receta,
        farmaceutico=farmaceutico
    )
    print("Medicamentos dispensados correctamente")
except MedicamentoAgotadoException as e:
    print(f"Error: {e.get_user_message()}")
    print(f"Medicamento: {e.get_medicamento()}")
```

### Ejemplo: Persistencia de Datos

```python
from python_hospital.servicios.administreacion.persistencia_service import PersistenciaService
from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario

# Obtener registro hospitalario (Singleton)
registro = RegistroHospitalario.get_instance()

# Persistir registro completo
persistencia_service = PersistenciaService()
persistencia_service.persistir_registro(registro)
# Crea archivo: data/registro_hospitalario.dat

# Recuperar registro en próxima ejecución
registro_leido = PersistenciaService.leer_registro()
print(f"Pacientes recuperados: {len(registro_leido.get_pacientes())}")
```

---

## Estructura del Proyecto

```
PythonHospital/
│
├── main.py                          # Punto de entrada del sistema
├── constantes.py                    # Constantes centralizadas del sistema
├── README.md                        # Este archivo
├── USER_STORIES.md                  # Historias de usuario detalladas
├── requirements.txt                 # Dependencias (vacío - solo stdlib)
├── .gitignore                       # Archivos ignorados por git
│
├── .venv/                           # Entorno virtual Python
│
├── data/                            # Datos persistidos (archivos .dat)
│
├── python_hospital/                 # Paquete principal
│   │
│   ├── __init__.py
│   │
│   ├── entidades/                   # Objetos de dominio (DTOs)
│   │   ├── __init__.py
│   │   │
│   │   ├── pacientes/               # Gestión de pacientes
│   │   │   ├── __init__.py
│   │   │   ├── paciente.py                    # Clase base abstracta
│   │   │   ├── paciente_ambulatorio.py        # Paciente ambulatorio
│   │   │   ├── paciente_internado.py          # Paciente internado
│   │   │   ├── paciente_uci.py                # Paciente UCI
│   │   │   ├── tipo_sangre.py                 # Enum tipos de sangre
│   │   │   ├── obra_social.py                 # Obra social del paciente
│   │   │   └── signos_vitales.py              # Signos vitales
│   │   │
│   │   ├── personal/                # Personal médico y de enfermería
│   │   │   ├── __init__.py
│   │   │   ├── medico.py                      # Médico
│   │   │   ├── enfermero.py                   # Enfermero
│   │   │   ├── especialidad.py                # Enum especialidades
│   │   │   ├── matricula_profesional.py       # Matrícula profesional
│   │   │   ├── turno.py                       # Enum turnos
│   │   │   └── guardia.py                     # Guardias médicas
│   │   │
│   │   ├── atencion/                # Atención médica
│   │   │   ├── __init__.py
│   │   │   ├── consulta.py                    # Consulta médica
│   │   │   ├── diagnostico.py                 # Diagnóstico
│   │   │   ├── tratamiento.py                 # Tratamiento
│   │   │   ├── internacion.py                 # Internación
│   │   │   ├── receta_medica.py               # Receta médica
│   │   │   └── estado_atencion.py             # Enum estados
│   │   │
│   │   ├── farmacia/                # Farmacia hospitalaria
│   │   │   ├── __init__.py
│   │   │   ├── medicamento.py                 # Medicamento
│   │   │   ├── tipo_medicamento.py            # Enum tipos
│   │   │   ├── presentacion.py                # Enum presentaciones
│   │   │   ├── stock_farmacia.py              # Stock de medicamentos
│   │   │   └── administracion.py              # Administración/dispensación
│   │   │
│   │   ├── infraestructura/         # Infraestructura hospitalaria
│   │   │   ├── __init__.py
│   │   │   ├── sala.py                        # Sala hospitalaria
│   │   │   ├── tipo_sala.py                   # Enum tipos de sala
│   │   │   ├── cama.py                        # Cama
│   │   │   ├── uci.py                         # UCI
│   │   │   ├── quirofano.py                   # Quirófano
│   │   │   └── equipamiento_medico.py         # Equipamiento
│   │   │
│   │   └── administracion/          # Administración
│   │       ├── __init__.py
│   │       ├── historia_clinica.py            # Historia clínica
│   │       ├── facturacion.py                 # Facturación
│   │       ├── auditoria.py                   # Auditoría
│   │       └── registro_internacion.py        # Registro internación
│   │
│   ├── servicios/                   # Lógica de negocio
│   │   ├── __init__.py
│   │   │
│   │   ├── pacientes/               # Servicios de pacientes
│   │   │   ├── __init__.py
│   │   │   ├── paciente_service.py            # Servicio pacientes
│   │   │   ├── historia_clinica_service.py    # Servicio historia clínica
│   │   │   └── signos_vitales_service.py      # Servicio signos vitales
│   │   │
│   │   ├── personal/                # Servicios de personal
│   │   │   ├── __init__.py
│   │   │   ├── medico_service.py              # Servicio médicos
│   │   │   ├── enfermero_service.py           # Servicio enfermeros
│   │   │   └── guardia_service.py             # Servicio guardias
│   │   │
│   │   ├── atencion/                # Servicios de atención
│   │   │   ├── __init__.py
│   │   │   ├── consulta_service.py            # Servicio consultas
│   │   │   ├── internacion_service.py         # Servicio internación
│   │   │   └── tratamiento_service.py         # Servicio tratamientos
│   │   │
│   │   ├── farmacia/                # Servicios de farmacia
│   │   │   ├── __init__.py
│   │   │   ├── medicamento_service.py         # Servicio medicamentos
│   │   │   ├── stock_service.py               # Servicio stock
│   │   │   └── administracion_service.py      # Servicio dispensación
│   │   │
│   │   ├── infraestructura/         # Servicios de infraestructura
│   │   │   ├── __init__.py
│   │   │   ├── sala_service.py                # Servicio salas
│   │   │   ├── cama_service.py                # Servicio camas
│   │   │   └── equipamiento_service.py        # Servicio equipamiento
│   │   │
│   │   └── administreacion/         # Servicios administrativos
│   │       ├── __init__.py
│   │       ├── registro_service.py            # Servicio registro
│   │       ├── facturacion_service.py         # Servicio facturación
│   │       └── persistencia_service.py        # Servicio persistencia
│   │
│   ├── patrones/                    # Implementaciones de patrones
│   │   ├── __init__.py
│   │   │
│   │   ├── singleton/               # Patrón Singleton
│   │   │   ├── __init__.py
│   │   │   └── registro_hospitalario.py       # Registro único
│   │   │
│   │   ├── factory/                 # Patrón Factory Method
│   │   │   ├── __init__.py
│   │   │   ├── paciente_factory.py            # Factory de pacientes
│   │   │   └── tratamiento_factory.py         # Factory de tratamientos
│   │   │
│   │   ├── observer/                # Patrón Observer
│   │   │   ├── __init__.py
│   │   │   ├── observable.py                  # Clase Observable[T]
│   │   │   ├── observer.py                    # Interfaz Observer[T]
│   │   │   └── evento_critico.py              # Evento crítico
│   │   │
│   │   └── strategy/                # Patrón Strategy
│   │       ├── __init__.py
│   │       ├── tratamiento_strategy.py        # Interfaz Strategy
│   │       ├── tratamiento_ambulatorio.py     # Strategy ambulatorio
│   │       ├── tratamiento_internacion.py     # Strategy internación
│   │       └── tratamiento_intensivo.py       # Strategy UCI
│   │
│   ├── monitoreo/                   # Sistema de monitoreo UCI
│   │   ├── __init__.py
│   │   │
│   │   ├── sensores/                # Sensores (Observable)
│   │   │   ├── __init__.py
│   │   │   ├── monitor_temperatura_task.py    # Monitor temperatura
│   │   │   ├── monitor_presion_task.py        # Monitor presión
│   │   │   └── monitor_frecuencia_task.py     # Monitor frecuencia
│   │   │
│   │   └── control/                 # Control (Observer)
│   │       ├── __init__.py
│   │       └── alerta_critica_task.py         # Sistema de alertas
│   │
│   ├── excepciones/                 # Excepciones personalizadas
│   │   ├── __init__.py
│   │   ├── hospital_exception.py              # Excepción base
│   │   ├── paciente_exception.py              # Excepciones paciente
│   │   ├── cama_no_disponible_exception.py    # Sin camas
│   │   ├── medicamento_agotado_exception.py   # Sin stock
│   │   ├── credencial_invalida_exception.py   # Credenciales
│   │   └── persistencia_exception.py          # Errores de persistencia
│   │
│   └── utils/                       # Utilidades
│       ├── __init__.py
│       ├── validadores.py                     # Validaciones comunes
│       ├── formateadores.py                   # Formateo de datos
│       └── generadores.py                     # Generadores de datos
```

---

## Módulos del Sistema

### Módulo: `entidades`

**Responsabilidad**: Objetos de dominio puros (DTOs - Data Transfer Objects)

**Características**:
- Solo contienen datos y getters/setters
- NO contienen lógica de negocio
- Campos privados con encapsulación
- Validaciones básicas en setters

**Clases principales**:
- `Paciente`: Clase base abstracta para todos los pacientes
- `PacienteAmbulatorio`: Paciente de consulta externa
- `PacienteInternado`: Paciente con cama asignada
- `PacienteUCI`: Paciente en cuidados intensivos
- `Medico`: Médico con especialidad y matrícula
- `Enfermero`: Enfermero con turno asignado
- `Consulta`: Consulta médica
- `Tratamiento`: Tratamiento con estrategia
- `Medicamento`: Medicamento del catálogo
- `Sala`: Sala hospitalaria
- `Cama`: Cama con estados

---

### Módulo: `servicios`

**Responsabilidad**: Lógica de negocio del sistema

**Características**:
- Servicios sin estado (stateless)
- Operaciones sobre entidades
- Orquestación de patrones
- Validaciones de negocio

**Servicios principales**:
- `PacienteService`: Registrar, buscar, actualizar pacientes
- `ConsultaService`: Crear, finalizar consultas
- `TratamientoService`: Iniciar, aplicar tratamientos (usa Strategy)
- `InternacionService`: Internar, dar alta pacientes
- `MedicamentoService`: Gestión de catálogo
- `StockService`: Control de inventario, alertas
- `AdministracionService`: Dispensación de medicamentos
- `FacturacionService`: Generar facturas
- `PersistenciaService`: Guardar/recuperar registros

---

### Módulo: `patrones`

**Responsabilidad**: Implementaciones de patrones de diseño

**Patrones incluidos**:
1. **Singleton**: `RegistroHospitalario` - Instancia única del registro central
2. **Factory Method**: `PacienteFactory` - Creación de tipos de pacientes
3. **Factory Method**: `TratamientoFactory` - Creación de tratamientos con estrategias
4. **Observer**: `Observable[T]` / `Observer[T]` - Sistema de eventos genéricos
5. **Strategy**: `TratamientoStrategy` + 3 implementaciones

---

### Módulo: `monitoreo`

**Responsabilidad**: Sistema de monitoreo en tiempo real con threads

**Componentes**:
- **Sensores** (Observable):
    - `MonitorTemperaturaTask`: Lee temperatura cada 3s
    - `MonitorPresionTask`: Lee presión cada 4s
    - `MonitorFrecuenciaTask`: Lee frecuencia cada 2s

- **Control** (Observer):
    - `AlertaCriticaTask`: Observa sensores y genera alertas críticas

**Modelo de threading**:
- Threads daemon (finalizan con main)
- Graceful shutdown con `threading.Event`
- Timeouts configurables
- Notificaciones automáticas (patrón Observer)

---

### Módulo: `excepciones`

**Responsabilidad**: Excepciones de dominio específicas

**Jerarquía**:
```
HospitalException (base)
  ├── PacienteException
  ├── CamaNoDisponibleException
  ├── MedicamentoAgotadoException
  ├── CredencialInvalidaException
  └── PersistenciaException
```

**Características**:
- Mensajes separados: usuario vs técnico
- Contexto específico del error
- Causas encadenadas
- Datos adicionales (medicamento agotado, cama solicitada, etc.)

---

## Documentación Técnica

### Convenciones de Código

#### PEP 8 Compliance (100%)

- **Nombres de variables**: `snake_case`
- **Nombres de clases**: `PascalCase`
- **Constantes**: `UPPER_SNAKE_CASE` en `constantes.py`
- **Privados**: Prefijo `_nombre`
- **Líneas**: Máximo 120 caracteres

#### Docstrings (Google Style)

```python
def metodo(self, parametro: str) -> int:
    """
    Descripción breve del método.

    Args:
        parametro: Descripción del parámetro

    Returns:
        Descripción del valor de retorno

    Raises:
        ValueError: Cuando ocurre validación
        HospitalException: Error de dominio
    """
```

#### Type Hints

```python
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from modulo import Clase  # Evita imports circulares

def metodo(self, lista: List[int]) -> Optional[str]:
    pass
```

### Configuración de Constantes

Todas las constantes en `constantes.py`:

```python
# === INTERVALOS DE MONITOREO (segundos) ===
INTERVALO_MONITOR_TEMPERATURA = 3.0
INTERVALO_MONITOR_PRESION = 4.0
INTERVALO_MONITOR_FRECUENCIA = 2.0
INTERVALO_EVALUACION_ALERTAS = 2.5

# === RANGOS DE SIGNOS VITALES ===
# Temperatura
TEMPERATURA_MIN = 35.0  # °C
TEMPERATURA_MAX = 42.0  # °C
TEMPERATURA_CRITICA_BAJA = 36.0  # °C
TEMPERATURA_CRITICA_ALTA = 38.5  # °C

# Presión Arterial
PRESION_SISTOLICA_MIN = 80  # mmHg
PRESION_SISTOLICA_MAX = 200  # mmHg
PRESION_SISTOLICA_CRITICA = 90  # mmHg (hipotensión)
PRESION_SISTOLICA_CRITICA_ALTA = 180  # mmHg (hipertensión)

# Frecuencia Cardíaca
FRECUENCIA_MIN = 40  # latidos/min
FRECUENCIA_MAX = 180  # latidos/min
FRECUENCIA_CRITICA_BAJA = 50  # latidos/min
FRECUENCIA_CRITICA_ALTA = 120  # latidos/min

# === TRATAMIENTOS ===
MIN_MEDICAMENTOS_AMBULATORIO = 1
MAX_MEDICAMENTOS_AMBULATORIO = 2
MIN_MEDICAMENTOS_INTERNACION = 3
MAX_MEDICAMENTOS_INTERNACION = 5
MIN_MEDICAMENTOS_UCI = 5
MAX_MEDICAMENTOS_UCI = 10

# === FACTURACIÓN ===
TARIFA_CONSULTA_AMBULATORIA = 5000.00
TARIFA_INTERNACION_GENERAL = 15000.00  # por día
TARIFA_UCI = 45000.00  # por día

# === CAPACIDADES ===
CAMAS_POR_SALA_GENERAL = 6
CAMAS_POR_UCI = 8
RATIO_ENFERMERO_PACIENTE_UCI = 2
RATIO_ENFERMERO_PACIENTE_GENERAL = 4

# === PERSISTENCIA ===
DIRECTORIO_DATA = "data"
NOMBRE_ARCHIVO_REGISTRO = "registro_hospitalario.dat"

# === THREADING ===
THREAD_JOIN_TIMEOUT = 2.0  # segundos
```

**Regla**: NUNCA hardcodear valores mágicos en el código.

### Manejo de Excepciones

```python
from python_hospital.excepciones.medicamento_agotado_exception import MedicamentoAgotadoException
from python_hospital.excepciones.cama_no_disponible_exception import CamaNoDisponibleException

# Ejemplo 1: Medicamento agotado
try:
    admin_service.dispensar_receta(receta, farmaceutico)
except MedicamentoAgotadoException as e:
    print(e.get_user_message())
    print(f"Medicamento: {e.get_medicamento()}")
    print(f"Stock actual: {e.get_stock_actual()}")

# Ejemplo 2: Cama no disponible
try:
    internacion_service.asignar_cama(paciente, cama, sala)
except CamaNoDisponibleException as e:
    print(e.get_user_message())
    print(f"Cama: {e.get_cama()}")
    print(f"Estado: {e.get_estado_cama()}")
```

---

## Testing y Validación

### Ejecución del Sistema Completo

El archivo `main.py` contiene un test de integración completo que valida:

1. [x] Patrón Singleton - Instancia única compartida
2. [x] Patrón Factory - Creación de 3 tipos de pacientes
3. [x] Patrón Factory - Creación de 3 tipos de tratamientos
4. [x] Patrón Observer - Monitores y notificaciones
5. [x] Patrón Strategy - Tratamientos diferenciados
6. [x] Sistema de monitoreo en tiempo real (3 threads)
7. [x] Sistema de alertas críticas automáticas
8. [x] Graceful shutdown de threads
9. [x] Gestión de personal médico
10. [x] Infraestructura hospitalaria
11. [x] Farmacia con dispensación
12. [x] Facturación con obra social
13. [x] Persistencia y recuperación
14. [x] Auditoría completa

### Validación Manual

```bash
python main.py
```

**Criterios de éxito**:
- No errores de importación
- No excepciones no controladas
- Mensaje final: `EJEMPLO COMPLETADO EXITOSAMENTE`
- Archivo creado: `data/registro_hospitalario.dat`
- Monitores inician y detienen correctamente
- Alertas se generan ante valores críticos

### Casos de Prueba

#### Caso 1: Cama No Disponible
```python
# Intentar asignar cama ocupada
try:
    internacion_service.asignar_cama(paciente, cama_ocupada, sala)
except CamaNoDisponibleException as e:
    assert e.get_estado_cama() == "Ocupada"
    assert "no disponible" in e.get_user_message().lower()
```

#### Caso 2: Medicamento Agotado
```python
# Dispensar medicamento sin stock
medicamento.set_stock(0)
try:
    admin_service.dispensar_receta(receta, farmaceutico)
except MedicamentoAgotadoException as e:
    assert e.get_stock_actual() == 0
    assert "agotado" in e.get_user_message().lower()
```

#### Caso 3: Alerta Crítica
```python
# Simular temperatura crítica
signos = SignosVitales(
    temperatura=39.5,  # Crítico
    presion_sistolica=120,
    presion_diastolica=80,
    frecuencia_cardiaca=75
)

# Sistema debe generar alerta
assert sistema_alertas.detectar_critico(signos) == True
```

#### Caso 4: Tratamiento con Medicamentos Fuera de Protocolo
```python
# Tratamiento ambulatorio con 5 medicamentos (protocolo: 1-2)
tratamiento_ambulatorio = TratamientoFactory.crear_tratamiento(
    tipo="Ambulatorio",
    descripcion="Tratamiento",
    paciente=paciente,
    medico=medico
)

# Agregar 5 medicamentos
for i in range(5):
    tratamiento.agregar_medicamento(medicamento)

# Debe lanzar excepción al iniciar
try:
    tratamiento_service.iniciar_tratamiento(tratamiento_ambulatorio)
except ValueError as e:
    assert "protocolo" in str(e).lower()
```

---

## Contribución

### Cómo Agregar un Nuevo Tipo de Paciente

#### Paso 1: Definir Constantes

En `constantes.py`:
```python
# Constantes del nuevo tipo de paciente
CAMAS_POR_DIALISIS = 4
RATIO_ENFERMERO_PACIENTE_DIALISIS = 1
```

#### Paso 2: Crear Entidad

En `entidades/pacientes/paciente_dialisis.py`:
```python
from python_hospital.entidades.pacientes.paciente import Paciente
from python_hospital.constantes import CAMAS_POR_DIALISIS

class PacienteDialisis(Paciente):
    """Entidad Paciente en Diálisis - solo datos."""

    def __init__(self, dni: int, nombre: str, apellido: str, 
                 tipo_dialisis: str, frecuencia_semanal: int):
        super().__init__(dni, nombre, apellido)
        self._tipo_dialisis = tipo_dialisis
        self._frecuencia_semanal = frecuencia_semanal
        self._maquina_asignada = None

    def get_tipo_dialisis(self) -> str:
        return self._tipo_dialisis

    def set_tipo_dialisis(self, tipo_dialisis: str) -> None:
        self._tipo_dialisis = tipo_dialisis

    def get_frecuencia_semanal(self) -> int:
        return self._frecuencia_semanal

    def set_frecuencia_semanal(self, frecuencia: int) -> None:
        self._frecuencia_semanal = frecuencia

    def get_maquina_asignada(self) -> Optional[str]:
        return self._maquina_asignada

    def set_maquina_asignada(self, maquina: Optional[str]) -> None:
        self._maquina_asignada = maquina
```

#### Paso 3: Registrar en Factory

En `patrones/factory/paciente_factory.py`:
```python
from python_hospital.entidades.pacientes.paciente_dialisis import PacienteDialisis

@staticmethod
def _crear_paciente_dialisis() -> PacienteDialisis:
    """Crea paciente en diálisis con datos de ejemplo."""
    return PacienteDialisis(
        dni=41555777,
        nombre="Laura",
        apellido="Martínez",
        tipo_dialisis="Hemodiálisis",
        frecuencia_semanal=3
    )

@staticmethod
def crear_paciente(tipo: str) -> Paciente:
    factories = {
        "ambulatorio": PacienteFactory._crear_paciente_ambulatorio,
        "internado": PacienteFactory._crear_paciente_internado,
        "uci": PacienteFactory._crear_paciente_uci,
        "dialisis": PacienteFactory._crear_paciente_dialisis  # Nuevo
    }

    if tipo.lower() not in factories:
        raise ValueError(f"Tipo de paciente desconocido: {tipo}")

    return factories[tipo.lower()]()
```

#### Paso 4: Usar el Nuevo Tipo

```python
from python_hospital.patrones.factory.paciente_factory import PacienteFactory

# Crear paciente de diálisis
paciente_dialisis = PacienteFactory.crear_paciente("dialisis")

# Usar en el sistema
registro.registrar_paciente(paciente_dialisis)
```

---

### Cómo Agregar una Nueva Estrategia de Tratamiento

#### Paso 1: Crear Estrategia

En `patrones/strategy/impl/tratamiento_domiciliario.py`:
```python
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy
from python_hospital.entidades.tratamientos.tratamiento import Tratamiento
from python_hospital.constantes import (
    MIN_MEDICAMENTOS_AMBULATORIO,
    MAX_MEDICAMENTOS_AMBULATORIO
)

class TratamientoDomiciliario(TratamientoStrategy):
    """
    Estrategia de tratamiento domiciliario.
    
    Protocolo:
    - Control telefónico cada 48 horas
    - Visitas domiciliarias semanales
    - Medicamentos de administración oral
    - Seguimiento por enfermería domiciliaria
    """

    def aplicar_tratamiento(self, tratamiento: Tratamiento) -> None:
        """
        Aplica protocolo de tratamiento domiciliario.
        
        Args:
            tratamiento: Tratamiento a aplicar
            
        Raises:
            ValueError: Si el tratamiento no cumple protocolo
        """
        print("\nIniciando tratamiento domiciliario")
        print("=" * 70)
        print("Protocolo: Seguimiento telefónico y visitas domiciliarias")
        
        # Validar cantidad de medicamentos
        medicamentos = tratamiento.get_medicamentos()
        cantidad = len(medicamentos)
        
        if cantidad < MIN_MEDICAMENTOS_AMBULATORIO or \
           cantidad > MAX_MEDICAMENTOS_AMBULATORIO:
            raise ValueError(
                f"Tratamiento domiciliario requiere {MIN_MEDICAMENTOS_AMBULATORIO}-"
                f"{MAX_MEDICAMENTOS_AMBULATORIO} medicamentos. Recibidos: {cantidad}"
            )
        
        # Mostrar medicamentos
        print("\nMedicamentos - Administración oral:")
        for idx, med in enumerate(medicamentos, 1):
            print(f"  {idx}. {med.get_nombre()}")
            print(f"     Presentación: {med.get_forma_farmaceutica()}")
            print(f"     Vía: Oral en domicilio")
            print(f"     Frecuencia: Según indicación")
        
        # Protocolo
        print("\nProtocolo de seguimiento domiciliario:")
        print("  - Control telefónico cada 48 horas")
        print("  - Visita de enfermería semanal")
        print("  - Monitoreo de adherencia al tratamiento")
        print("  - Registro de eventos adversos")
        print("  - Coordinación con médico de cabecera")
        print("  - Disponibilidad de guardia médica 24/7")
        print("=" * 70)
        
        print(f"[OK] Tratamiento domiciliario iniciado para {tratamiento.get_paciente().get_nombre_completo()}")
```

#### Paso 2: Registrar en Factory

En `patrones/factory/tratamiento_factory.py`:
```python
from python_hospital.patrones.strategy.impl.tratamiento_domiciliario import TratamientoDomiciliario

@staticmethod
def crear_tratamiento(tipo: str, paciente: Paciente) -> Tratamiento:
    estrategias = {
        "ambulatorio": TratamientoAmbulatorio(),
        "internacion": TratamientoInternacion(),
        "intensivo": TratamientoIntensivo(),
        "domiciliario": TratamientoDomiciliario()  # Nueva estrategia
    }

    if tipo.lower() not in estrategias:
        raise ValueError(f"Tipo de tratamiento desconocido: {tipo}")

    estrategia = estrategias[tipo.lower()]
    tratamiento = Tratamiento(paciente=paciente)
    tratamiento.set_estrategia(estrategia)

    return tratamiento
```

#### Paso 3: Usar la Nueva Estrategia

```python
from python_hospital.patrones.factory.tratamiento_factory import TratamientoFactory
from python_hospital.servicios.tratamientos.tratamiento_service import TratamientoService

# Crear tratamiento con nueva estrategia
tratamiento = TratamientoFactory.crear_tratamiento("domiciliario", paciente)

# Prescribir medicamentos
tratamiento_service = TratamientoService()
tratamiento_service.prescribir_medicamento(tratamiento, medicamento1)
tratamiento_service.prescribir_medicamento(tratamiento, medicamento2)

# Iniciar (aplica la estrategia)
tratamiento_service.iniciar_tratamiento(tratamiento)
```

---

### Cómo Agregar un Nuevo Sensor

#### Paso 1: Crear Clase de Sensor

En `monitoreo/sensores/monitor_oximetria_task.py`:
```python
import threading
import time
import random
from typing import List
from python_hospital.patrones.observer.observable import Observable
from python_hospital.patrones.observer.observer import Observer
from python_hospital.constantes import INTERVALO_MONITOR_FRECUENCIA  # Reusar

class MonitorOximetriaTask(threading.Thread, Observable[int]):
    """
    Monitor de saturación de oxígeno (SpO2).
    
    Simula lecturas cada N segundos y notifica a observadores.
    Rango normal: 95-100%
    Rango crítico: < 90%
    """

    def __init__(self, paciente):
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)
        self._paciente = paciente
        self._detenido = threading.Event()
        self._intervalo = INTERVALO_MONITOR_FRECUENCIA  # 2 segundos

    def run(self) -> None:
        """Ejecuta monitoreo continuo."""
        print(f"[Monitor Oximetría] Iniciado para paciente {self._paciente.get_nombre_completo()}")
        
        while not self._detenido.is_set():
            oximetria = self._leer_oximetria()
            self.notificar_observadores(oximetria)
            time.sleep(self._intervalo)
        
        print(f"[Monitor Oximetría] Detenido para paciente {self._paciente.get_nombre_completo()}")

    def _leer_oximetria(self) -> int:
        """Simula lectura de saturación de oxígeno."""
        return random.randint(85, 100)  # Incluye valores críticos

    def detener(self) -> None:
        """Detiene el monitoreo de forma segura."""
        self._detenido.set()

    def esta_detenido(self) -> bool:
        """Verifica si el monitor está detenido."""
        return self._detenido.is_set()
```

#### Paso 2: Agregar Constantes

En `constantes.py`:
```python
# === RANGOS DE SIGNOS VITALES ===
# ... existentes ...

# Saturación de Oxígeno (SpO2)
OXIMETRIA_MIN = 85  # %
OXIMETRIA_MAX = 100  # %
OXIMETRIA_CRITICA = 90  # % (hipoxemia)
```

#### Paso 3: Integrar en Sistema de Alertas

En `monitoreo/control/alerta_critica_task.py`:
```python
from python_hospital.monitoreo.sensores.monitor_oximetria_task import MonitorOximetriaTask

class AlertaCriticaTask(threading.Thread, Observer[Union[float, Tuple[int, int], int]]):
    def __init__(self, monitor_temp, monitor_presion, monitor_frecuencia, 
                 monitor_oximetria, paciente, personal_notificar):
        # ... código existente ...
        self._monitor_oximetria = monitor_oximetria
        self._ultima_oximetria = None
        
        # Suscribirse
        monitor_oximetria.agregar_observador(self)

    def actualizar(self, evento) -> None:
        """Recibe notificaciones de sensores."""
        if isinstance(evento, int) and 85 <= evento <= 100:
            # Es oximetría
            self._ultima_oximetria = evento
            self._evaluar_alertas()

    def _evaluar_alertas(self) -> None:
        """Evalúa si hay valores críticos."""
        # ... código existente ...
        
        # Evaluar oximetría
        if self._ultima_oximetria is not None:
            if self._ultima_oximetria < OXIMETRIA_CRITICA:
                self._generar_alerta_critica(
                    tipo="Saturación de Oxígeno",
                    valor=f"{self._ultima_oximetria}%"
                )
```

#### Paso 4: Usar el Nuevo Sensor

```python
# Crear sensores
monitor_temp = MonitorTemperaturaTask(paciente)
monitor_presion = MonitorPresionTask(paciente)
monitor_frecuencia = MonitorFrecuenciaTask(paciente)
monitor_oximetria = MonitorOximetriaTask(paciente)  # Nuevo

# Crear sistema de alertas
sistema_alertas = AlertaCriticaTask(
    monitor_temp,
    monitor_presion,
    monitor_frecuencia,
    monitor_oximetria,  # Nuevo
    paciente,
    [enfermero, medico]
)

# Iniciar todos
monitor_temp.start()
monitor_presion.start()
monitor_frecuencia.start()
monitor_oximetria.start()  # Nuevo
sistema_alertas.start()

# ... dejar funcionar ...

# Detener todos
monitor_temp.detener()
monitor_presion.detener()
monitor_frecuencia.detener()
monitor_oximetria.detener()  # Nuevo
sistema_alertas.detener()
```

---

## Licencia

Este proyecto es de código abierto y está disponible bajo la **Licencia MIT**.

Franco Vaccarezza legajo:63179
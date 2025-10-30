# Historias de Usuario - Sistema de Gestión Hospitalaria

**Proyecto**: PythonHospital
**Versión**: 1.0.0
**Fecha**: Octubre 2025
**Metodología**: User Story Mapping

---

## Índice

1. [Epic 1: Gestión de Pacientes](#epic-1-gestión-de-pacientes)
2. [Epic 2: Gestión de Personal Médico](#epic-2-gestión-de-personal-médico)
3. [Epic 3: Sistema de Atención Médica](#epic-3-sistema-de-atención-médica)
4. [Epic 4: Gestión de Farmacia](#epic-4-gestión-de-farmacia)
5. [Epic 5: Infraestructura Hospitalaria](#epic-5-infraestructura-hospitalaria)
6. [Epic 6: Sistema de Monitoreo de Signos Vitales](#epic-6-sistema-de-monitoreo-de-signos-vitales)
7. [Epic 7: Administración y Facturación](#epic-7-administración-y-facturación)
8. [Epic 8: Persistencia y Auditoría](#epic-8-persistencia-y-auditoría)
9. [Historias Técnicas (Patrones de Diseño)](#historias-técnicas-patrones-de-diseño)

---

## Epic 1: Gestión de Pacientes

### US-001: Registrar Paciente con Datos Personales

**Como** administrativo de admisión
**Quiero** registrar un paciente con sus datos personales y médicos básicos
**Para** tener un registro completo en el sistema hospitalario

#### Criterios de Aceptación

- [x] El sistema debe permitir crear un paciente con:
    - DNI único (número entero positivo)
    - Nombre completo
    - Fecha de nacimiento
    - Tipo de sangre (enum)
    - Obra social (opcional)
    - Historia clínica asociada
- [x] El DNI debe ser único en el sistema
- [x] La fecha de nacimiento debe ser válida y anterior a hoy
- [x] El tipo de sangre debe ser uno de los valores válidos (A+, A-, B+, B-, AB+, AB-, O+, O-)

#### Detalles Técnicos

**Clase**: `Paciente` (`python_hospital/entidades/pacientes/paciente.py`)
**Enum**: `TipoSangre` (`python_hospital/entidades/pacientes/tipo_sangre.py`)
**Servicio**: `PacienteService` (`python_hospital/servicios/pacientes/paciente_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.pacientes.paciente_service import PacienteService
from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
from datetime import date

paciente_service = PacienteService()

paciente = paciente_service.registrar_paciente(
    dni=43888734,
    nombre="Juan Pérez",
    fecha_nacimiento=date(1990, 5, 15),
    tipo_sangre=TipoSangre.O_POSITIVO,
    obra_social=obra_social
)
```

**Validaciones**:
```python
# DNI único
paciente_service.validar_dni_unico(43888734)  # Lanza excepción si existe

# Fecha válida
if fecha_nacimiento > date.today():
    raise ValueError("Fecha de nacimiento no puede ser futura")
```

---

### US-002: Crear Paciente Ambulatorio

**Como** médico de consultorios externos
**Quiero** registrar un paciente como ambulatorio
**Para** gestionar consultas externas sin internación

#### Criterios de Aceptación

- [x] Un paciente ambulatorio debe tener:
    - Todos los datos base de paciente
    - Fecha de última consulta
    - Próxima cita programada (opcional)
    - Consultas previas (lista)
- [x] El paciente debe crearse vía Factory Method
- [x] Debe poder programar nuevas consultas
- [x] Debe mantener historial de consultas

#### Detalles Técnicos

**Clase**: `PacienteAmbulatorio` (`python_hospital/entidades/pacientes/paciente_ambulatorio.py`)
**Factory**: `PacienteFactory` (`python_hospital/patrones/factory/paciente_factory.py`)

**Código de ejemplo**:
```python
from python_hospital.patrones.factory.paciente_factory import PacienteFactory

# Crear paciente ambulatorio (usa Factory)
paciente = PacienteFactory.crear_paciente(
    tipo="Ambulatorio",
    dni=43888734,
    nombre="Juan Pérez",
    fecha_nacimiento=date(1990, 5, 15),
    tipo_sangre=TipoSangre.O_POSITIVO
)

# Programar consulta
paciente.programar_proxima_cita(date(2025, 11, 15))
```

---

### US-003: Crear Paciente Internado

**Como** médico de internación
**Quiero** registrar un paciente como internado
**Para** gestionar su estadía en sala de internación

#### Criterios de Aceptación

- [x] Un paciente internado debe tener:
    - Todos los datos base de paciente
    - Fecha de ingreso
    - Diagnóstico de ingreso
    - Cama asignada
    - Sala asignada
    - Tratamientos activos
- [x] El paciente debe crearse vía Factory Method
- [x] Debe validar disponibilidad de cama antes de asignar
- [x] Debe registrar fecha/hora de internación

#### Detalles Técnicos

**Clase**: `PacienteInternado` (`python_hospital/entidades/pacientes/paciente_internado.py`)
**Factory**: `PacienteFactory`

**Código de ejemplo**:
```python
# Crear paciente internado
paciente = PacienteFactory.crear_paciente(
    tipo="Internado",
    dni=40222333,
    nombre="María López",
    fecha_nacimiento=date(1985, 8, 20),
    tipo_sangre=TipoSangre.A_POSITIVO,
    fecha_ingreso=date.today(),
    diagnostico_ingreso="Neumonía bilateral"
)

# Asignar cama
internacion_service.asignar_cama(paciente, cama, sala)
```

---

### US-004: Crear Paciente en UCI

**Como** médico intensivista
**Quiero** registrar un paciente en UCI
**Para** gestionar pacientes críticos con monitoreo continuo

#### Criterios de Aceptación

- [x] Un paciente UCI debe tener:
    - Todos los datos de paciente internado
    - Nivel de gravedad (1-10)
    - Equipamiento médico asignado
    - Monitoreo de signos vitales en tiempo real
    - Requiere ventilación mecánica (sí/no)
- [x] El paciente debe crearse vía Factory Method
- [x] Debe iniciar monitoreo automático al crear
- [x] Debe validar disponibilidad en UCI

#### Detalles Técnicos

**Clase**: `PacienteUCI` (`python_hospital/entidades/pacientes/paciente_uci.py`)
**Factory**: `PacienteFactory`

**Código de ejemplo**:
```python
# Crear paciente UCI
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

# Asignar equipamiento
paciente_uci.asignar_equipamiento(ventilador_mecanico)
```

---

### US-005: Gestionar Historia Clínica

**Como** médico tratante
**Quiero** acceder y actualizar la historia clínica del paciente
**Para** registrar diagnósticos, tratamientos y evolución

#### Criterios de Aceptación

- [x] La historia clínica debe contener:
    - Datos del paciente
    - Consultas realizadas
    - Diagnósticos previos
    - Tratamientos aplicados
    - Internaciones previas
    - Alergias conocidas
    - Antecedentes familiares
- [x] Debe permitir agregar nuevas entradas
- [x] Debe mantener orden cronológico
- [x] Debe ser persistible

#### Detalles Técnicos

**Clase**: `HistoriaClinica` (`python_hospital/entidades/administracion/historia_clinica.py`)
**Servicio**: `HistoriaClinicaService` (`python_hospital/servicios/pacientes/historia_clinica_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.pacientes.historia_clinica_service import HistoriaClinicaService

historia_service = HistoriaClinicaService()

# Agregar consulta a historia
historia_service.agregar_consulta(paciente, consulta)

# Agregar diagnóstico
historia_service.agregar_diagnostico(paciente, diagnostico)

# Registrar alergia
historia_service.registrar_alergia(paciente, "Penicilina")

# Mostrar historia completa
historia_service.mostrar_historia_completa(paciente)
```

---

### US-006: Registrar Signos Vitales

**Como** enfermero
**Quiero** registrar los signos vitales de un paciente
**Para** monitorear su estado de salud

#### Criterios de Aceptación

- [x] Los signos vitales deben incluir:
    - Temperatura corporal (°C)
    - Presión arterial (sistólica/diastólica)
    - Frecuencia cardíaca (latidos/min)
    - Frecuencia respiratoria (respiraciones/min)
    - Saturación de oxígeno (%)
    - Fecha y hora de medición
- [x] Debe validar rangos normales
- [x] Debe generar alertas si valores críticos
- [x] Debe almacenar historial temporal

#### Detalles Técnicos

**Clase**: `SignosVitales` (`python_hospital/entidades/pacientes/signos_vitales.py`)
**Servicio**: `SignosVitalesService` (`python_hospital/servicios/pacientes/signos_vitales_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.pacientes.signos_vitales_service import SignosVitalesService

signos_service = SignosVitalesService()

# Registrar signos vitales
signos = signos_service.registrar_signos(
    paciente=paciente,
    temperatura=37.2,
    presion_sistolica=120,
    presion_diastolica=80,
    frecuencia_cardiaca=75,
    frecuencia_respiratoria=16,
    saturacion_oxigeno=98
)

# Validar si están en rango normal
if not signos_service.estan_en_rango_normal(signos):
    print("ALERTA: Signos vitales fuera de rango normal")
```

---

## Epic 2: Gestión de Personal Médico

### US-007: Registrar Médico con Especialidad

**Como** jefe de recursos humanos
**Quiero** registrar médicos con su matrícula y especialidad
**Para** gestionar el personal médico del hospital

#### Criterios de Aceptación

- [x] Un médico debe tener:
    - DNI único
    - Nombre completo
    - Matrícula profesional
    - Especialidad (enum)
    - Turnos asignados
    - Pacientes a cargo
- [x] La matrícula debe ser única
- [x] La especialidad debe ser válida (Cardiología, Traumatología, Pediatría, etc.)
- [x] Debe poder asignar/reasignar turnos

#### Detalles Técnicos

**Clase**: `Medico` (`python_hospital/entidades/personal/medico.py`)
**Enum**: `Especialidad` (`python_hospital/entidades/personal/especialidad.py`)
**Clase**: `MatriculaProfesional` (`python_hospital/entidades/personal/matricula_profesional.py`)
**Servicio**: `MedicoService` (`python_hospital/servicios/personal/medico_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.personal.medico_service import MedicoService
from python_hospital.entidades.personal.especialidad import Especialidad

medico_service = MedicoService()

medico = medico_service.registrar_medico(
    dni=35888999,
    nombre="Dr. Roberto Sánchez",
    numero_matricula="MP-12345",
    especialidad=Especialidad.CARDIOLOGIA
)
```

**Especialidades disponibles**:
```python
from python_hospital.entidades.personal.especialidad import Especialidad

Especialidad.CARDIOLOGIA
Especialidad.TRAUMATOLOGIA
Especialidad.PEDIATRIA
Especialidad.NEUROLOGIA
Especialidad.CIRUGIA_GENERAL
Especialidad.MEDICINA_INTERNA
Especialidad.GINECOLOGIA
Especialidad.DERMATOLOGIA
Especialidad.OFTALMOLOGIA
Especialidad.PSIQUIATRIA
```

---

### US-008: Registrar Enfermero con Turnos

**Como** jefe de enfermería
**Quiero** registrar enfermeros y asignarles turnos
**Para** organizar la atención de enfermería

#### Criterios de Aceptación

- [x] Un enfermero debe tener:
    - DNI único
    - Nombre completo
    - Matrícula profesional
    - Turno asignado (Mañana, Tarde, Noche)
    - Sala asignada
    - Pacientes a cargo
- [x] Debe poder cambiar de turno
- [x] Debe poder reasignar sala
- [x] Debe validar capacidad de pacientes por enfermero

#### Detalles Técnicos

**Clase**: `Enfermero` (`python_hospital/entidades/personal/enfermero.py`)
**Enum**: `Turno` (`python_hospital/entidades/personal/turno.py`)
**Servicio**: `EnfermeroService` (`python_hospital/servicios/personal/enfermero_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.personal.enfermero_service import EnfermeroService
from python_hospital.entidades.personal.turno import Turno

enfermero_service = EnfermeroService()

enfermero = enfermero_service.registrar_enfermero(
    dni=32777888,
    nombre="Lic. Ana Martínez",
    numero_matricula="LE-98765",
    turno=Turno.MANANA
)

# Asignar sala
enfermero_service.asignar_sala(enfermero, sala)

# Cambiar turno
enfermero_service.cambiar_turno(enfermero, Turno.NOCHE)
```

---

### US-009: Gestionar Guardias Médicas

**Como** jefe de guardia
**Quiero** organizar guardias médicas por turno
**Para** asegurar cobertura 24/7

#### Criterios de Aceptación

- [x] Una guardia debe tener:
    - Fecha de la guardia
    - Turno (Mañana, Tarde, Noche)
    - Médico de guardia
    - Especialidad requerida
    - Estado (Activa, Finalizada)
- [x] Debe validar disponibilidad del médico
- [x] No permitir guardias solapadas para el mismo médico
- [x] Generar cronograma mensual

#### Detalles Técnicos

**Clase**: `Guardia` (`python_hospital/entidades/personal/guardia.py`)
**Servicio**: `GuardiaService` (`python_hospital/servicios/personal/guardia_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.personal.guardia_service import GuardiaService

guardia_service = GuardiaService()

# Asignar guardia
guardia = guardia_service.asignar_guardia(
    medico=medico,
    fecha=date(2025, 11, 1),
    turno=Turno.NOCHE,
    especialidad=Especialidad.MEDICINA_INTERNA
)

# Generar cronograma mensual
cronograma = guardia_service.generar_cronograma_mensual(
    mes=11,
    anio=2025,
    especialidad=Especialidad.CARDIOLOGIA
)
```

---

## Epic 3: Sistema de Atención Médica

### US-010: Crear Consulta Médica

**Como** médico
**Quiero** registrar una consulta médica
**Para** documentar la atención brindada al paciente

#### Criterios de Aceptación

- [x] Una consulta debe contener:
    - Fecha y hora
    - Paciente consultante
    - Médico que atiende
    - Motivo de consulta
    - Diagnóstico preliminar
    - Tratamiento indicado
    - Estado (Programada, En curso, Finalizada)
- [x] Debe generar número de consulta único
- [x] Debe asociarse automáticamente a historia clínica
- [x] Puede generar recetas médicas

#### Detalles Técnicos

**Clase**: `Consulta` (`python_hospital/entidades/atencion/consulta.py`)
**Enum**: `EstadoAtencion` (`python_hospital/entidades/atencion/estado_atencion.py`)
**Servicio**: `ConsultaService` (`python_hospital/servicios/atencion/consulta_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.atencion.consulta_service import ConsultaService

consulta_service = ConsultaService()

consulta = consulta_service.crear_consulta(
    paciente=paciente_ambulatorio,
    medico=medico,
    motivo="Dolor de pecho intermitente",
    fecha=date.today()
)

# Finalizar consulta con diagnóstico
consulta_service.finalizar_consulta(
    consulta=consulta,
    diagnostico="Angina de pecho estable",
    tratamiento="Reposo y medicación"
)
```

---

### US-011: Gestionar Diagnósticos

**Como** médico
**Quiero** registrar diagnósticos para un paciente
**Para** documentar condiciones médicas identificadas

#### Criterios de Aceptación

- [x] Un diagnóstico debe incluir:
    - Código CIE-10 (opcional)
    - Descripción detallada
    - Fecha de diagnóstico
    - Médico que diagnostica
    - Gravedad (Leve, Moderado, Grave)
    - Estado (Activo, Resuelto)
- [x] Debe asociarse a historia clínica
- [x] Debe poder actualizar estado
- [x] Permitir múltiples diagnósticos simultáneos

#### Detalles Técnicos

**Clase**: `Diagnostico` (`python_hospital/entidades/atencion/diagnostico.py`)

**Código de ejemplo**:
```python
from python_hospital.entidades.atencion.diagnostico import Diagnostico

diagnostico = Diagnostico(
    codigo_cie10="I20.0",
    descripcion="Angina inestable",
    fecha=date.today(),
    medico=medico,
    gravedad="Moderado"
)

# Agregar a historia clínica
historia_service.agregar_diagnostico(paciente, diagnostico)

# Actualizar estado
diagnostico.marcar_como_resuelto()
```

---

### US-012: Crear Tratamiento para Paciente

**Como** médico
**Quiero** prescribir tratamientos específicos según tipo de paciente
**Para** aplicar protocolos diferenciados de atención

#### Criterios de Aceptación

- [x] Un tratamiento debe tener:
    - Tipo (Ambulatorio, Internación, Intensivo)
    - Descripción del tratamiento
    - Medicamentos prescritos
    - Duración estimada
    - Indicaciones especiales
    - Fecha de inicio
- [x] El tratamiento debe crearse vía Factory Method
- [x] Debe usar Strategy Pattern según tipo de paciente
- [x] Ambulatorio: 1-2 medicamentos, seguimiento semanal
- [x] Internación: 3-5 medicamentos, seguimiento diario
- [x] UCI: 5-10 medicamentos, monitoreo continuo

#### Detalles Técnicos

**Clase**: `Tratamiento` (`python_hospital/entidades/atencion/tratamiento.py`)
**Factory**: `TratamientoFactory` (`python_hospital/patrones/factory/tratamiento_factory.py`)
**Strategy**: `TratamientoStrategy` (`python_hospital/patrones/strategy/tratamiento_strategy.py`)

**Implementaciones Strategy**:
- `TratamientoAmbulatorio` (`python_hospital/patrones/strategy/tratamiento_ambulatorio.py`)
- `TratamientoInternacion` (`python_hospital/patrones/strategy/tratamiento_internacion.py`)
- `TratamientoIntensivo` (`python_hospital/patrones/strategy/tratamiento_intensivo.py`)

**Código de ejemplo**:
```python
from python_hospital.patrones.factory.tratamiento_factory import TratamientoFactory
from python_hospital.servicios.atencion.tratamiento_service import TratamientoService

tratamiento_service = TratamientoService()

# Crear tratamiento ambulatorio (usa Factory + Strategy)
tratamiento = TratamientoFactory.crear_tratamiento(
    tipo="Ambulatorio",
    descripcion="Tratamiento para hipertensión",
    paciente=paciente_ambulatorio,
    medico=medico
)

# Agregar medicamentos
tratamiento_service.prescribir_medicamento(tratamiento, medicamento1)
tratamiento_service.prescribir_medicamento(tratamiento, medicamento2)

# Iniciar tratamiento (ejecuta estrategia específica)
tratamiento_service.iniciar_tratamiento(tratamiento)
```

**Estrategias de tratamiento**:
```python
# Ambulatorio: 1-2 medicamentos, control semanal
# Internación: 3-5 medicamentos, control diario, enfermería 24h
# UCI: 5-10 medicamentos, monitoreo continuo, equipo multidisciplinario
```

---

### US-013: Emitir Receta Médica

**Como** médico
**Quiero** emitir recetas médicas para medicamentos prescritos
**Para** que el paciente pueda adquirirlos en farmacia

#### Criterios de Aceptación

- [x] Una receta debe contener:
    - Número de receta único
    - Fecha de emisión
    - Paciente
    - Médico prescriptor
    - Medicamentos prescritos con dosis
    - Indicaciones de uso
    - Validez (días)
- [x] Debe validar matrícula del médico
- [x] Puede incluir múltiples medicamentos
- [x] Debe poder imprimirse/exportarse

#### Detalles Técnicos

**Clase**: `RecetaMedica` (`python_hospital/entidades/atencion/receta_medica.py`)

**Código de ejemplo**:
```python
from python_hospital.entidades.atencion.receta_medica import RecetaMedica

receta = RecetaMedica(
    numero_receta="R-2025-0001",
    fecha_emision=date.today(),
    paciente=paciente,
    medico=medico,
    validez_dias=30
)

# Agregar medicamentos
receta.agregar_medicamento(
    medicamento=ibuprofeno,
    dosis="400mg cada 8 horas",
    duracion="7 días"
)

receta.agregar_medicamento(
    medicamento=omeprazol,
    dosis="20mg cada 24 horas",
    duracion="14 días"
)

# Imprimir receta
receta.imprimir()
```

---

### US-014: Gestionar Internación de Paciente

**Como** médico de internación
**Quiero** internar un paciente y gestionar su estadía
**Para** brindar atención hospitalaria completa

#### Criterios de Aceptación

- [x] Una internación debe registrar:
    - Fecha/hora de ingreso
    - Diagnóstico de ingreso
    - Cama y sala asignada
    - Médico responsable
    - Tratamientos durante internación
    - Fecha/hora de egreso (cuando corresponda)
    - Resumen de alta
- [x] Debe validar disponibilidad de cama
- [x] Debe asignar enfermeros de turno
- [x] Puede derivar a UCI si es necesario

#### Detalles Técnicos

**Clase**: `Internacion` (`python_hospital/entidades/atencion/internacion.py`)
**Clase**: `RegistroInternacion` (`python_hospital/entidades/administracion/registro_internacion.py`)
**Servicio**: `InternacionService` (`python_hospital/servicios/atencion/internacion_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.atencion.internacion_service import InternacionService

internacion_service = InternacionService()

# Internar paciente
internacion = internacion_service.internar_paciente(
    paciente_ambulatorio=paciente_ambulatorio,
    diagnostico="Neumonía bilateral",
    medico_responsable=medico,
    sala=sala,
    cama=cama
)

# Dar de alta
internacion_service.dar_alta(
    internacion=internacion,
    resumen_alta="Paciente evoluciona favorablemente. Continuar tratamiento ambulatorio."
)
```

---

## Epic 4: Gestión de Farmacia

### US-015: Registrar Medicamento en Catálogo

**Como** farmacéutico
**Quiero** registrar medicamentos en el catálogo
**Para** gestionar el inventario de farmacia

#### Criterios de Aceptación

- [x] Un medicamento debe tener:
    - Código único
    - Nombre genérico
    - Nombre comercial
    - Tipo (Analgésico, Antibiótico, Antihipertensivo, etc.)
    - Presentación (Comprimido, Jarabe, Inyectable, etc.)
    - Concentración/dosis
    - Requiere receta (sí/no)
- [x] El código debe ser único
- [x] Debe validar tipo y presentación válidos

#### Detalles Técnicos

**Clase**: `Medicamento` (`python_hospital/entidades/farmacia/medicamento.py`)
**Enum**: `TipoMedicamento` (`python_hospital/entidades/farmacia/tipo_medicamento.py`)
**Enum**: `Presentacion` (`python_hospital/entidades/farmacia/presentacion.py`)
**Servicio**: `MedicamentoService` (`python_hospital/servicios/farmacia/medicamento_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.farmacia.medicamento_service import MedicamentoService
from python_hospital.entidades.farmacia.tipo_medicamento import TipoMedicamento
from python_hospital.entidades.farmacia.presentacion import Presentacion

medicamento_service = MedicamentoService()

medicamento = medicamento_service.registrar_medicamento(
    codigo="MED-0001",
    nombre_generico="Ibuprofeno",
    nombre_comercial="Ibupirac",
    tipo=TipoMedicamento.ANALGESICO,
    presentacion=Presentacion.COMPRIMIDO,
    concentracion="400mg",
    requiere_receta=False
)
```

**Tipos de medicamento**:
```python
TipoMedicamento.ANALGESICO
TipoMedicamento.ANTIBIOTICO
TipoMedicamento.ANTIHIPERTENSIVO
TipoMedicamento.ANTIINFLAMATORIO
TipoMedicamento.ANTIPIRETICO
TipoMedicamento.ANTIHISTAMINICO
```

**Presentaciones**:
```python
Presentacion.COMPRIMIDO
Presentacion.CAPSULA
Presentacion.JARABE
Presentacion.SUSPENSION
Presentacion.INYECTABLE
Presentacion.CREMA
Presentacion.GOTAS
```

---

### US-016: Gestionar Stock de Farmacia

**Como** farmacéutico
**Quiero** controlar el stock de medicamentos
**Para** evitar desabastecimiento y controlar vencimientos

#### Criterios de Aceptación

- [x] El stock debe registrar:
    - Medicamento
    - Cantidad disponible
    - Lote
    - Fecha de vencimiento
    - Stock mínimo
    - Stock máximo
- [x] Debe generar alerta si stock < mínimo
- [x] Debe generar alerta si próximo a vencer (30 días)
- [x] Debe registrar movimientos (entradas/salidas)

#### Detalles Técnicos

**Clase**: `StockFarmacia` (`python_hospital/entidades/farmacia/stock_farmacia.py`)
**Servicio**: `StockService` (`python_hospital/servicios/farmacia/stock_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.farmacia.stock_service import StockService

stock_service = StockService()

# Registrar ingreso
stock_service.registrar_ingreso(
    medicamento=medicamento,
    cantidad=500,
    lote="L2025-001",
    fecha_vencimiento=date(2027, 12, 31)
)

# Registrar salida (dispensación)
stock_service.registrar_salida(
    medicamento=medicamento,
    cantidad=20
)

# Verificar stock bajo
if stock_service.verificar_stock_bajo(medicamento):
    print(f"ALERTA: Stock bajo de {medicamento.get_nombre_generico()}")

# Verificar próximos a vencer
medicamentos_vencer = stock_service.obtener_proximos_vencer(dias=30)
```

---

### US-017: Dispensar Medicamentos con Receta

**Como** farmacéutico
**Quiero** dispensar medicamentos validando recetas médicas
**Para** controlar la entrega de medicamentos

#### Criterios de Aceptación

- [x] La dispensación debe:
    - Validar receta médica válida
    - Verificar stock disponible
    - Registrar medicamentos entregados
    - Actualizar stock automáticamente
    - Registrar fecha/hora de dispensación
    - Generar comprobante
- [x] Si medicamento requiere receta y no hay, lanzar excepción
- [x] Si stock insuficiente, lanzar `MedicamentoAgotadoException`

#### Detalles Técnicos

**Clase**: `Administracion` (`python_hospital/entidades/farmacia/administracion.py`)
**Servicio**: `AdministracionService` (`python_hospital/servicios/farmacia/administracion_service.py`)
**Excepción**: `MedicamentoAgotadoException` (`python_hospital/excepciones/medicamento_agotado_exception.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.farmacia.administracion_service import AdministracionService

admin_service = AdministracionService()

try:
    # Dispensar medicamentos de una receta
    dispensacion = admin_service.dispensar_receta(
        receta=receta,
        farmaceutico=farmaceutico
    )
    
    # Generar comprobante
    dispensacion.imprimir_comprobante()
    
except MedicamentoAgotadoException as e:
    print(f"Error: {e.get_user_message()}")
    print(f"Medicamento: {e.get_medicamento()}")
```

---

## Epic 5: Infraestructura Hospitalaria

### US-018: Registrar Salas del Hospital

**Como** administrador de infraestructura
**Quiero** registrar las salas del hospital
**Para** gestionar la distribución de espacios

#### Criterios de Aceptación

- [x] Una sala debe tener:
    - Número de sala único
    - Nombre/descripción
    - Tipo (Internación General, UCI, Quirófano, etc.)
    - Piso/sector
    - Capacidad de camas
    - Camas asignadas
    - Estado (Operativa, Mantenimiento, Fuera de servicio)
- [x] Debe validar tipo de sala válido
- [x] Capacidad debe ser mayor a 0

#### Detalles Técnicos

**Clase**: `Sala` (`python_hospital/entidades/infraestructura/sala.py`)
**Enum**: `TipoSala` (`python_hospital/entidades/infraestructura/tipo_sala.py`)
**Servicio**: `SalaService` (`python_hospital/servicios/infraestructura/sala_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.infraestructura.sala_service import SalaService
from python_hospital.entidades.infraestructura.tipo_sala import TipoSala

sala_service = SalaService()

sala = sala_service.registrar_sala(
    numero_sala="301",
    nombre="Sala de Internación General - Piso 3",
    tipo=TipoSala.INTERNACION_GENERAL,
    piso=3,
    capacidad=6
)
```

**Tipos de sala**:
```python
TipoSala.INTERNACION_GENERAL
TipoSala.UCI
TipoSala.QUIROFANO
TipoSala.EMERGENCIAS
TipoSala.MATERNIDAD
TipoSala.PEDIATRIA
TipoSala.CONSULTORIOS_EXTERNOS
```

---

### US-019: Gestionar Camas Hospitalarias

**Como** jefe de enfermería
**Quiero** gestionar las camas del hospital
**Para** controlar disponibilidad y asignación

#### Criterios de Aceptación

- [x] Una cama debe tener:
    - Número de cama único
    - Sala asignada
    - Estado (Disponible, Ocupada, Mantenimiento)
    - Paciente actual (si está ocupada)
    - Equipamiento asociado (opcional)
- [x] Debe poder cambiar estado
- [x] Debe validar disponibilidad antes de asignar
- [x] Debe liberar cama al dar alta paciente

#### Detalles Técnicos

**Clase**: `Cama` (`python_hospital/entidades/infraestructura/cama.py`)
**Servicio**: `CamaService` (`python_hospital/servicios/infraestructura/cama_service.py`)
**Excepción**: `CamaNoDisponibleException` (`python_hospital/excepciones/cama_no_disponible_exception.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.infraestructura.cama_service import CamaService

cama_service = CamaService()

# Registrar cama
cama = cama_service.registrar_cama(
    numero_cama="301-A",
    sala=sala
)

# Asignar paciente
try:
    cama_service.asignar_paciente(cama, paciente)
except CamaNoDisponibleException as e:
    print(f"Error: {e.get_user_message()}")

# Liberar cama
cama_service.liberar_cama(cama)

# Buscar camas disponibles en sala
camas_disponibles = cama_service.buscar_disponibles_en_sala(sala)
```

---

### US-020: Registrar UCI (Unidad de Cuidados Intensivos)

**Como** director médico
**Quiero** registrar y configurar UCIs
**Para** gestionar pacientes críticos con equipamiento especializado

#### Criterios de Aceptación

- [x] Una UCI debe tener:
    - Número de UCI único
    - Capacidad de camas UCI
    - Camas con equipamiento crítico
    - Personal especializado asignado
    - Nivel de complejidad (I, II, III)
    - Estado operativo
- [x] Cada cama UCI debe tener equipamiento mínimo obligatorio
- [x] Debe controlar ratio enfermero/paciente (1:2 máximo)

#### Detalles Técnicos

**Clase**: `UCI` (`python_hospital/entidades/infraestructura/uci.py`)

**Código de ejemplo**:
```python
from python_hospital.entidades.infraestructura.uci import UCI

uci = UCI(
    numero_uci="UCI-01",
    capacidad=8,
    nivel_complejidad="III"
)

# Asignar cama UCI con equipamiento
uci.agregar_cama_uci(
    cama=cama,
    ventilador=ventilador_mecanico,
    monitor_signos=monitor_multiparametrico
)

# Validar ratio enfermeros
if not uci.validar_ratio_enfermeros():
    print("ALERTA: Ratio enfermero/paciente inadecuado")
```

---

### US-021: Registrar Quirófanos

**Como** jefe de cirugía
**Quiero** registrar quirófanos y su equipamiento
**Para** programar cirugías y controlar disponibilidad

#### Criterios de Aceptación

- [x] Un quirófano debe tener:
    - Número de quirófano único
    - Tipo de cirugía (General, Cardiovascular, Neurocirugía, etc.)
    - Equipamiento quirúrgico
    - Estado (Disponible, En uso, Limpieza, Mantenimiento)
    - Agenda de cirugías programadas
- [x] Debe poder reservar para cirugía
- [x] Debe validar disponibilidad de equipo quirúrgico

#### Detalles Técnicos

**Clase**: `Quirofano` (`python_hospital/entidades/infraestructura/quirofano.py`)

**Código de ejemplo**:
```python
from python_hospital.entidades.infraestructura.quirofano import Quirofano

quirofano = Quirofano(
    numero="QX-01",
    tipo_cirugia="Cirugía General"
)

# Agregar equipamiento
quirofano.agregar_equipamiento(mesa_quirurgica)
quirofano.agregar_equipamiento(lampara_quirurgica)

# Reservar quirófano
quirofano.reservar(
    fecha=date(2025, 11, 15),
    hora_inicio=time(8, 0),
    hora_fin=time(10, 0),
    cirugia="Colecistectomía laparoscópica"
)
```

---

### US-022: Gestionar Equipamiento Médico

**Como** ingeniero biomédico
**Quiero** registrar y controlar el equipamiento médico
**Para** asegurar disponibilidad y mantenimiento

#### Criterios de Aceptación

- [x] Un equipamiento debe tener:
    - Código de inventario único
    - Nombre del equipo
    - Tipo (Ventilador, Monitor, Bomba de infusión, etc.)
    - Marca y modelo
    - Número de serie
    - Ubicación actual
    - Estado (Operativo, Mantenimiento, Fuera de servicio)
    - Fecha de última calibración
    - Fecha de próximo mantenimiento
- [x] Debe generar alertas de mantenimiento preventivo
- [x] Debe registrar historial de uso

#### Detalles Técnicos

**Clase**: `EquipamientoMedico` (`python_hospital/entidades/infraestructura/equipamiento_medico.py`)
**Servicio**: `EquipamientoService` (`python_hospital/servicios/infraestructura/equipamiento_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.infraestructura.equipamiento_service import EquipamientoService

equipamiento_service = EquipamientoService()

equipo = equipamiento_service.registrar_equipamiento(
    codigo="EQ-VM-001",
    nombre="Ventilador Mecánico",
    tipo="Ventilador",
    marca="Dräger",
    modelo="Evita V300",
    numero_serie="VM2025-12345"
)

# Registrar mantenimiento
equipamiento_service.registrar_mantenimiento(
    equipo=equipo,
    tipo_mantenimiento="Preventivo",
    fecha=date.today(),
    proximo_mantenimiento=date(2025, 12, 1)
)

# Verificar equipos próximos a mantenimiento
equipos_mantenimiento = equipamiento_service.obtener_proximos_mantenimiento(dias=15)
```

---

## Epic 6: Sistema de Monitoreo de Signos Vitales

### US-023: Monitorear Temperatura Corporal en Tiempo Real

**Como** sistema de monitoreo UCI
**Quiero** leer la temperatura corporal del paciente continuamente
**Para** detectar alteraciones térmicas críticas

#### Criterios de Aceptación

- [x] El monitor debe:
    - Ejecutarse en thread daemon separado
    - Leer temperatura cada 3 segundos
    - Generar lecturas entre 35.0°C y 42.0°C
    - Notificar a observadores cada lectura
    - Soportar detención graceful
- [x] Implementar patrón Observer (Observable[float])
- [x] Usar Generics para tipo-seguridad

#### Detalles Técnicos

**Clase**: `MonitorTemperaturaTask` (`python_hospital/monitoreo/sensores/monitor_temperatura_task.py`)
**Patrón**: Observer (Observable[float])

**Código de ejemplo**:
```python
from python_hospital.monitoreo.sensores.monitor_temperatura_task import MonitorTemperaturaTask

# Crear monitor (thread daemon)
monitor_temp = MonitorTemperaturaTask(paciente_uci)

# Iniciar monitoreo continuo
monitor_temp.start()

# Detener cuando sea necesario
monitor_temp.detener()
monitor_temp.join(timeout=2.0)
```

**Constantes**:
```python
INTERVALO_MONITOR_TEMPERATURA = 3.0  # segundos
TEMPERATURA_MIN = 35.0  # °C (hipotermia)
TEMPERATURA_MAX = 42.0  # °C (hipertermia severa)
TEMPERATURA_CRITICA_BAJA = 36.0  # °C
TEMPERATURA_CRITICA_ALTA = 38.5  # °C
```

---

### US-024: Monitorear Presión Arterial en Tiempo Real

**Como** sistema de monitoreo UCI
**Quiero** leer la presión arterial del paciente continuamente
**Para** detectar crisis hipertensivas o hipotensión crítica

#### Criterios de Aceptación

- [x] El monitor debe:
    - Ejecutarse en thread daemon separado
    - Leer presión cada 4 segundos
    - Generar lecturas de sistólica (80-200 mmHg) y diastólica (50-120 mmHg)
    - Notificar a observadores cada lectura
    - Soportar detención graceful
- [x] Implementar patrón Observer (Observable[tuple])
- [x] Notificar tupla (sistólica, diastólica)

#### Detalles Técnicos

**Clase**: `MonitorPresionTask` (`python_hospital/monitoreo/sensores/monitor_presion_task.py`)
**Patrón**: Observer (Observable[tuple])

**Código de ejemplo**:
```python
from python_hospital.monitoreo.sensores.monitor_presion_task import MonitorPresionTask

# Crear monitor
monitor_presion = MonitorPresionTask(paciente_uci)

# Iniciar monitoreo
monitor_presion.start()

# Detener
monitor_presion.detener()
monitor_presion.join(timeout=2.0)
```

**Constantes**:
```python
INTERVALO_MONITOR_PRESION = 4.0  # segundos
PRESION_SISTOLICA_MIN = 80  # mmHg
PRESION_SISTOLICA_MAX = 200  # mmHg
PRESION_DIASTOLICA_MIN = 50  # mmHg
PRESION_DIASTOLICA_MAX = 120  # mmHg
PRESION_SISTOLICA_CRITICA = 90  # mmHg (hipotensión)
PRESION_SISTOLICA_CRITICA_ALTA = 180  # mmHg (hipertensión)
```

---

### US-025: Monitorear Frecuencia Cardíaca en Tiempo Real

**Como** sistema de monitoreo UCI
**Quiero** leer la frecuencia cardíaca del paciente continuamente
**Para** detectar arritmias, taquicardia o bradicardia

#### Criterios de Aceptación

- [x] El monitor debe:
    - Ejecutarse en thread daemon separado
    - Leer frecuencia cada 2 segundos
    - Generar lecturas entre 40 y 180 latidos/min
    - Notificar a observadores cada lectura
    - Soportar detención graceful
- [x] Implementar patrón Observer (Observable[int])

#### Detalles Técnicos

**Clase**: `MonitorFrecuenciaTask` (`python_hospital/monitoreo/sensores/monitor_frecuencia_task.py`)
**Patrón**: Observer (Observable[int])

**Código de ejemplo**:
```python
from python_hospital.monitoreo.sensores.monitor_frecuencia_task import MonitorFrecuenciaTask

# Crear monitor
monitor_fc = MonitorFrecuenciaTask(paciente_uci)

# Iniciar monitoreo
monitor_fc.start()

# Detener
monitor_fc.detener()
monitor_fc.join(timeout=2.0)
```

**Constantes**:
```python
INTERVALO_MONITOR_FRECUENCIA = 2.0  # segundos
FRECUENCIA_MIN = 40  # latidos/min (bradicardia severa)
FRECUENCIA_MAX = 180  # latidos/min (taquicardia severa)
FRECUENCIA_CRITICA_BAJA = 50  # latidos/min
FRECUENCIA_CRITICA_ALTA = 120  # latidos/min
```

---

### US-026: Sistema de Alertas Críticas Automáticas

**Como** sistema de monitoreo UCI
**Quiero** detectar signos vitales críticos automáticamente
**Para** alertar al personal médico de emergencias

#### Criterios de Aceptación

- [x] El sistema de alertas debe:
    - Ejecutarse en thread daemon separado
    - Observar todos los monitores de signos vitales
    - Evaluar valores cada 2.5 segundos
    - Generar alerta crítica cuando:
        - Temperatura < 36°C o > 38.5°C
        - Presión sistólica < 90 mmHg o > 180 mmHg
        - Frecuencia cardíaca < 50 lpm o > 120 lpm
    - Notificar a enfermeros y médicos de guardia
    - Registrar todas las alertas en bitácora
- [x] Implementar patrón Observer (observa múltiples monitores)
- [x] Generar eventos de tipo `EventoCritico`

#### Detalles Técnicos

**Clase**: `AlertaCriticaTask` (`python_hospital/monitoreo/control/alerta_critica_task.py`)
**Clase**: `EventoCritico` (`python_hospital/patrones/observer/evento_critico.py`)
**Patrón**: Observer (observa múltiples sensores)

**Código de ejemplo**:
```python
from python_hospital.monitoreo.control.alerta_critica_task import AlertaCriticaTask

# Crear sistema de alertas (observa todos los monitores)
sistema_alertas = AlertaCriticaTask(
    monitor_temperatura=monitor_temp,
    monitor_presion=monitor_presion,
    monitor_frecuencia=monitor_fc,
    paciente=paciente_uci,
    enfermero_cargo=enfermero,
    medico_guardia=medico
)

# Iniciar monitoreo de alertas
sistema_alertas.start()

# Detener sistema
sistema_alertas.detener()
sistema_alertas.join(timeout=2.0)
```

**Lógica de detección**:
```python
def evaluar_signos_criticos(self):
    if (temperatura < TEMPERATURA_CRITICA_BAJA or 
        temperatura > TEMPERATURA_CRITICA_ALTA or
        presion_sistolica < PRESION_SISTOLICA_CRITICA or
        presion_sistolica > PRESION_SISTOLICA_CRITICA_ALTA or
        frecuencia < FRECUENCIA_CRITICA_BAJA or
        frecuencia > FRECUENCIA_CRITICA_ALTA):
        
        # GENERAR ALERTA CRÍTICA
        self.generar_alerta_critica(paciente, signos_vitales)
        self.notificar_personal_medico()
```

**Constantes**:
```python
INTERVALO_EVALUACION_ALERTAS = 2.5  # segundos
```

---

## Epic 7: Administración y Facturación

### US-027: Generar Facturación por Consulta

**Como** administrativo de facturación
**Quiero** generar facturas por consultas médicas
**Para** registrar cobros y auditoría financiera

#### Criterios de Aceptación

- [x] Una factura debe contener:
    - Número de factura único
    - Fecha de emisión
    - Paciente
    - Obra social (si corresponde)
    - Consulta/Internación asociada
    - Items facturados (consultas, prácticas, medicamentos)
    - Subtotal
    - Descuentos por obra social
    - Total a pagar
- [x] Debe calcular cobertura de obra social automáticamente
- [x] Debe generar comprobante imprimible
- [x] Debe registrarse en auditoría

#### Detalles Técnicos

**Clase**: `Facturacion` (`python_hospital/entidades/administracion/facturacion.py`)
**Servicio**: `FacturacionService` (`python_hospital/servicios/administreacion/facturacion_service.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.administreacion.facturacion_service import FacturacionService

facturacion_service = FacturacionService()

# Generar factura por consulta
factura = facturacion_service.generar_factura_consulta(
    consulta=consulta,
    paciente=paciente
)

# Agregar items
factura.agregar_item("Consulta médica", 5000.00)
factura.agregar_item("Electrocardiograma", 2500.00)

# Calcular con obra social
if paciente.tiene_obra_social():
    factura.aplicar_cobertura_obra_social(paciente.get_obra_social())

# Imprimir factura
factura.imprimir()

print(f"Total a pagar: ${factura.get_total()}")
```

---

### US-028: Generar Facturación por Internación

**Como** administrativo de facturación
**Quiero** generar facturas por internaciones
**Para** cobrar por días de internación y servicios

#### Criterios de Aceptación

- [x] Una factura de internación debe incluir:
    - Días de internación × tarifa diaria
    - Medicamentos suministrados
    - Prácticas médicas realizadas
    - Uso de equipamiento especial
    - Honorarios médicos
    - Costos de enfermería
- [x] Debe calcular automáticamente días de internación
- [x] Debe aplicar cobertura de obra social
- [x] UCI tiene tarifa diferencial (3x internación general)

#### Detalles Técnicos

**Código de ejemplo**:
```python
# Generar factura por internación
factura = facturacion_service.generar_factura_internacion(
    internacion=internacion,
    paciente=paciente
)

# Cálculo automático
dias_internacion = (fecha_alta - fecha_ingreso).days
tarifa_diaria = TARIFA_INTERNACION_GENERAL  # o TARIFA_UCI

factura.agregar_item(
    f"Internación {dias_internacion} días",
    dias_internacion * tarifa_diaria
)

# Agregar medicamentos suministrados
for admin in internacion.get_administraciones():
    factura.agregar_item(
        admin.get_medicamento().get_nombre(),
        admin.get_costo()
    )
```

**Constantes**:
```python
TARIFA_INTERNACION_GENERAL = 15000.00  # por día
TARIFA_UCI = 45000.00  # por día
TARIFA_CONSULTA_AMBULATORIA = 5000.00
```

---

### US-029: Registrar Auditorías del Sistema

**Como** auditor interno
**Quiero** registrar todas las operaciones críticas del sistema
**Para** trazabilidad y cumplimiento normativo

#### Criterios de Aceptación

- [x] Una auditoría debe registrar:
    - Timestamp (fecha/hora exacta)
    - Usuario que ejecuta acción
    - Tipo de acción (Consulta, Internación, Dispensación, etc.)
    - Entidad afectada (Paciente, Medicamento, etc.)
    - Datos antes y después (si aplica)
    - Resultado (Éxito, Error)
- [x] Debe ser inmutable (no se puede modificar)
- [x] Debe persistirse automáticamente
- [x] Acciones auditables:
    - Creación/modificación de pacientes
    - Consultas y diagnósticos
    - Dispensación de medicamentos
    - Internaciones y egresos
    - Acceso a historia clínica

#### Detalles Técnicos

**Clase**: `Auditoria` (`python_hospital/entidades/administracion/auditoria.py`)

**Código de ejemplo**:
```python
from python_hospital.entidades.administracion.auditoria import Auditoria

# Registrar auditoría automáticamente
auditoria = Auditoria(
    timestamp=datetime.now(),
    usuario="Dr. Roberto Sánchez",
    accion="INTERNACION_PACIENTE",
    entidad="Paciente",
    entidad_id=paciente.get_dni(),
    resultado="EXITO",
    detalles=f"Paciente internado en sala {sala.get_numero()}"
)

# Persistir auditoría
auditoria_service.registrar(auditoria)
```

---

## Epic 8: Persistencia y Auditoría

### US-030: Persistir Registro Hospitalario Completo

**Como** administrador del sistema
**Quiero** guardar el registro hospitalario completo en disco
**Para** mantener datos permanentes entre ejecuciones

#### Criterios de Aceptación

- [x] El sistema debe:
    - Serializar todo el registro hospitalario con Pickle
    - Guardar en directorio `data/`
    - Nombre de archivo: `registro_hospitalario.dat`
    - Crear directorio si no existe
    - Incluir: pacientes, personal, salas, historias clínicas
    - Mostrar mensaje de confirmación
- [x] Si ocurre error, lanzar `PersistenciaException`
- [x] Cerrar recursos apropiadamente

#### Detalles Técnicos

**Servicio**: `PersistenciaService` (`python_hospital/servicios/administreacion/persistencia_service.py`)
**Excepción**: `PersistenciaException` (`python_hospital/excepciones/persistencia_exception.py`)

**Código de ejemplo**:
```python
from python_hospital.servicios.administreacion.persistencia_service import PersistenciaService

persistencia_service = PersistenciaService()

# Persistir registro completo
persistencia_service.persistir_registro(registro_hospitalario)
# Crea: data/registro_hospitalario.dat

# Recuperar registro
registro = PersistenciaService.leer_registro()
```

**Constantes**:
```python
DIRECTORIO_DATA = "data"
NOMBRE_ARCHIVO_REGISTRO = "registro_hospitalario.dat"
```

---

### US-031: Recuperar Registro Hospitalario desde Disco

**Como** administrador del sistema
**Quiero** recuperar el registro hospitalario guardado
**Para** continuar operaciones con datos previos

#### Criterios de Aceptación

- [x] El sistema debe:
    - Deserializar archivo `.dat` con Pickle
    - Buscar en directorio `data/`
    - Validar integridad de datos
    - Retornar RegistroHospitalario completo
    - Mostrar mensaje de confirmación
- [x] Si archivo no existe, crear registro nuevo
- [x] Si archivo corrupto, lanzar `PersistenciaException`

#### Detalles Técnicos

**Código de ejemplo**:
```python
try:
    # Intentar leer registro existente
    registro = PersistenciaService.leer_registro()
    print(f"Registro recuperado: {len(registro.get_pacientes())} pacientes")
    
except FileNotFoundError:
    # Crear nuevo registro
    registro = RegistroHospitalario()
    print("Registro hospitalario nuevo creado")
    
except PersistenciaException as e:
    print(f"Error: {e.get_user_message()}")
    print(f"Archivo: {e.get_nombre_archivo()}")
```

---

### US-032: Exportar Historia Clínica de Paciente

**Como** médico
**Quiero** exportar la historia clínica completa de un paciente
**Para** derivaciones o auditorías externas

#### Criterios de Aceptación

- [x] La exportación debe incluir:
    - Datos personales del paciente
    - Todas las consultas con fechas
    - Diagnósticos históricos
    - Tratamientos aplicados
    - Internaciones previas
    - Medicamentos suministrados
    - Resultados de estudios
- [x] Debe exportar en formato legible (texto/PDF)
- [x] Debe generar nombre de archivo único
- [x] Debe cumplir normativa de privacidad

#### Detalles Técnicos

**Código de ejemplo**:
```python
# Exportar historia clínica
historia_service.exportar_historia_clinica(
    paciente=paciente,
    formato="txt",
    directorio="exportaciones/"
)

# Genera: exportaciones/HC_43888734_20251030.txt
```

---

## Historias Técnicas (Patrones de Diseño)

### US-TECH-001: Implementar Singleton para Registro Hospitalario

**Como** arquitecto de software
**Quiero** garantizar una única instancia del registro hospitalario
**Para** compartir estado consistente en todo el sistema

#### Criterios de Aceptación

- [x] Implementar patrón Singleton thread-safe
- [x] Usar double-checked locking con Lock
- [x] Inicialización perezosa (lazy initialization)
- [x] Método `get_instance()` para acceso
- [x] Constructor `__new__` para controlar instanciación
- [x] NO permitir múltiples instancias

#### Detalles Técnicos

**Clase**: `RegistroHospitalario` (`python_hospital/patrones/singleton/registro_hospitalario.py`)
**Patrón**: Singleton

**Implementación**:
```python
from threading import Lock

class RegistroHospitalario:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:  # Thread-safe
                if cls._instance is None:  # Double-checked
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

**Uso**:
```python
# Opción 1: Instanciación directa
registro = RegistroHospitalario()

# Opción 2: Método get_instance()
registro = RegistroHospitalario.get_instance()

# Ambas retornan la MISMA instancia
assert registro is RegistroHospitalario.get_instance()
```

---

### US-TECH-002: Implementar Factory Method para Creación de Pacientes

**Como** arquitecto de software
**Quiero** centralizar creación de pacientes mediante Factory Method
**Para** desacoplar cliente de clases concretas

#### Criterios de Aceptación

- [x] Crear clase `PacienteFactory` con método estático
- [x] Soportar creación de: Ambulatorio, Internado, UCI
- [x] Usar diccionario de factories (no if/elif cascades)
- [x] Lanzar `ValueError` si tipo desconocido
- [x] Retornar tipo base `Paciente` (no tipos concretos)
- [x] NO usar lambdas - usar métodos estáticos dedicados

#### Detalles Técnicos

**Clase**: `PacienteFactory` (`python_hospital/patrones/factory/paciente_factory.py`)
**Patrón**: Factory Method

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
    def _crear_internado(**kwargs) -> PacienteInternado:
        from python_hospital.entidades.pacientes.paciente_internado import PacienteInternado
        return PacienteInternado(
            dni=kwargs['dni'],
            nombre=kwargs['nombre'],
            fecha_nacimiento=kwargs['fecha_nacimiento'],
            tipo_sangre=kwargs['tipo_sangre'],
            obra_social=kwargs.get('obra_social'),
            fecha_ingreso=kwargs['fecha_ingreso'],
            diagnostico_ingreso=kwargs['diagnostico_ingreso']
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

**Uso**:
```python
from python_hospital.patrones.factory.paciente_factory import PacienteFactory

# Cliente NO conoce clases concretas
paciente = PacienteFactory.crear_paciente(
    tipo="Ambulatorio",
    dni=43888734,
    nombre="Juan Pérez",
    fecha_nacimiento=date(1990, 5, 15),
    tipo_sangre=TipoSangre.O_POSITIVO
)
# Retorna Paciente (interfaz), no PacienteAmbulatorio (concreto)
```

---

### US-TECH-003: Implementar Factory Method para Creación de Tratamientos

**Como** arquitecto de software
**Quiero** centralizar creación de tratamientos mediante Factory Method
**Para** desacoplar cliente de clases concretas

#### Criterios de Aceptación

- [x] Crear clase `TratamientoFactory` con método estático
- [x] Soportar creación de: Ambulatorio, Internación, Intensivo
- [x] Usar diccionario de factories
- [x] Lanzar `ValueError` si tipo desconocido
- [x] Retornar tipo base `Tratamiento`
- [x] NO usar lambdas - usar métodos estáticos dedicados

#### Detalles Técnicos

**Clase**: `TratamientoFactory` (`python_hospital/patrones/factory/tratamiento_factory.py`)
**Patrón**: Factory Method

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
    def _crear_ambulatorio(**kwargs) -> Tratamiento:
        from python_hospital.entidades.atencion.tratamiento import Tratamiento
        from python_hospital.patrones.strategy.tratamiento_ambulatorio import TratamientoAmbulatorio
        
        tratamiento = Tratamiento(
            descripcion=kwargs['descripcion'],
            paciente=kwargs['paciente'],
            medico=kwargs['medico']
        )
        # Inyectar estrategia ambulatoria
        tratamiento.set_estrategia(TratamientoAmbulatorio())
        return tratamiento

    @staticmethod
    def _crear_internacion(**kwargs) -> Tratamiento:
        from python_hospital.entidades.atencion.tratamiento import Tratamiento
        from python_hospital.patrones.strategy.tratamiento_internacion import TratamientoInternacion
        
        tratamiento = Tratamiento(
            descripcion=kwargs['descripcion'],
            paciente=kwargs['paciente'],
            medico=kwargs['medico']
        )
        # Inyectar estrategia internación
        tratamiento.set_estrategia(TratamientoInternacion())
        return tratamiento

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

---

### US-TECH-004: Implementar Observer Pattern para Monitores de Signos Vitales

**Como** arquitecto de software
**Quiero** implementar patrón Observer con Generics
**Para** notificar cambios en signos vitales de forma tipo-segura

#### Criterios de Aceptación

- [x] Crear clase `Observable[T]` genérica
- [x] Crear interfaz `Observer[T]` genérica
- [x] Soportar múltiples observadores
- [x] Métodos: `agregar_observador()`, `eliminar_observador()`, `notificar_observadores()`
- [x] Monitores heredan de `Observable[T]`
- [x] Sistema de alertas hereda de `Observer[T]`
- [x] Thread-safe en notificaciones

#### Detalles Técnicos

**Clases**: `Observable[T]`, `Observer[T]`
**Patrón**: Observer

**Implementación**:
```python
from typing import Generic, TypeVar, List
from abc import ABC, abstractmethod

T = TypeVar('T')

class Observer(Generic[T], ABC):
    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """
        Método llamado cuando el Observable notifica un cambio.
        
        Args:
            evento: Valor del evento notificado
        """
        pass

class Observable(Generic[T], ABC):
    def __init__(self):
        self._observadores: List[Observer[T]] = []

    def agregar_observador(self, observador: Observer[T]) -> None:
        """Agrega un observador a la lista."""
        if observador not in self._observadores:
            self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """Elimina un observador de la lista."""
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """Notifica a todos los observadores con el evento."""
        for observador in self._observadores:
            observador.actualizar(evento)
```

**Uso**:
```python
# Monitor es Observable[float]
class MonitorTemperaturaTask(threading.Thread, Observable[float]):
    def run(self):
        while not self._detenido.is_set():
            temp = self._leer_temperatura()
            self.notificar_observadores(temp)  # Notifica float
            time.sleep(INTERVALO_MONITOR_TEMPERATURA)

# Sistema de alertas es Observer[float]
class AlertaCriticaTask(Observer[float]):
    def actualizar(self, evento: float) -> None:
        """Recibe temperatura del monitor."""
        self._ultima_temperatura = evento
        self._evaluar_alerta()
```

---

### US-TECH-005: Implementar Strategy Pattern para Tratamientos

**Como** arquitecto de software
**Quiero** implementar algoritmos intercambiables de tratamiento
**Para** permitir diferentes estrategias según tipo de paciente

#### Criterios de Aceptación

- [x] Crear interfaz `TratamientoStrategy` abstracta
- [x] Implementar `TratamientoAmbulatorio` (1-2 medicamentos, seguimiento semanal)
- [x] Implementar `TratamientoInternacion` (3-5 medicamentos, seguimiento diario)
- [x] Implementar `TratamientoIntensivo` (5-10 medicamentos, monitoreo continuo)
- [x] Inyectar estrategia en constructor/factory
- [x] Tratamientos delegan ejecución a estrategia
- [x] Estrategias usan constantes de `constantes.py`

#### Detalles Técnicos

**Interfaz**: `TratamientoStrategy` (`python_hospital/patrones/strategy/tratamiento_strategy.py`)
**Implementaciones**:
- `TratamientoAmbulatorio` (`python_hospital/patrones/strategy/tratamiento_ambulatorio.py`)
- `TratamientoInternacion` (`python_hospital/patrones/strategy/tratamiento_internacion.py`)
- `TratamientoIntensivo` (`python_hospital/patrones/strategy/tratamiento_intensivo.py`)
  **Patrón**: Strategy

**Implementación**:
```python
# Interfaz
from abc import ABC, abstractmethod

class TratamientoStrategy(ABC):
    @abstractmethod
    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        """
        Aplica el tratamiento según la estrategia específica.
        
        Args:
            tratamiento: Tratamiento a aplicar
        """
        pass

    @abstractmethod
    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        """
        Valida cantidad de medicamentos según protocolo.
        
        Args:
            tratamiento: Tratamiento a validar
            
        Returns:
            True si es válido, False si no
        """
        pass

    @abstractmethod
    def obtener_frecuencia_seguimiento(self) -> str:
        """
        Retorna la frecuencia de seguimiento requerida.
        
        Returns:
            Descripción de frecuencia (ej: "Semanal", "Diario")
        """
        pass
```

**Estrategia 1: Ambulatorio**:
```python
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy
from python_hospital.constantes import (
    MIN_MEDICAMENTOS_AMBULATORIO,
    MAX_MEDICAMENTOS_AMBULATORIO
)

class TratamientoAmbulatorio(TratamientoStrategy):
    """Estrategia para tratamientos ambulatorios."""

    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        print(f"Iniciando tratamiento ambulatorio: {tratamiento.get_descripcion()}")
        print("Protocolo: Seguimiento semanal en consultorio")
        
        # Validar medicamentos
        if not self.validar_medicamentos(tratamiento):
            raise ValueError("Cantidad de medicamentos fuera de protocolo ambulatorio")
        
        # Aplicar medicamentos
        for medicamento in tratamiento.get_medicamentos():
            print(f"  - Prescribir: {medicamento.get_nombre_generico()}")

    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        cantidad = len(tratamiento.get_medicamentos())
        return MIN_MEDICAMENTOS_AMBULATORIO <= cantidad <= MAX_MEDICAMENTOS_AMBULATORIO

    def obtener_frecuencia_seguimiento(self) -> str:
        return "Semanal"
```

**Estrategia 2: Internación**:
```python
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy
from python_hospital.constantes import (
    MIN_MEDICAMENTOS_INTERNACION,
    MAX_MEDICAMENTOS_INTERNACION
)

class TratamientoInternacion(TratamientoStrategy):
    """Estrategia para tratamientos de internación."""

    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        print(f"Iniciando tratamiento de internación: {tratamiento.get_descripcion()}")
        print("Protocolo: Seguimiento diario, enfermería 24h")
        
        if not self.validar_medicamentos(tratamiento):
            raise ValueError("Cantidad de medicamentos fuera de protocolo de internación")
        
        # Aplicar medicamentos con horarios
        for medicamento in tratamiento.get_medicamentos():
            print(f"  - Administrar: {medicamento.get_nombre_generico()}")
            print(f"    Horarios: Cada 8 horas, vía endovenosa")

    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        cantidad = len(tratamiento.get_medicamentos())
        return MIN_MEDICAMENTOS_INTERNACION <= cantidad <= MAX_MEDICAMENTOS_INTERNACION

    def obtener_frecuencia_seguimiento(self) -> str:
        return "Diario"
```

**Estrategia 3: Intensivo (UCI)**:
```python
from python_hospital.patrones.strategy.tratamiento_strategy import TratamientoStrategy
from python_hospital.constantes import (
    MIN_MEDICAMENTOS_UCI,
    MAX_MEDICAMENTOS_UCI
)

class TratamientoIntensivo(TratamientoStrategy):
    """Estrategia para tratamientos intensivos en UCI."""

    def aplicar_tratamiento(self, tratamiento: 'Tratamiento') -> None:
        print(f"Iniciando tratamiento intensivo: {tratamiento.get_descripcion()}")
        print("Protocolo: Monitoreo continuo 24/7, equipo multidisciplinario")
        
        if not self.validar_medicamentos(tratamiento):
            raise ValueError("Cantidad de medicamentos fuera de protocolo UCI")
        
        # Aplicar medicamentos con bomba de infusión
        for medicamento in tratamiento.get_medicamentos():
            print(f"  - Infusión continua: {medicamento.get_nombre_generico()}")
            print(f"    Monitoreo: Cada 30 minutos")
        
        print("  - Activar monitoreo de signos vitales")
        print("  - Asignar enfermero 1:2")

    def validar_medicamentos(self, tratamiento: 'Tratamiento') -> bool:
        cantidad = len(tratamiento.get_medicamentos())
        return MIN_MEDICAMENTOS_UCI <= cantidad <= MAX_MEDICAMENTOS_UCI

    def obtener_frecuencia_seguimiento(self) -> str:
        return "Continuo"
```

**Inyección de estrategia**:
```python
# En TratamientoFactory (ver US-TECH-003)
# La estrategia se inyecta al crear el tratamiento

# Uso en servicio
class TratamientoService:
    def iniciar_tratamiento(self, tratamiento: Tratamiento) -> None:
        """Inicia tratamiento ejecutando estrategia inyectada."""
        estrategia = tratamiento.get_estrategia()
        estrategia.aplicar_tratamiento(tratamiento)
```

**Constantes utilizadas**:
```python
# En constantes.py
MIN_MEDICAMENTOS_AMBULATORIO = 1
MAX_MEDICAMENTOS_AMBULATORIO = 2

MIN_MEDICAMENTOS_INTERNACION = 3
MAX_MEDICAMENTOS_INTERNACION = 5

MIN_MEDICAMENTOS_UCI = 5
MAX_MEDICAMENTOS_UCI = 10
```

---

### US-TECH-006: Implementar Evento Crítico para Sistema de Alertas

**Como** arquitecto de software
**Quiero** crear eventos tipados para alertas críticas
**Para** encapsular información de emergencias médicas

#### Criterios de Aceptación

- [x] Crear clase `EventoCritico` con:
    - Timestamp del evento
    - Tipo de alerta (Temperatura, Presión, Frecuencia)
    - Paciente afectado
    - Valor crítico registrado
    - Nivel de severidad (Advertencia, Crítico, Emergencia)
    - Personal notificado
- [x] Debe ser inmutable después de crear
- [x] Debe poder serializarse para logging
- [x] Debe implementar __str__ para mostrar en consola

#### Detalles Técnicos

**Clase**: `EventoCritico` (`python_hospital/patrones/observer/evento_critico.py`)

**Implementación**:
```python
from datetime import datetime
from enum import Enum

class NivelSeveridad(Enum):
    ADVERTENCIA = "Advertencia"
    CRITICO = "Crítico"
    EMERGENCIA = "Emergencia"

class TipoAlerta(Enum):
    TEMPERATURA = "Temperatura"
    PRESION = "Presión Arterial"
    FRECUENCIA = "Frecuencia Cardíaca"

class EventoCritico:
    """Evento inmutable para alertas críticas."""

    def __init__(
        self,
        tipo_alerta: TipoAlerta,
        paciente: 'Paciente',
        valor_critico: any,
        nivel_severidad: NivelSeveridad,
        personal_notificado: list
    ):
        self._timestamp = datetime.now()
        self._tipo_alerta = tipo_alerta
        self._paciente = paciente
        self._valor_critico = valor_critico
        self._nivel_severidad = nivel_severidad
        self._personal_notificado = personal_notificado.copy()

    # Getters (sin setters - inmutable)
    def get_timestamp(self) -> datetime:
        return self._timestamp

    def get_tipo_alerta(self) -> TipoAlerta:
        return self._tipo_alerta

    def get_paciente(self) -> 'Paciente':
        return self._paciente

    def get_valor_critico(self) -> any:
        return self._valor_critico

    def get_nivel_severidad(self) -> NivelSeveridad:
        return self._nivel_severidad

    def get_personal_notificado(self) -> list:
        return self._personal_notificado.copy()

    def __str__(self) -> str:
        return (
            f"[{self._nivel_severidad.value}] {self._tipo_alerta.value}\n"
            f"Paciente: {self._paciente.get_nombre()} (DNI: {self._paciente.get_dni()})\n"
            f"Valor: {self._valor_critico}\n"
            f"Timestamp: {self._timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"Personal notificado: {len(self._personal_notificado)}"
        )
```

**Uso**:
```python
# Crear evento crítico
evento = EventoCritico(
    tipo_alerta=TipoAlerta.TEMPERATURA,
    paciente=paciente_uci,
    valor_critico=39.2,
    nivel_severidad=NivelSeveridad.CRITICO,
    personal_notificado=[enfermero, medico_guardia]
)

# Mostrar evento
print(evento)

# Output:
# [Crítico] Temperatura
# Paciente: Carlos Gómez (DNI: 38555666)
# Valor: 39.2
# Timestamp: 2025-10-30 14:32:15
# Personal notificado: 2
```

---

## Resumen de Cobertura Funcional

### Totales por Epic

| Epic | Historias | Completadas | Cobertura |
|------|-----------|-------------|-----------|
| Epic 1: Gestión de Pacientes | 6 | 6 | 100% |
| Epic 2: Gestión de Personal Médico | 3 | 3 | 100% |
| Epic 3: Sistema de Atención Médica | 5 | 5 | 100% |
| Epic 4: Gestión de Farmacia | 3 | 3 | 100% |
| Epic 5: Infraestructura Hospitalaria | 5 | 5 | 100% |
| Epic 6: Sistema de Monitoreo | 4 | 4 | 100% |
| Epic 7: Administración y Facturación | 3 | 3 | 100% |
| Epic 8: Persistencia y Auditoría | 3 | 3 | 100% |
| Historias Técnicas (Patrones) | 6 | 6 | 100% |
| **TOTAL** | **38** | **38** | **100%** |

### Patrones de Diseño Cubiertos

- [x] **SINGLETON** - RegistroHospitalario (instancia única del registro central)
- [x] **FACTORY METHOD** - PacienteFactory (creación de tipos de pacientes)
- [x] **FACTORY METHOD** - TratamientoFactory (creación de tipos de tratamientos)
- [x] **OBSERVER** - Monitores de signos vitales y sistema de alertas
- [x] **STRATEGY** - Tratamientos diferenciados (Ambulatorio, Internación, UCI)

### Funcionalidades Completas

#### Gestión de Pacientes
- [x] Registro de pacientes con datos completos
- [x] 3 tipos de pacientes: Ambulatorio, Internado, UCI
- [x] Historia clínica completa
- [x] Registro de signos vitales
- [x] Gestión de obra social

#### Personal Médico
- [x] Registro de médicos con especialidad y matrícula
- [x] Registro de enfermeros con turnos
- [x] Sistema de guardias médicas 24/7
- [x] Asignación de personal a pacientes

#### Atención Médica
- [x] Consultas médicas ambulatorias
- [x] Diagnósticos con código CIE-10
- [x] Tratamientos con Strategy Pattern
- [x] Recetas médicas
- [x] Internaciones y egresos

#### Farmacia
- [x] Catálogo de medicamentos
- [x] Control de stock con alertas
- [x] Dispensación con validación de recetas
- [x] Control de vencimientos

#### Infraestructura
- [x] Gestión de salas por tipo
- [x] Control de camas y disponibilidad
- [x] UCI con equipamiento especializado
- [x] Quirófanos con agenda
- [x] Equipamiento médico con mantenimiento

#### Monitoreo UCI
- [x] Monitor de temperatura (thread daemon, cada 3s)
- [x] Monitor de presión arterial (thread daemon, cada 4s)
- [x] Monitor de frecuencia cardíaca (thread daemon, cada 2s)
- [x] Sistema de alertas críticas automáticas
- [x] Notificación a personal médico

#### Administración
- [x] Facturación de consultas
- [x] Facturación de internaciones
- [x] Sistema de auditoría completo
- [x] Persistencia con Pickle
- [x] Exportación de historias clínicas

### Aspectos Técnicos

- [x] PEP 8 compliance 100%
- [x] Type hints con TYPE_CHECKING para evitar imports circulares
- [x] Constantes centralizadas en `constantes.py`
- [x] Excepciones personalizadas con jerarquía
- [x] Threading con graceful shutdown
- [x] Código limpio sin lambdas
- [x] Defensive copies en listas
- [x] Validaciones exhaustivas
- [x] Logging de auditoría
- [x] Serialización con Pickle
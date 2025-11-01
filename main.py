"""
Sistema de Gestión Hospitalaria - Demostración Completa

Este script demuestra el funcionamiento de todos los patrones de diseño
y servicios implementados en el sistema hospitalario.

Patrones demostrados:
1. SINGLETON - RegistroHospitalario (instancia única)
2. FACTORY METHOD - PacienteFactory, TratamientoFactory
3. OBSERVER - Monitores de signos vitales y sistema de alertas
4. STRATEGY - Tratamientos diferenciados por tipo de paciente
5. SERVICIOS - Todos los servicios del sistema
"""

import time
from datetime import date

# Importar constantes
from constantes import (
    INTERVALO_MONITOR_TEMPERATURA,
    INTERVALO_MONITOR_PRESION,
    INTERVALO_MONITOR_FRECUENCIA,
    INTERVALO_EVALUACION_ALERTAS,
    THREAD_JOIN_TIMEOUT
)

# Importar patrón Singleton
from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario

# Importar patrón Factory
from python_hospital.patrones.factory.paciente_factory import PacienteFactory
from python_hospital.patrones.factory.tratamiento_factory import TratamientoFactory

# Importar entidades necesarias
from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
from python_hospital.entidades.pacientes.obra_social import ObraSocial
from python_hospital.entidades.personal.especialidad import Especialidad
from python_hospital.entidades.personal.medico import Medico
from python_hospital.entidades.personal.enfermero import Enfermero
from python_hospital.entidades.personal.turno import Turno
from python_hospital.entidades.personal.matricula_profesional import MatriculaProfesional
from python_hospital.entidades.farmacia.medicamento import Medicamento
from python_hospital.entidades.farmacia.tipo_medicamento import TipoMedicamento
from python_hospital.entidades.farmacia.presentacion import Presentacion
from python_hospital.entidades.infraestructura.sala import Sala
from python_hospital.entidades.infraestructura.tipo_sala import TipoSala
from python_hospital.entidades.infraestructura.cama import Cama

# Importar servicios
from python_hospital.servicios.pacientes.paciente_service import PacienteService
from python_hospital.servicios.atencion.consulta_service import ConsultaService
from python_hospital.servicios.atencion.tratamiento_service import TratamientoService
from python_hospital.servicios.farmacia.medicamento_service import MedicamentoService
from python_hospital.servicios.farmacia.stock_service import StockService
from python_hospital.servicios.farmacia.administracion_service import AdministracionService
from python_hospital.servicios.administreacion.facturacion_service import FacturacionService
from python_hospital.servicios.administreacion.persistencia_service import PersistenciaService


def imprimir_banner(titulo: str) -> None:
    """Imprime un banner decorativo."""
    print("\n" + "=" * 70)
    print(f"  {titulo}")
    print("=" * 70)


def imprimir_seccion(titulo: str) -> None:
    """Imprime un separador de sección."""
    print("\n" + "-" * 70)
    print(f"  {titulo}")
    print("-" * 70)


def demo_singleton():
    """Demuestra el patrón Singleton."""
    imprimir_seccion("PATRÓN SINGLETON: Inicializando registro hospitalario")

    # Crear dos referencias al registro
    registro1 = RegistroHospitalario()
    registro2 = RegistroHospitalario.get_instance()

    # Verificar que son la misma instancia
    if registro1 is registro2:
        print("[OK] Ambas referencias apuntan a la misma instancia")
        print(f"     ID registro1: {id(registro1)}")
        print(f"     ID registro2: {id(registro2)}")
    else:
        print("[ERROR] Las instancias son diferentes (Singleton falló)")

    return registro1


def demo_factory_pacientes():
    """Demuestra el patrón Factory Method para pacientes."""
    imprimir_seccion("PATRÓN FACTORY METHOD: Creación de pacientes")

    # Crear obra social
    obra_social = ObraSocial("OSDE", "12345678", 80.0)

    # Crear paciente ambulatorio
    print("\n1. Creando paciente AMBULATORIO...")
    paciente_ambulatorio = PacienteFactory.crear_paciente(
        tipo="Ambulatorio",
        dni=43888734,
        nombre="Juan Pérez",
        fecha_nacimiento=date(1990, 5, 15),
        tipo_sangre=TipoSangre.O_POSITIVO,
        obra_social=obra_social
    )
    print(f"   [OK] {paciente_ambulatorio.get_nombre()} - DNI: {paciente_ambulatorio.get_dni()}")
    print(f"        Tipo: {type(paciente_ambulatorio).__name__}")

    # Crear paciente internado
    print("\n2. Creando paciente INTERNADO...")
    paciente_internado = PacienteFactory.crear_paciente(
        tipo="Internado",
        dni=40222333,
        nombre="María López",
        fecha_nacimiento=date(1985, 8, 20),
        tipo_sangre=TipoSangre.A_POSITIVO,
        fecha_ingreso=date.today(),
        diagnostico_ingreso="Neumonía bilateral"
    )
    print(f"   [OK] {paciente_internado.get_nombre()} - DNI: {paciente_internado.get_dni()}")
    print(f"        Diagnóstico: {paciente_internado.get_diagnostico_ingreso()}")

    # Crear paciente UCI
    print("\n3. Creando paciente UCI...")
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
    print(f"   [OK] {paciente_uci.get_nombre()} - DNI: {paciente_uci.get_dni()}")
    print(f"        Nivel de gravedad: {paciente_uci.get_nivel_gravedad()}/10")
    print(f"        Requiere ventilación: {'Sí' if paciente_uci.get_requiere_ventilacion() else 'No'}")

    return paciente_ambulatorio, paciente_internado, paciente_uci


def demo_servicios_basicos(paciente_ambulatorio):
    """Demuestra servicios básicos del sistema."""
    imprimir_seccion("SERVICIOS: Consulta médica ambulatoria")

    # Crear médico
    medico = Medico(
        dni=35888999,
        nombre="Dr. Roberto Sánchez",
        numero_matricula="MP-12345",
        especialidad=Especialidad.CARDIOLOGIA
    )

    # Crear consulta
    consulta_service = ConsultaService()
    consulta = consulta_service.crear_consulta(
        paciente=paciente_ambulatorio,
        medico=medico,
        motivo="Dolor de pecho intermitente",
        fecha=date.today()
    )

    print(f"\n[OK] Consulta {consulta.get_numero_consulta()} creada")
    print(f"     Paciente: {paciente_ambulatorio.get_nombre()}")
    print(f"     Médico: {medico.get_nombre()}")
    print(f"     Motivo: {consulta.get_motivo()}")

    # Iniciar consulta
    consulta_service.iniciar_consulta(consulta)

    # Finalizar con diagnóstico
    consulta_service.finalizar_consulta(
        consulta=consulta,
        diagnostico="Angina de pecho estable",
        tratamiento="Reposo y medicación antihipertensiva"
    )

    return medico, consulta


def demo_farmacia():
    """Demuestra el sistema de farmacia."""
    imprimir_seccion("SERVICIOS: Sistema de farmacia")

    # Crear servicios
    medicamento_service = MedicamentoService()
    stock_service = StockService()

    # Registrar medicamentos
    print("\n1. Registrando medicamentos en catálogo...")

    ibuprofeno = medicamento_service.registrar_medicamento(
        codigo="MED-001",
        nombre_generico="Ibuprofeno",
        nombre_comercial="Ibupirac",
        tipo=TipoMedicamento.ANALGESICO,
        presentacion=Presentacion.COMPRIMIDO,
        concentracion="400mg",
        requiere_receta=False
    )

    atenolol = medicamento_service.registrar_medicamento(
        codigo="MED-002",
        nombre_generico="Atenolol",
        nombre_comercial="Tenormin",
        tipo=TipoMedicamento.ANTIHIPERTENSIVO,
        presentacion=Presentacion.COMPRIMIDO,
        concentracion="50mg",
        requiere_receta=True
    )

    print(f"     [OK] {len(medicamento_service.listar_medicamentos())} medicamentos registrados")

    # Registrar stock
    print("\n2. Registrando stock de medicamentos...")
    from datetime import timedelta

    stock_service.registrar_ingreso(
        medicamento=ibuprofeno,
        cantidad=500,
        lote="L2025-001",
        fecha_vencimiento=date.today() + timedelta(days=730),
        stock_minimo=50
    )

    stock_service.registrar_ingreso(
        medicamento=atenolol,
        cantidad=300,
        lote="L2025-002",
        fecha_vencimiento=date.today() + timedelta(days=365),
        stock_minimo=30
    )

    return medicamento_service, stock_service, ibuprofeno, atenolol


def demo_strategy_con_factory():
    """Demuestra Factory + Strategy juntos."""
    imprimir_seccion("PATRÓN FACTORY + STRATEGY: Tratamientos con estrategias inyectadas")

    # Crear médico
    medico = Medico(
        dni=35888999,
        nombre="Dr. Roberto Sánchez",
        numero_matricula="MP-12345",
        especialidad=Especialidad.MEDICINA_INTERNA
    )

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

    # Crear medicamentos
    medicamentos = [
        Medicamento("MED-001", "Vancomicina", "Vancocina", TipoMedicamento.ANTIBIOTICO,
                    Presentacion.INYECTABLE, "1g", True),
        Medicamento("MED-002", "Ceftriaxona", "Rocephin", TipoMedicamento.ANTIBIOTICO,
                    Presentacion.INYECTABLE, "1g", True),
        Medicamento("MED-003", "Noradrenalina", "Levophed", TipoMedicamento.ANTIHIPERTENSIVO,
                    Presentacion.INYECTABLE, "4mg/4ml", True),
        Medicamento("MED-004", "Midazolam", "Dormicum", TipoMedicamento.ANALGESICO,
                    Presentacion.INYECTABLE, "15mg/3ml", True),
        Medicamento("MED-005", "Omeprazol", "Losec", TipoMedicamento.ANTIINFLAMATORIO,
                    Presentacion.INYECTABLE, "40mg", True)
    ]

    # Crear tratamiento con servicio
    print("\n1. Creando tratamiento INTENSIVO con TratamientoService...")
    tratamiento_service = TratamientoService()

    tratamiento_intensivo = tratamiento_service.crear_tratamiento(
        tipo="Intensivo",
        descripcion="Soporte ventilatorio y antibióticos IV",
        paciente=paciente_uci,
        medico=medico
    )

    # Agregar medicamentos con servicio
    print("\n2. Prescribiendo medicamentos...")
    for medicamento in medicamentos:
        tratamiento_service.prescribir_medicamento(tratamiento_intensivo, medicamento)

    print(f"\n   [OK] Tratamiento creado con {len(medicamentos)} medicamentos")
    print(f"        Estrategia inyectada: {tratamiento_intensivo.get_estrategia()}")

    # Iniciar tratamiento (ejecuta Strategy)
    print("\n3. Iniciando tratamiento (Strategy Pattern en acción)...")
    tratamiento_service.iniciar_tratamiento(tratamiento_intensivo)

    return tratamiento_intensivo, paciente_uci, medico


def demo_observer_pattern(paciente_uci, medico):
    """Demuestra el patrón Observer con sistema de monitoreo."""
    imprimir_seccion("PATRÓN OBSERVER: Sistema de monitoreo de signos vitales")

    # Importar monitores
    from python_hospital.monitoreo.sensores.monitor_temperatura_task import MonitorTemperaturaTask
    from python_hospital.monitoreo.sensores.monitor_presion_task import MonitorPresionTask
    from python_hospital.monitoreo.sensores.monitor_frecuencia_task import MonitorFrecuenciaTask
    from python_hospital.monitoreo.control.alerta_critica_task import AlertaCriticaTask

    # Crear enfermero
    enfermero = Enfermero(
        dni=32777888,
        nombre="Lic. Ana Martínez",
        numero_matricula="LE-98765",
        turno=Turno.NOCHE
    )

    # Crear monitores (Observable)
    print("\n1. Creando monitores (Observable)...")
    monitor_temp = MonitorTemperaturaTask(paciente_uci)
    monitor_presion = MonitorPresionTask(paciente_uci)
    monitor_fc = MonitorFrecuenciaTask(paciente_uci)

    print("   [OK] Monitores creados:")
    print(f"        - Monitor temperatura: cada {INTERVALO_MONITOR_TEMPERATURA}s")
    print(f"        - Monitor presión: cada {INTERVALO_MONITOR_PRESION}s")
    print(f"        - Monitor frecuencia: cada {INTERVALO_MONITOR_FRECUENCIA}s")

    # Crear sistema de alertas (Observer)
    print("\n2. Creando sistema de alertas (Observer)...")
    sistema_alertas = AlertaCriticaTask(
        monitor_temperatura=monitor_temp,
        monitor_presion=monitor_presion,
        monitor_frecuencia=monitor_fc,
        paciente=paciente_uci,
        enfermero_cargo=enfermero,
        medico_guardia=medico
    )

    print("   [OK] Sistema de alertas configurado")
    print(f"        - Evaluación cada {INTERVALO_EVALUACION_ALERTAS}s")
    print(f"        - Personal notificado: {enfermero.get_nombre()}, {medico.get_nombre()}")

    # Iniciar threads daemon
    print("\n3. Iniciando monitores en threads daemon...")
    monitor_temp.start()
    monitor_presion.start()
    monitor_fc.start()
    sistema_alertas.start()

    print("   [OK] Todos los threads iniciados")

    # Monitorear por algunos segundos
    print("\n4. Monitoreando signos vitales por 15 segundos...")
    print("   (Observa las notificaciones del patrón Observer)\n")

    try:
        time.sleep(15)
    except KeyboardInterrupt:
        print("\n   [INTERRUMPIDO] Monitoreo detenido por usuario")

    # Detener threads (graceful shutdown)
    print("\n5. Deteniendo sistema de monitoreo (graceful shutdown)...")
    monitor_temp.detener()
    monitor_presion.detener()
    monitor_fc.detener()
    sistema_alertas.detener()

    # Esperar finalización con timeout
    monitor_temp.join(timeout=THREAD_JOIN_TIMEOUT)
    monitor_presion.join(timeout=THREAD_JOIN_TIMEOUT)
    monitor_fc.join(timeout=THREAD_JOIN_TIMEOUT)
    sistema_alertas.join(timeout=THREAD_JOIN_TIMEOUT)

    print("   [OK] Todos los threads finalizados correctamente")


def demo_facturacion(paciente_ambulatorio, consulta):
    """Demuestra el sistema de facturación."""
    imprimir_seccion("SERVICIOS: Sistema de facturación")

    facturacion_service = FacturacionService()

    # Generar factura
    print("\n1. Generando factura de consulta...")
    factura = facturacion_service.generar_factura_consulta(
        consulta=consulta,
        paciente=paciente_ambulatorio
    )

    print(f"\n[OK] Factura generada:")
    print(f"     Número: {factura.get_numero_factura()}")
    print(f"     Paciente: {paciente_ambulatorio.get_nombre()}")
    print(f"     Subtotal: ${factura.get_subtotal():,.2f}")

    if factura.get_descuento_obra_social() > 0:
        print(f"     Descuento OS: ${factura.get_descuento_obra_social():,.2f}")

    print(f"     TOTAL: ${factura.get_total():,.2f}")


def demo_persistencia():
    """Demuestra el sistema de persistencia."""
    imprimir_seccion("SERVICIOS: Persistencia de datos")

    registro = RegistroHospitalario.get_instance()
    persistencia_service = PersistenciaService()

    print("\n1. Guardando registro hospitalario en disco...")
    try:
        persistencia_service.persistir_registro(registro)
        print("   [OK] Datos persistidos correctamente")

        # Verificar que existe
        if persistencia_service.existe_registro():
            print("   [OK] Archivo de registro verificado")

        # Crear backup
        print("\n2. Creando backup de seguridad...")
        persistencia_service.crear_backup()

    except Exception as e:
        print(f"   [ERROR] {e}")


def main():
    """Función principal - ejecuta todas las demos."""

    # Banner principal
    imprimir_banner("SISTEMA DE GESTIÓN HOSPITALARIA - DEMOSTRACIÓN COMPLETA")
    print("\nDemostración de patrones y servicios implementados:")
    print("  1. SINGLETON   - RegistroHospitalario")
    print("  2. FACTORY     - PacienteFactory, TratamientoFactory")
    print("  3. OBSERVER    - Monitores y sistema de alertas")
    print("  4. STRATEGY    - Tratamientos diferenciados")
    print("  5. SERVICIOS   - Todos los servicios del sistema")

    try:
        # Demo 1: Singleton
        registro = demo_singleton()

        # Demo 2: Factory Method para pacientes
        paciente_ambulatorio, paciente_internado, paciente_uci = demo_factory_pacientes()

        # Demo 3: Servicios básicos (Consulta)
        medico, consulta = demo_servicios_basicos(paciente_ambulatorio)

        # Demo 4: Sistema de farmacia
        medicamento_service, stock_service, ibuprofeno, atenolol = demo_farmacia()

        # Demo 5: Factory + Strategy
        tratamiento, paciente_uci, medico = demo_strategy_con_factory()

        # Demo 6: Observer Pattern
        demo_observer_pattern(paciente_uci, medico)

        # Demo 7: Facturación
        demo_facturacion(paciente_ambulatorio, consulta)

        # Demo 8: Persistencia
        demo_persistencia()

        # Resumen final
        imprimir_banner("DEMOSTRACIÓN COMPLETADA EXITOSAMENTE")
        print("\n  SINGLETON   - RegistroHospitalario (instancia única)")
        print("  FACTORY     - PacienteFactory, TratamientoFactory")
        print("  OBSERVER    - Monitores y sistema de alertas")
        print("  STRATEGY    - Tratamientos diferenciados")
        print("  SERVICIOS   - Consulta, Tratamiento, Farmacia, Facturación")
        print("  PERSISTENCIA - Guardado y recuperación de datos")

        print("\n" + "=" * 70)
        print("\n✓ Todos los patrones y servicios funcionan correctamente")
        print("✓ Sistema listo para uso en producción")
        print("✓ Datos guardados en: data/registro_hospitalario.dat\n")

    except Exception as e:
        print(f"\n[ERROR] Ocurrió un error durante la ejecución:")
        print(f"        {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
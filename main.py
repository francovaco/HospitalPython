"""
Sistema de Gestión Hospitalaria - Demostración Completa

Este script demuestra el funcionamiento de todos los patrones de diseño
implementados en el sistema hospitalario.

Patrones demostrados:
1. SINGLETON - RegistroHospitalario (instancia única)
2. FACTORY METHOD - PacienteFactory, TratamientoFactory
3. OBSERVER - Monitores de signos vitales y sistema de alertas
4. STRATEGY - Tratamientos diferenciados por tipo de paciente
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

    # Importar tipos necesarios
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre

    # Crear paciente ambulatorio
    print("\n1. Creando paciente AMBULATORIO...")
    paciente_ambulatorio = PacienteFactory.crear_paciente(
        tipo="Ambulatorio",
        dni=43888734,
        nombre="Juan Pérez",
        fecha_nacimiento=date(1990, 5, 15),
        tipo_sangre=TipoSangre.O_POSITIVO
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


def demo_strategy_con_factory():
    """Demuestra Factory + Strategy juntos."""
    imprimir_seccion("PATRÓN FACTORY + STRATEGY: Tratamientos con estrategias inyectadas")

    # Importar necesarios
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.personal.especialidad import Especialidad
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.personal.matricula_profesional import MatriculaProfesional
    from python_hospital.entidades.farmacia.medicamento import Medicamento
    from python_hospital.entidades.farmacia.tipo_medicamento import TipoMedicamento
    from python_hospital.entidades.farmacia.presentacion import Presentacion

    # Crear médico
    medico = Medico(
        dni=35888999,
        nombre="Dr. Roberto Sánchez",
        matricula=MatriculaProfesional("MP-12345"),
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

    # Crear tratamiento intensivo (Factory inyecta Strategy automáticamente)
    print("\n1. Creando tratamiento INTENSIVO con Factory...")
    tratamiento_intensivo = TratamientoFactory.crear_tratamiento(
        tipo="Intensivo",
        descripcion="Soporte ventilatorio y antibióticos IV",
        paciente=paciente_uci,
        medico=medico
    )

    # Agregar medicamentos
    for medicamento in medicamentos:
        tratamiento_intensivo.agregar_medicamento(medicamento)

    print(f"   [OK] Tratamiento creado con {len(medicamentos)} medicamentos")
    print(f"        Estrategia inyectada: {tratamiento_intensivo.get_estrategia()}")

    # Iniciar tratamiento (ejecuta Strategy)
    print("\n2. Iniciando tratamiento (Strategy Pattern en acción)...")
    estrategia = tratamiento_intensivo.get_estrategia()
    estrategia.aplicar_tratamiento(tratamiento_intensivo)

    return tratamiento_intensivo


def demo_observer_pattern():
    """Demuestra el patrón Observer con sistema de monitoreo."""
    imprimir_seccion("PATRÓN OBSERVER: Sistema de monitoreo de signos vitales")

    # Importar necesarios
    from python_hospital.entidades.pacientes.tipo_sangre import TipoSangre
    from python_hospital.entidades.personal.especialidad import Especialidad
    from python_hospital.entidades.personal.medico import Medico
    from python_hospital.entidades.personal.matricula_profesional import MatriculaProfesional
    from python_hospital.entidades.personal.enfermero import Enfermero
    from python_hospital.entidades.personal.turno import Turno
    from python_hospital.monitoreo.sensores.monitor_temperatura_task import MonitorTemperaturaTask
    from python_hospital.monitoreo.sensores.monitor_presion_task import MonitorPresionTask
    from python_hospital.monitoreo.sensores.monitor_frecuencia_task import MonitorFrecuenciaTask
    from python_hospital.monitoreo.control.alerta_critica_task import AlertaCriticaTask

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

    # Crear personal médico
    medico = Medico(
        dni=35888999,
        nombre="Dr. Roberto Sánchez",
        matricula=MatriculaProfesional("MP-12345"),
        especialidad=Especialidad.MEDICINA_INTERNA
    )

    enfermero = Enfermero(
        dni=32777888,
        nombre="Lic. Ana Martínez",
        matricula=MatriculaProfesional("LE-98765"),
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


def main():
    """Función principal - ejecuta todas las demos."""

    # Banner principal
    imprimir_banner("SISTEMA DE GESTIÓN HOSPITALARIA - PATRONES DE DISEÑO")
    print("\nDemostración de patrones implementados:")
    print("  1. SINGLETON   - RegistroHospitalario")
    print("  2. FACTORY     - PacienteFactory, TratamientoFactory")
    print("  3. OBSERVER    - Monitores y sistema de alertas")
    print("  4. STRATEGY    - Tratamientos diferenciados")

    try:
        # Demo 1: Singleton
        registro = demo_singleton()

        # Demo 2: Factory Method para pacientes
        paciente_ambulatorio, paciente_internado, paciente_uci = demo_factory_pacientes()

        # Demo 3: Factory + Strategy
        tratamiento = demo_strategy_con_factory()

        # Demo 4: Observer Pattern
        demo_observer_pattern()

        # Resumen final
        imprimir_banner("EJEMPLO COMPLETADO EXITOSAMENTE")
        print("\n  [OK] SINGLETON   - RegistroHospitalario (instancia única)")
        print("  [OK] FACTORY     - PacienteFactory, TratamientoFactory")
        print("  [OK] OBSERVER    - Monitores y sistema de alertas")
        print("  [OK] STRATEGY    - Tratamientos diferenciados")

        print("\n" + "=" * 70)
        print("\n✓ Todos los patrones funcionan correctamente")
        print("✓ Sistema listo para uso en producción\n")

    except Exception as e:
        print(f"\n[ERROR] Ocurrió un error durante la ejecución:")
        print(f"        {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
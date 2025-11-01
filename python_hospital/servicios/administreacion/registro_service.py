"""
Servicio de gestión del registro hospitalario.

Proporciona operaciones de alto nivel sobre el registro singleton.
"""

from python_hospital.patrones.singleton.registro_hospitalario import RegistroHospitalario


class RegistroService:
    """Servicio para operaciones del registro hospitalario."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registro = RegistroHospitalario.get_instance()

    def obtener_estadisticas(self) -> dict:
        """
        Obtiene estadísticas generales del hospital.

        Returns:
            Diccionario con estadísticas
        """
        return {
            'pacientes_totales': len(self._registro.get_pacientes()),
            'medicos_totales': len(self._registro.get_medicos()),
            'enfermeros_totales': len(self._registro.get_enfermeros()),
            'salas_totales': len(self._registro.get_salas()),
            'historias_clinicas': len(self._registro.get_historias_clinicas())
        }

    def mostrar_resumen(self) -> None:
        """Muestra un resumen del estado del hospital."""
        stats = self.obtener_estadisticas()

        print("=" * 70)
        print("RESUMEN DEL SISTEMA HOSPITALARIO")
        print("=" * 70)
        print(f"Pacientes registrados:     {stats['pacientes_totales']}")
        print(f"Médicos registrados:       {stats['medicos_totales']}")
        print(f"Enfermeros registrados:    {stats['enfermeros_totales']}")
        print(f"Salas registradas:         {stats['salas_totales']}")
        print(f"Historias clínicas:        {stats['historias_clinicas']}")
        print("=" * 70)

    def limpiar_sistema(self) -> None:
        """
        Limpia todos los datos del sistema.

        ADVERTENCIA: Esta operación elimina todos los datos.
        """
        confirmacion = input("¿Está seguro de limpiar todos los datos? (si/no): ")
        if confirmacion.lower() == 'si':
            self._registro.limpiar_registro()
            print("[OK] Sistema limpiado correctamente")
        else:
            print("Operación cancelada")
"""
Servicio de gestión de medicamentos.

Proporciona operaciones para gestionar el catálogo de medicamentos.
"""

from typing import List, Dict, TYPE_CHECKING

from python_hospital.entidades.farmacia.medicamento import Medicamento

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.tipo_medicamento import TipoMedicamento
    from python_hospital.entidades.farmacia.presentacion import Presentacion


class MedicamentoService:
    """Servicio para gestión de medicamentos."""

    def __init__(self):
        """Inicializa el servicio."""
        self._catalogo: Dict[str, Medicamento] = {}

    def registrar_medicamento(
            self,
            codigo: str,
            nombre_generico: str,
            nombre_comercial: str,
            tipo: 'TipoMedicamento',
            presentacion: 'Presentacion',
            concentracion: str,
            requiere_receta: bool = True
    ) -> Medicamento:
        """
        Registra un medicamento en el catálogo.

        Args:
            codigo: Código único del medicamento
            nombre_generico: Nombre genérico (DCI)
            nombre_comercial: Nombre comercial
            tipo: Tipo de medicamento
            presentacion: Presentación farmacéutica
            concentracion: Concentración/dosis
            requiere_receta: Si requiere receta médica

        Returns:
            Medicamento registrado

        Raises:
            ValueError: Si el código ya existe
        """
        if codigo in self._catalogo:
            raise ValueError(f"Ya existe un medicamento con código {codigo}")

        medicamento = Medicamento(
            codigo=codigo,
            nombre_generico=nombre_generico,
            nombre_comercial=nombre_comercial,
            tipo=tipo,
            presentacion=presentacion,
            concentracion=concentracion,
            requiere_receta=requiere_receta
        )

        self._catalogo[codigo] = medicamento
        return medicamento

    def buscar_medicamento(self, codigo: str) -> Medicamento:
        """
        Busca un medicamento por código.

        Args:
            codigo: Código del medicamento

        Returns:
            Medicamento encontrado

        Raises:
            ValueError: Si no existe el medicamento
        """
        medicamento = self._catalogo.get(codigo)
        if medicamento is None:
            raise ValueError(f"No existe medicamento con código {codigo}")
        return medicamento

    def listar_medicamentos(self) -> List[Medicamento]:
        """
        Lista todos los medicamentos del catálogo.

        Returns:
            Lista de medicamentos
        """
        return list(self._catalogo.values())

    def buscar_por_nombre(self, nombre: str) -> List[Medicamento]:
        """
        Busca medicamentos por nombre (genérico o comercial).

        Args:
            nombre: Nombre a buscar (parcial)

        Returns:
            Lista de medicamentos que coinciden
        """
        nombre_lower = nombre.lower()
        resultado = []

        for medicamento in self._catalogo.values():
            if (nombre_lower in medicamento.get_nombre_generico().lower() or
                    nombre_lower in medicamento.get_nombre_comercial().lower()):
                resultado.append(medicamento)

        return resultado

"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/farmacia
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/farmacia/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: administracion_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/farmacia/administracion_service.py
# ================================================================================

"""
Servicio de administración/dispensación de medicamentos.

Proporciona operaciones para dispensar medicamentos con recetas.
"""

from typing import TYPE_CHECKING

from python_hospital.entidades.farmacia.administracion import Administracion
from python_hospital.excepciones.medicamento_agotado_exception import MedicamentoAgotadoException

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.receta_medica import RecetaMedica


class AdministracionService:
    """Servicio para dispensación de medicamentos."""

    def __init__(self, stock_service):
        """
        Inicializa el servicio.

        Args:
            stock_service: Servicio de stock
        """
        self._stock_service = stock_service

    def dispensar_receta(
            self,
            receta: 'RecetaMedica',
            farmaceutico: str
    ) -> Administracion:
        """
        Dispensa medicamentos de una receta.

        Args:
            receta: Receta médica a dispensar
            farmaceutico: Nombre del farmacéutico

        Returns:
            Administración/dispensación realizada

        Raises:
            ValueError: Si la receta no está vigente
            MedicamentoAgotadoException: Si no hay stock suficiente
        """
        # Validar receta vigente
        if not receta.esta_vigente():
            raise ValueError("La receta no está vigente o ya fue dispensada")

        # Crear administración
        administracion = Administracion(
            receta=receta,
            farmaceutico=farmaceutico
        )

        # Dispensar cada medicamento
        for medicamento, dosis, duracion in receta.get_medicamentos():
            # Verificar stock (asumimos 1 unidad por medicamento)
            cantidad_necesaria = 1
            stock_actual = self._stock_service.obtener_stock(medicamento)

            if stock_actual < cantidad_necesaria:
                raise MedicamentoAgotadoException(
                    medicamento=medicamento,
                    stock_actual=stock_actual,
                    cantidad_solicitada=cantidad_necesaria
                )

            # Dispensar
            self._stock_service.registrar_salida(medicamento, cantidad_necesaria)
            administracion.agregar_medicamento_dispensado(medicamento, cantidad_necesaria)

        # Marcar receta como dispensada
        receta.marcar_como_dispensada()

        print(f"[OK] Receta {receta.get_numero_receta()} dispensada correctamente")

        return administracion

    def validar_receta(self, receta: 'RecetaMedica') -> bool:
        """
        Valida una receta médica.

        Args:
            receta: Receta a validar

        Returns:
            True si la receta es válida
        """
        # Verificar vigencia
        if not receta.esta_vigente():
            return False

        # Verificar matrícula del médico
        medico = receta.get_medico()
        if not medico.puede_atender():
            return False

        return True

# ================================================================================
# ARCHIVO 3/4: medicamento_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/farmacia/medicamento_service.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 4/4: stock_service.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/servicios/farmacia/stock_service.py
# ================================================================================

"""
Servicio de gestión de stock de farmacia.

Proporciona operaciones para controlar inventario y vencimientos.
"""

from typing import List, Dict, TYPE_CHECKING
from datetime import date, timedelta

from python_hospital.entidades.farmacia.stock_farmacia import StockFarmacia
from constantes import DIAS_ALERTA_VENCIMIENTO

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class StockService:
    """Servicio para gestión de stock de medicamentos."""

    def __init__(self):
        """Inicializa el servicio."""
        self._stocks: Dict[str, StockFarmacia] = {}

    def registrar_ingreso(
            self,
            medicamento: 'Medicamento',
            cantidad: int,
            lote: str,
            fecha_vencimiento: date,
            stock_minimo: int = 10,
            stock_maximo: int = 1000
    ) -> StockFarmacia:
        """
        Registra un ingreso de stock.

        Args:
            medicamento: Medicamento
            cantidad: Cantidad a ingresar
            lote: Número de lote
            fecha_vencimiento: Fecha de vencimiento
            stock_minimo: Stock mínimo
            stock_maximo: Stock máximo

        Returns:
            Stock registrado
        """
        codigo = medicamento.get_codigo()

        # Si ya existe, aumentar stock
        if codigo in self._stocks:
            stock = self._stocks[codigo]
            stock.aumentar_stock(cantidad)
            print(f"[OK] Stock actualizado: {medicamento.get_nombre_generico()} (+{cantidad})")
        else:
            # Crear nuevo registro
            stock = StockFarmacia(
                medicamento=medicamento,
                cantidad_disponible=cantidad,
                lote=lote,
                fecha_vencimiento=fecha_vencimiento,
                stock_minimo=stock_minimo,
                stock_maximo=stock_maximo
            )
            self._stocks[codigo] = stock
            print(f"[OK] Stock registrado: {medicamento.get_nombre_generico()} ({cantidad} unidades)")

        # Verificar alertas
        self._verificar_alertas(stock)

        return stock

    def registrar_salida(
            self,
            medicamento: 'Medicamento',
            cantidad: int
    ) -> None:
        """
        Registra una salida de stock (dispensación).

        Args:
            medicamento: Medicamento
            cantidad: Cantidad a disminuir

        Raises:
            ValueError: Si no hay stock o es insuficiente
        """
        codigo = medicamento.get_codigo()

        if codigo not in self._stocks:
            raise ValueError(f"No hay stock registrado de {medicamento.get_nombre_generico()}")

        stock = self._stocks[codigo]
        stock.disminuir_stock(cantidad)

        print(f"[OK] Stock actualizado: {medicamento.get_nombre_generico()} (-{cantidad})")

        # Verificar alertas
        self._verificar_alertas(stock)

    def verificar_stock_bajo(self, medicamento: 'Medicamento') -> bool:
        """
        Verifica si un medicamento tiene stock bajo.

        Args:
            medicamento: Medicamento a verificar

        Returns:
            True si el stock está bajo el mínimo
        """
        codigo = medicamento.get_codigo()
        if codigo not in self._stocks:
            return True

        stock = self._stocks[codigo]
        return stock.esta_bajo_minimo()

    def obtener_stock(self, medicamento: 'Medicamento') -> int:
        """
        Obtiene la cantidad disponible de un medicamento.

        Args:
            medicamento: Medicamento

        Returns:
            Cantidad disponible
        """
        codigo = medicamento.get_codigo()
        if codigo not in self._stocks:
            return 0

        return self._stocks[codigo].get_cantidad_disponible()

    def obtener_proximos_vencer(self, dias: int = DIAS_ALERTA_VENCIMIENTO) -> List[StockFarmacia]:
        """
        Obtiene medicamentos próximos a vencer.

        Args:
            dias: Días de anticipación (default 30)

        Returns:
            Lista de stocks próximos a vencer
        """
        resultado = []
        fecha_limite = date.today() + timedelta(days=dias)

        for stock in self._stocks.values():
            if stock.get_fecha_vencimiento() <= fecha_limite:
                resultado.append(stock)

        return resultado

    def _verificar_alertas(self, stock: StockFarmacia) -> None:
        """
        Verifica y muestra alertas de stock.

        Args:
            stock: Stock a verificar
        """
        if stock.esta_bajo_minimo():
            print(f" ALERTA: Stock bajo de {stock.get_medicamento().get_nombre_generico()}")
            print(f"   Cantidad: {stock.get_cantidad_disponible()} (mínimo: {stock.get_stock_minimo()})")

        if stock.esta_vencido():
            print(f" ALERTA: Medicamento vencido: {stock.get_medicamento().get_nombre_generico()}")
            print(f"   Vencimiento: {stock.get_fecha_vencimiento()}")
        elif stock.dias_para_vencimiento() <= DIAS_ALERTA_VENCIMIENTO:
            print(f" ALERTA: Próximo a vencer: {stock.get_medicamento().get_nombre_generico()}")
            print(f"   Días restantes: {stock.dias_para_vencimiento()}")


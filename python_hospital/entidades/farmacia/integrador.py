"""
Archivo integrador generado automaticamente
Directorio: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia
Fecha: 2025-11-04 15:43:11
Total de archivos integrados: 6
"""

# ================================================================================
# ARCHIVO 1/6: __init__.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/6: administracion.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/administracion.py
# ================================================================================

"""
Entidad Administracion - Administración/dispensación de medicamentos.

Registra la dispensación de medicamentos con receta y stock.
"""

from datetime import datetime
from typing import TYPE_CHECKING, List, Tuple

if TYPE_CHECKING:
    from python_hospital.entidades.atencion.receta_medica import RecetaMedica
    from python_hospital.entidades.farmacia.medicamento import Medicamento
    from python_hospital.entidades.personal.medico import Medico


class Administracion:
    """Administración/dispensación de medicamentos."""

    _contador_administraciones = 0

    def __init__(
            self,
            receta: 'RecetaMedica',
            farmaceutico: str
    ):
        """
        Inicializa una administración de medicamentos.

        Args:
            receta: Receta médica a dispensar
            farmaceutico: Nombre del farmacéutico
        """
        Administracion._contador_administraciones += 1
        self._numero_administracion = f"ADM-{datetime.now().year}-{Administracion._contador_administraciones:06d}"
        self._receta = receta
        self._farmaceutico = farmaceutico
        self._fecha_hora = datetime.now()
        self._medicamentos_dispensados: List[Tuple['Medicamento', int]] = []  # (medicamento, cantidad)

    def get_numero_administracion(self) -> str:
        """Retorna el número de administración."""
        return self._numero_administracion

    def get_receta(self) -> 'RecetaMedica':
        """Retorna la receta asociada."""
        return self._receta

    def get_farmaceutico(self) -> str:
        """Retorna el nombre del farmacéutico."""
        return self._farmaceutico

    def get_fecha_hora(self) -> datetime:
        """Retorna la fecha y hora de dispensación."""
        return self._fecha_hora

    def get_medicamentos_dispensados(self) -> List[Tuple['Medicamento', int]]:
        """Retorna copia de la lista de medicamentos dispensados."""
        return self._medicamentos_dispensados.copy()

    def agregar_medicamento_dispensado(
            self,
            medicamento: 'Medicamento',
            cantidad: int
    ) -> None:
        """
        Agrega un medicamento dispensado.

        Args:
            medicamento: Medicamento dispensado
            cantidad: Cantidad dispensada

        Raises:
            ValueError: Si cantidad no es positiva
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")

        self._medicamentos_dispensados.append((medicamento, cantidad))

    def calcular_total_medicamentos(self) -> int:
        """
        Calcula el total de medicamentos dispensados.

        Returns:
            Cantidad total de unidades
        """
        return sum(cantidad for _, cantidad in self._medicamentos_dispensados)

    def imprimir_comprobante(self) -> None:
        """Imprime el comprobante de dispensación."""
        print("=" * 60)
        print(f"COMPROBANTE DE DISPENSACIÓN: {self._numero_administracion}")
        print("=" * 60)
        print(f"Fecha y hora: {self._fecha_hora.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Farmacéutico: {self._farmaceutico}")
        print()
        print(f"Receta N°: {self._receta.get_numero_receta()}")
        print(f"Paciente: {self._receta.get_paciente().get_nombre()}")
        print(f"Médico: {self._receta.get_medico().get_nombre()}")
        print()
        print("MEDICAMENTOS DISPENSADOS:")
        print("-" * 60)

        for medicamento, cantidad in self._medicamentos_dispensados:
            print(f"  {medicamento.get_nombre_generico():<40} x{cantidad:>3}")

        print("-" * 60)
        print(f"Total medicamentos: {self.calcular_total_medicamentos()}")
        print("=" * 60)

    def __str__(self) -> str:
        """Retorna representación en string."""
        return (
            f"Administración {self._numero_administracion}\n"
            f"Receta: {self._receta.get_numero_receta()}\n"
            f"Medicamentos: {len(self._medicamentos_dispensados)}\n"
            f"Fecha: {self._fecha_hora.strftime('%Y-%m-%d %H:%M')}"
        )

# ================================================================================
# ARCHIVO 3/6: medicamento.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/medicamento.py
# ================================================================================

"""
Entidad Medicamento - Medicamento del catálogo.

Representa un medicamento con su información farmacológica completa.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.tipo_medicamento import TipoMedicamento
    from python_hospital.entidades.farmacia.presentacion import Presentacion


class Medicamento:
    """Medicamento del catálogo hospitalario."""

    def __init__(
            self,
            codigo: str,
            nombre_generico: str,
            nombre_comercial: str,
            tipo: 'TipoMedicamento',
            presentacion: 'Presentacion',
            concentracion: str,
            requiere_receta: bool = True
    ):
        """
        Inicializa un medicamento.

        Args:
            codigo: Código único del medicamento
            nombre_generico: Nombre genérico (DCI)
            nombre_comercial: Nombre comercial
            tipo: Tipo de medicamento
            presentacion: Presentación farmacéutica
            concentracion: Concentración/dosis (ej: "400mg")
            requiere_receta: Si requiere receta médica
        """
        self._codigo = codigo
        self._nombre_generico = nombre_generico
        self._nombre_comercial = nombre_comercial
        self._tipo = tipo
        self._presentacion = presentacion
        self._concentracion = concentracion
        self._requiere_receta = requiere_receta

    def get_codigo(self) -> str:
        """Retorna el código del medicamento."""
        return self._codigo

    def get_nombre_generico(self) -> str:
        """Retorna el nombre genérico."""
        return self._nombre_generico

    def set_nombre_generico(self, nombre: str) -> None:
        """Establece el nombre genérico."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre genérico no puede estar vacío")
        self._nombre_generico = nombre

    def get_nombre_comercial(self) -> str:
        """Retorna el nombre comercial."""
        return self._nombre_comercial

    def set_nombre_comercial(self, nombre: str) -> None:
        """Establece el nombre comercial."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre comercial no puede estar vacío")
        self._nombre_comercial = nombre

    def get_tipo(self) -> 'TipoMedicamento':
        """Retorna el tipo de medicamento."""
        return self._tipo

    def set_tipo(self, tipo: 'TipoMedicamento') -> None:
        """Establece el tipo de medicamento."""
        self._tipo = tipo

    def get_presentacion(self) -> 'Presentacion':
        """Retorna la presentación."""
        return self._presentacion

    def set_presentacion(self, presentacion: 'Presentacion') -> None:
        """Establece la presentación."""
        self._presentacion = presentacion

    def get_concentracion(self) -> str:
        """Retorna la concentración."""
        return self._concentracion

    def set_concentracion(self, concentracion: str) -> None:
        """Establece la concentración."""
        if not concentracion or not concentracion.strip():
            raise ValueError("La concentración no puede estar vacía")
        self._concentracion = concentracion

    def requiere_receta(self) -> bool:
        """Retorna si requiere receta médica."""
        return self._requiere_receta

    def set_requiere_receta(self, requiere: bool) -> None:
        """Establece si requiere receta."""
        self._requiere_receta = requiere

    def __str__(self) -> str:
        """Retorna representación en string."""
        receta = " [Requiere receta]" if self._requiere_receta else ""
        return (
            f"{self._nombre_generico} ({self._nombre_comercial})\n"
            f"  Código: {self._codigo}\n"
            f"  Tipo: {self._tipo.value}\n"
            f"  Presentación: {self._presentacion.value} - {self._concentracion}{receta}"
        )

# ================================================================================
# ARCHIVO 4/6: presentacion.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/presentacion.py
# ================================================================================

"""
Enumeración de presentaciones de medicamentos.

Define las formas farmacéuticas disponibles.
"""

from enum import Enum


class Presentacion(Enum):
    """Presentaciones/formas farmacéuticas de medicamentos."""

    COMPRIMIDO = "Comprimido"
    CAPSULA = "Cápsula"
    TABLETA = "Tableta"
    JARABE = "Jarabe"
    SUSPENSION = "Suspensión"
    SOLUCION = "Solución"
    INYECTABLE = "Inyectable"
    AMPOLLA = "Ampolla"
    CREMA = "Crema"
    POMADA = "Pomada"
    GEL = "Gel"
    GOTAS = "Gotas"
    SPRAY = "Spray"
    INHALADOR = "Inhalador"
    SUPOSITORIO = "Supositorio"
    PARCHE = "Parche transdérmico"

    def __str__(self) -> str:
        """Retorna representación en string de la presentación."""
        return self.value

# ================================================================================
# ARCHIVO 5/6: stock_farmacia.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/stock_farmacia.py
# ================================================================================

"""
Entidad StockFarmacia - Control de stock de medicamentos.

Gestiona el inventario de medicamentos con alertas de nivel bajo y vencimiento.
"""

from datetime import date
from typing import TYPE_CHECKING

from constantes import STOCK_MINIMO_DEFAULT

if TYPE_CHECKING:
    from python_hospital.entidades.farmacia.medicamento import Medicamento


class StockFarmacia:
    """Control de stock de medicamentos."""

    def __init__(
            self,
            medicamento: 'Medicamento',
            cantidad_disponible: int,
            lote: str,
            fecha_vencimiento: date,
            stock_minimo: int = STOCK_MINIMO_DEFAULT,
            stock_maximo: int = 1000
    ):
        """
        Inicializa un registro de stock.

        Args:
            medicamento: Medicamento en stock
            cantidad_disponible: Cantidad disponible
            lote: Número de lote
            fecha_vencimiento: Fecha de vencimiento
            stock_minimo: Stock mínimo (alerta)
            stock_maximo: Stock máximo

        Raises:
            ValueError: Si cantidad es negativa o stock_minimo > stock_maximo
        """
        if cantidad_disponible < 0:
            raise ValueError("La cantidad no puede ser negativa")
        if stock_minimo > stock_maximo:
            raise ValueError("El stock mínimo no puede ser mayor al máximo")

        self._medicamento = medicamento
        self._cantidad_disponible = cantidad_disponible
        self._lote = lote
        self._fecha_vencimiento = fecha_vencimiento
        self._stock_minimo = stock_minimo
        self._stock_maximo = stock_maximo

    def get_medicamento(self) -> 'Medicamento':
        """Retorna el medicamento."""
        return self._medicamento

    def get_cantidad_disponible(self) -> int:
        """Retorna la cantidad disponible."""
        return self._cantidad_disponible

    def aumentar_stock(self, cantidad: int) -> None:
        """
        Aumenta el stock.

        Args:
            cantidad: Cantidad a agregar

        Raises:
            ValueError: Si cantidad no es positiva
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        self._cantidad_disponible += cantidad

    def disminuir_stock(self, cantidad: int) -> None:
        """
        Disminuye el stock.

        Args:
            cantidad: Cantidad a disminuir

        Raises:
            ValueError: Si cantidad no es positiva o excede disponible
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        if cantidad > self._cantidad_disponible:
            raise ValueError("No hay suficiente stock disponible")
        self._cantidad_disponible -= cantidad

    def get_lote(self) -> str:
        """Retorna el número de lote."""
        return self._lote

    def set_lote(self, lote: str) -> None:
        """Establece el número de lote."""
        if not lote or not lote.strip():
            raise ValueError("El lote no puede estar vacío")
        self._lote = lote

    def get_fecha_vencimiento(self) -> date:
        """Retorna la fecha de vencimiento."""
        return self._fecha_vencimiento

    def set_fecha_vencimiento(self, fecha: date) -> None:
        """Establece la fecha de vencimiento."""
        self._fecha_vencimiento = fecha

    def get_stock_minimo(self) -> int:
        """Retorna el stock mínimo."""
        return self._stock_minimo

    def set_stock_minimo(self, cantidad: int) -> None:
        """
        Establece el stock mínimo.

        Args:
            cantidad: Stock mínimo

        Raises:
            ValueError: Si es negativo o mayor al máximo
        """
        if cantidad < 0:
            raise ValueError("El stock mínimo no puede ser negativo")
        if cantidad > self._stock_maximo:
            raise ValueError("El stock mínimo no puede ser mayor al máximo")
        self._stock_minimo = cantidad

    def get_stock_maximo(self) -> int:
        """Retorna el stock máximo."""
        return self._stock_maximo

    def set_stock_maximo(self, cantidad: int) -> None:
        """
        Establece el stock máximo.

        Args:
            cantidad: Stock máximo

        Raises:
            ValueError: Si es menor al mínimo
        """
        if cantidad < self._stock_minimo:
            raise ValueError("El stock máximo no puede ser menor al mínimo")
        self._stock_maximo = cantidad

    def esta_bajo_minimo(self) -> bool:
        """Verifica si el stock está bajo el mínimo."""
        return self._cantidad_disponible < self._stock_minimo

    def esta_vencido(self) -> bool:
        """Verifica si el medicamento está vencido."""
        return date.today() > self._fecha_vencimiento

    def dias_para_vencimiento(self) -> int:
        """
        Calcula días para el vencimiento.

        Returns:
            Días para vencimiento (negativo si ya venció)
        """
        return (self._fecha_vencimiento - date.today()).days

    def __str__(self) -> str:
        """Retorna representación en string."""
        alerta_stock = " [STOCK BAJO]" if self.esta_bajo_minimo() else ""
        alerta_vencido = " [VENCIDO]" if self.esta_vencido() else ""

        return (
            f"Stock: {self._medicamento.get_nombre_generico()}{alerta_stock}{alerta_vencido}\n"
            f"  Cantidad: {self._cantidad_disponible} unidades\n"
            f"  Lote: {self._lote}\n"
            f"  Vencimiento: {self._fecha_vencimiento}\n"
            f"  Stock mínimo/máximo: {self._stock_minimo}/{self._stock_maximo}"
        )

# ================================================================================
# ARCHIVO 6/6: tipo_medicamento.py
# Ruta: /Users/vaco/Downloads/Facultad/diseño de sistemas/HospitalPython/python_hospital/entidades/farmacia/tipo_medicamento.py
# ================================================================================

"""
Enumeración de tipos de medicamentos.

Define las categorías farmacológicas de medicamentos.
"""

from enum import Enum


class TipoMedicamento(Enum):
    """Tipos/categorías de medicamentos."""

    ANALGESICO = "Analgésico"
    ANTIBIOTICO = "Antibiótico"
    ANTIHIPERTENSIVO = "Antihipertensivo"
    ANTIINFLAMATORIO = "Antiinflamatorio"
    ANTIPIRETICO = "Antipirético"
    ANTIHISTAMINICO = "Antihistamínico"
    ANTIACIDO = "Antiácido"
    DIURETICO = "Diurético"
    BRONCODILATADOR = "Broncodilatador"
    ANTICOAGULANTE = "Anticoagulante"
    INSULINA = "Insulina"
    CORTICOIDE = "Corticoide"
    SEDANTE = "Sedante"
    ANTICONVULSIVANTE = "Anticonvulsivante"
    OTRO = "Otro"

    def __str__(self) -> str:
        """Retorna representación en string del tipo."""
        return self.value


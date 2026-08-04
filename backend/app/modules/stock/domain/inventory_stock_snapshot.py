from __future__ import annotations
from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel

class InventoryStockSnapshot(BaseModel):
    periodo: Optional[date]
    cod_centro: Optional[str]
    cod_almacen: Optional[str]
    id_material: Optional[str]
    des_material: Optional[str] = None
    cod_tipo_material: Optional[str] = None
    des_tipo_material: Optional[str] = None
    cod_grupo_articulo: Optional[str] = None

    # Cantidades
    cnt_stock_libre_utilizacion: float = 0.0
    cnt_stock_traslado: float = 0.0
    cnt_stock_inspeccion_calidad: float = 0.0
    cnt_stock_no_libre: float = 0.0
    cnt_stock_bloqueado: float = 0.0
    cnt_stock_devolucion: float = 0.0
    cnt_stock_transito: float = 0.0

    # Valorizado
    mnt_stock_libre_utilizacion: float = 0.0
    mnt_stock_traslado: float = 0.0
    mnt_stock_inspeccion_calidad: float = 0.0
    mnt_stock_no_libre: float = 0.0
    mnt_stock_bloqueado: float = 0.0
    mnt_stock_devolucion: float = 0.0
    mnt_stock_transito: float = 0.0

    # Lote
    flg_sujeto_a_lote: bool = False
    cod_lote: Optional[str] = None
    flg_stock_especial: bool = False
    num_stock_especial: Optional[float] = None

    # Precios
    cod_moneda_sociedad: Optional[str] = None
    tip_control_precio: Optional[str] = None
    mnt_precio_sociedad: Optional[float] = None
    cod_moneda_grupo: Optional[str] = None
    mnt_precio_grupo: Optional[float] = None

    # Producción / vencimiento
    fec_produccion: Optional[date] = None
    fec_vencimiento: Optional[date] = None
    est_vida_util: Optional[str] = None

    # Movimientos
    cod_clasificacion_z: Optional[str] = None
    cod_motivo_movimiento: Optional[str] = None
    des_motivo_movimiento: Optional[str] = None
    cnt_stock_bloqueado_motivo_movimiento: Optional[float] = 0.0

    # Auditoría
    cod_usuario_creacion: Optional[str] = None
    fec_creacion: Optional[datetime] = None
    fec_stock: Optional[date] = None
    fec_proceso: Optional[datetime] = None

    @property
    def stock_disponible(self) -> float:
        return float(self.cnt_stock_libre_utilizacion or 0.0)

    @property
    def stock_comprometido(self) -> float:
        return float((self.cnt_stock_traslado or 0.0) + (self.cnt_stock_inspeccion_calidad or 0.0))

    @property
    def stock_riesgo(self) -> float:
        return float((self.cnt_stock_bloqueado or 0.0) + (self.cnt_stock_no_libre or 0.0))

    @property
    def valor_inventario(self) -> float:
        return float(self.mnt_stock_libre_utilizacion or 0.0)

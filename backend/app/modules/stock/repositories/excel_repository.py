import pandas as pd
from datetime import datetime
from typing import List, Optional
from app.modules.stock.repositories.stock_repository import StockRepository
from app.modules.stock.domain.inventory_stock_snapshot import InventoryStockSnapshot
import os

class ExcelRepository(StockRepository):
    def __init__(self, path: Optional[str]=None):
        # support CSV fallback for this scaffold
        self.path = path or os.environ.get("SAMPLE_DATA_PATH", "./sample_data/inventory_sample.csv")
        # load into dataframe
        if self.path.endswith('.xlsx'):
            self.df = pd.read_excel(self.path, engine='openpyxl')
        else:
            self.df = pd.read_csv(self.path)
        # normalize column names to lower
        self.df.columns = [c.strip() for c in self.df.columns]
        # parse dates if present
        for col in ['periodo','fec_produccion','fec_vencimiento','fec_stock','fec_creacion','fec_proceso']:
            if col in self.df.columns:
                try:
                    self.df[col] = pd.to_datetime(self.df[col], errors='coerce').dt.date
                except Exception:
                    pass

    def list_materials(self, q: Optional[str]=None, limit: int=100, offset: int=0) -> List[dict]:
        df = self.df
        if q:
            mask = df['id_material'].astype(str).str.contains(q, case=False, na=False) | df.get('des_material', '').astype(str).str.contains(q, case=False, na=False)
            df = df[mask]
        cols = ['id_material','des_material','cod_tipo_material','cod_grupo_articulo']
        existing = [c for c in cols if c in df.columns]
        rows = df[existing].drop_duplicates().iloc[offset:offset+limit]
        return rows.fillna('').to_dict(orient='records')

    def _to_snapshot(self, row) -> InventoryStockSnapshot:
        data = row.to_dict()
        # Pydantic will coerce types
        return InventoryStockSnapshot(**data)

    def get_history(self, id_material: str, start: datetime.date, end: datetime.date, centro: Optional[str]=None, almacen: Optional[str]=None, lote: Optional[str]=None) -> List[InventoryStockSnapshot]:
        df = self.df
        mask = (df['id_material'].astype(str) == str(id_material))
        if 'periodo' in df.columns:
            mask &= (df['periodo'] >= start) & (df['periodo'] <= end)
        if centro and 'cod_centro' in df.columns:
            mask &= (df['cod_centro'].astype(str) == str(centro))
        if almacen and 'cod_almacen' in df.columns:
            mask &= (df['cod_almacen'].astype(str) == str(almacen))
        if lote and 'cod_lote' in df.columns:
            mask &= (df['cod_lote'].astype(str) == str(lote))
        res = []
        for _, row in df[mask].sort_values('periodo').iterrows():
            res.append(self._to_snapshot(row))
        return res

    def query_kpis(self, filters: dict) -> dict:
        df = self.df
        # apply simple filters
        if filters.get('id_material') and 'id_material' in df.columns:
            df = df[df['id_material'].astype(str) == str(filters['id_material'])]
        # aggregate
        def sum_col(c):
            return float(df[c].sum()) if c in df.columns else 0.0
        return {
            'stock_disponible': sum_col('cnt_stock_libre_utilizacion'),
            'stock_transito': sum_col('cnt_stock_transito'),
            'stock_bloqueado': sum_col('cnt_stock_bloqueado'),
            'stock_calidad': sum_col('cnt_stock_inspeccion_calidad'),
            'stock_no_libre': sum_col('cnt_stock_no_libre'),
            'stock_promedio': float(df['cnt_stock_libre_utilizacion'].mean()) if 'cnt_stock_libre_utilizacion' in df.columns else 0.0,
            'stock_maximo': float(df['cnt_stock_libre_utilizacion'].max()) if 'cnt_stock_libre_utilizacion' in df.columns else 0.0,
            'stock_minimo': float(df['cnt_stock_libre_utilizacion'].min()) if 'cnt_stock_libre_utilizacion' in df.columns else 0.0,
            'valor_inventario': sum_col('mnt_stock_libre_utilizacion')
        }

    def get_detail(self, id_material: str, periodo, centro: str, almacen: str, lote: Optional[str]=None) -> Optional[InventoryStockSnapshot]:
        df = self.df
        mask = (df['id_material'].astype(str) == str(id_material))
        if periodo and 'periodo' in df.columns:
            mask &= (df['periodo'] == periodo)
        if centro and 'cod_centro' in df.columns:
            mask &= (df['cod_centro'].astype(str) == str(centro))
        if almacen and 'cod_almacen' in df.columns:
            mask &= (df['cod_almacen'].astype(str) == str(almacen))
        if lote and 'cod_lote' in df.columns:
            mask &= (df['cod_lote'].astype(str) == str(lote))
        df2 = df[mask]
        if df2.empty:
            return None
        row = df2.iloc[0]
        return self._to_snapshot(row)

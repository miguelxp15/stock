from datetime import date
from typing import List, Optional
from app.modules.stock.repositories.stock_repository import StockRepository
from app.modules.stock.domain.inventory_stock_snapshot import InventoryStockSnapshot

class StockService:
    def __init__(self, repository: StockRepository):
        self.repo = repository

    def list_materials(self, q: Optional[str]=None, limit: int=100, offset: int=0) -> List[dict]:
        return self.repo.list_materials(q=q, limit=limit, offset=offset)

    def get_history_timeseries(self, id_material: str, start: date, end: date, centro: Optional[str]=None, almacen: Optional[str]=None, lote: Optional[str]=None):
        snapshots = self.repo.get_history(id_material, start, end, centro, almacen, lote)
        # return simplified timeseries
        series = []
        for s in snapshots:
            series.append({"fecha": s.periodo.isoformat() if s.periodo else None, "stock_disponible": s.stock_disponible})
        return series

    def get_kpis(self, filters: dict) -> dict:
        return self.repo.query_kpis(filters)

    def get_detail(self, id_material: str, periodo, centro: str, almacen: str, lote: Optional[str]=None) -> Optional[InventoryStockSnapshot]:
        return self.repo.get_detail(id_material, periodo, centro, almacen, lote)

from typing import List, Protocol, Optional
from datetime import date
from app.modules.stock.domain.inventory_stock_snapshot import InventoryStockSnapshot

class StockRepository(Protocol):
    def list_materials(self, q: Optional[str]=None, limit: int=100, offset: int=0) -> List[dict]:
        ...

    def get_history(self, id_material: str, start: date, end: date, centro: Optional[str]=None, almacen: Optional[str]=None, lote: Optional[str]=None) -> List[InventoryStockSnapshot]:
        ...

    def query_kpis(self, filters: dict) -> dict:
        ...

    def get_detail(self, id_material: str, periodo: date, centro: str, almacen: str, lote: Optional[str]=None) -> Optional[InventoryStockSnapshot]:
        ...

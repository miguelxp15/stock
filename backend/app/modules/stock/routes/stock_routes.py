from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from datetime import datetime, date
from app.modules.stock.repositories.excel_repository import ExcelRepository
from app.modules.stock.services.stock_service import StockService

router = APIRouter()

# simple dependency - in production replace binding to BigQueryRepository
def get_stock_service():
    repo = ExcelRepository()
    svc = StockService(repo)
    return svc

@router.get("/materials")
def list_materials(q: Optional[str]=Query(None), limit: int=Query(100), offset: int=Query(0), svc: StockService = Depends(get_stock_service)):
    return svc.list_materials(q=q, limit=limit, offset=offset)

@router.get("/stock/history")
def stock_history(id_material: str, fecha_inicio: Optional[str]=Query(None), fecha_fin: Optional[str]=Query(None), centro: Optional[str]=Query(None), almacen: Optional[str]=Query(None), lote: Optional[str]=Query(None), svc: StockService = Depends(get_stock_service)):
    if not fecha_inicio or not fecha_fin:
        raise HTTPException(status_code=400, detail="fecha_inicio and fecha_fin are required in YYYY-MM-DD format")
    try:
        start = datetime.fromisoformat(fecha_inicio).date()
        end = datetime.fromisoformat(fecha_fin).date()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD")
    series = svc.get_history_timeseries(id_material, start, end, centro, almacen, lote)
    return series

@router.get("/stock/kpis")
def stock_kpis(id_material: Optional[str]=Query(None), centro: Optional[str]=Query(None), almacen: Optional[str]=Query(None), svc: StockService = Depends(get_stock_service)):
    filters = {"id_material": id_material, "cod_centro": centro, "cod_almacen": almacen}
    return svc.get_kpis(filters)

@router.get("/stock/detail")
def stock_detail(id_material: str, periodo: str, centro: str, almacen: str, lote: Optional[str]=Query(None), svc: StockService = Depends(get_stock_service)):
    try:
        p = datetime.fromisoformat(periodo).date()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid periodo format. Use YYYY-MM-DD")
    detail = svc.get_detail(id_material, p, centro, almacen, lote)
    if not detail:
        raise HTTPException(status_code=404, detail="Not found")
    return detail.dict()

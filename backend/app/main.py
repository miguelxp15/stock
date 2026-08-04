from fastapi import FastAPI
from app.modules.stock.routes.stock_routes import router as stock_router

app = FastAPI(title="Supply Chain Inventory Intelligence - Backend")

app.include_router(stock_router, prefix="/api")

@app.get("/health")
async def health():
    return {"status":"ok"}

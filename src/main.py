"""Acme Corp orders API. A small demo app that Ditto watches."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from workers import asgi

app = FastAPI(title="acme-api")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET"])

ORDERS = [
    {"id": 1001, "item": "Rocket skates", "qty": 1, "status": "shipped"},
    {"id": 1002, "item": "Giant magnet", "qty": 2, "status": "processing"},
    {"id": 1003, "item": "Portable hole", "qty": 5, "status": "delivered"},
]


@app.get("/")
async def root():
    return {"service": "acme-api", "ok": True}


@app.get("/api/orders")
async def list_orders():
    return {"orders": ORDERS}


@app.get("/api/orders/{order_id}")
async def get_order(order_id: int):
    for order in ORDERS:
        if order["id"] == order_id:
            return order
    return {"error": "not found"}


Default = asgi.entrypoint(app)

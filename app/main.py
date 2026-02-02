from fastapi import FastAPI
from app.infrastructure.api.user_router import router as user_router
from app.infrastructure.api.order_router import router as order_router

app = FastAPI(title="Arquitectura Hexagonal Usuarios y Pedidos")

# Conectamos los adaptadores de entrada (Routers)
app.include_router(user_router, prefix="/users", tags=["Users"])
app.include_router(order_router, prefix="/orders", tags=["Orders"])

@app.get("/")
def root():
    return {"status": "success", "message": "API Hexagonal funcionando"}

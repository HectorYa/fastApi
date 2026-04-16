# main.py
# Punto de entrada de la aplicacion FastAPI.
# Configura el servidor, CORS y registra las rutas.
# Equivalente a app.js en Express o Program.cs en ASP.NET.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import prestamos

app = FastAPI(
    title="Portal Mi Banco — Modulo Prestamos",
    version="1.0.0",
    description=(
        "API REST del simulador de prestamos bancarios. "
        "Documentacion interactiva disponible en /docs."
    )
)

# CORS: permite que el frontend (HTML/JS) haga peticiones desde otro origen.
# En produccion, reemplaza '*' por tu dominio: ['https://tu-frontend.com']
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registra todas las rutas de prestamos bajo el prefijo /api/prestamos
app.include_router(
    prestamos.router,
    prefix="/api/prestamos",
    tags=["Prestamos"]
)

# ----------------------------------------------------------------
# Comandos para levantar el servidor:
#
#   Git Bash:    . ./venv/Scripts/activate
#   PowerShell:  venv\Scripts\activate
#
#   python -m uvicorn main:app --reload
#
# URLs disponibles:
#   http://127.0.0.1:8000/docs            → Swagger UI (pruebas interactivas)
#   http://127.0.0.1:8000/redoc           → ReDoc (documentacion alternativa)
#   http://127.0.0.1:8000/api/prestamos/  → Endpoints de la API
# ----------------------------------------------------------------

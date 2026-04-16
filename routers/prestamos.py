# routers/prestamos.py
# ROUTER: define las URLs y delega al Controller.
# En FastAPI es convencion fusionar Router + Controller en un archivo.
# Aqui los separamos para respetar el patron de 5 capas de la guia.
# Equivalente a routes/api.php en Laravel o authRoutes.js en Express.

from fastapi import APIRouter
from models.schemas import PrestamoSimularRequest, PrestamoSolicitudRequest
from controllers.prestamo_controller import PrestamoController

router     = APIRouter()
controller = PrestamoController()


# POST /api/prestamos/simular  →  solo calcula, NO guarda en BD
@router.post("/simular", summary="Simular cuota de prestamo")
async def simular_prestamo(datos: PrestamoSimularRequest):
    return await controller.simular(datos)


# POST /api/prestamos/solicitar  →  calcula Y guarda en Supabase
@router.post("/solicitar", summary="Enviar solicitud de prestamo")
async def solicitar_prestamo(datos: PrestamoSolicitudRequest):
    return await controller.solicitar(datos)


# GET /api/prestamos/solicitudes/{user_id}  →  lista todas las solicitudes del usuario
@router.get("/solicitudes/{user_id}", summary="Listar solicitudes por usuario")
async def listar_solicitudes(user_id: str):
    return await controller.listar_solicitudes(user_id)


# GET /api/prestamos/solicitudes/{user_id}/{solicitud_id}  →  detalle de una solicitud
@router.get("/solicitudes/{user_id}/{solicitud_id}", summary="Ver detalle de solicitud")
async def ver_solicitud(user_id: str, solicitud_id: str):
    return await controller.ver_solicitud(solicitud_id)


# DELETE /api/prestamos/solicitudes/{solicitud_id}  →  cancela solicitud pendiente
@router.delete("/solicitudes/{solicitud_id}", summary="Cancelar solicitud pendiente")
async def cancelar_solicitud(solicitud_id: str):
    return await controller.cancelar_solicitud(solicitud_id)

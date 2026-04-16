# repositories/prestamo_repository.py
# REPOSITORY: unica capa que conoce Supabase.
# El Service NO importa supabase directamente; siempre pasa por aqui.
# Equivalente a JpaRepository en Spring Boot o Eloquent en Laravel.

import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)


class PrestamoRepository:

    def insertar_solicitud(self, datos: dict) -> dict:
        """INSERT INTO solicitudes_prestamo (...) VALUES (...)"""
        response = supabase.table("solicitudes_prestamo").insert({
            "user_id":       str(datos["user_id"]),
            "monto":         datos["monto"],
            "plazo_meses":   datos["plazo_meses"],
            "tasa_anual":    datos["tasa_anual"],
            "cuota_mensual": datos["cuota_mensual"],
            "proposito":     datos["proposito"],
            "estado":        "pendiente"
        }).execute()
        return response.data[0]

    def obtener_solicitudes_por_usuario(self, user_id: str) -> list:
        """SELECT * FROM solicitudes_prestamo WHERE user_id = ? ORDER BY created_at DESC"""
        response = (
            supabase.table("solicitudes_prestamo")
            .select("*")
            .eq("user_id", user_id)
            .order("created_at", desc=True)
            .execute()
        )
        return response.data

    def obtener_solicitud_por_id(self, solicitud_id: str) -> dict | None:
        """SELECT * FROM solicitudes_prestamo WHERE id = ?"""
        response = (
            supabase.table("solicitudes_prestamo")
            .select("*")
            .eq("id", solicitud_id)
            .execute()
        )
        if not response.data:
            return None
        return response.data[0]

    def eliminar_solicitud(self, solicitud_id: str) -> bool:
        """DELETE FROM solicitudes_prestamo WHERE id = ? AND estado = 'pendiente'"""
        response = (
            supabase.table("solicitudes_prestamo")
            .delete()
            .eq("id", solicitud_id)
            .eq("estado", "pendiente")
            .execute()
        )
        return len(response.data) > 0

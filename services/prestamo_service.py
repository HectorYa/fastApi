# services/prestamo_service.py
# SERVICE: logica de negocio pura (calculos y reglas).
# Delega el acceso a BD al Repository. Nunca importa supabase directamente.
# Equivalente a @Service en Spring Boot o un Service en Laravel.

from repositories.prestamo_repository import PrestamoRepository


class PrestamoService:

    def __init__(self):
        self.repository = PrestamoRepository()

    # ----------------------------------------------------------------
    # Calculo: formula de amortizacion francesa
    # C = P * [r(1+r)^n] / [(1+r)^n - 1]
    # P = monto, r = tasa mensual decimal, n = plazo en meses
    # ----------------------------------------------------------------
    def calcular_cuota(self, monto: float, plazo: int, tasa_anual: float) -> dict:
        r      = (tasa_anual / 100) / 12
        factor = (1 + r) ** plazo
        cuota  = monto * (r * factor) / (factor - 1)
        total  = cuota * plazo

        return {
            "monto":         round(monto, 2),
            "cuota_mensual": round(cuota, 2),
            "total_pagar":   round(total, 2),
            "total_interes": round(total - monto, 2),
            "plazo_meses":   plazo,
            "tasa_anual":    tasa_anual,
        }

    # ----------------------------------------------------------------
    # CRUD delegado al Repository
    # ----------------------------------------------------------------
    async def guardar_solicitud(self, datos: dict) -> dict:
        """Calcula la cuota e inserta la solicitud en Supabase."""
        return self.repository.insertar_solicitud(datos)

    def obtener_solicitudes(self, user_id: str) -> list:
        return self.repository.obtener_solicitudes_por_usuario(user_id)

    def obtener_solicitud(self, solicitud_id: str) -> dict | None:
        return self.repository.obtener_solicitud_por_id(solicitud_id)

    def eliminar_solicitud(self, solicitud_id: str) -> bool:
        return self.repository.eliminar_solicitud(solicitud_id)

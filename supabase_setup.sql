-- ============================================================
-- PASO 1: Crear la tabla solicitudes_prestamo
-- Ejecutar en: Supabase Dashboard > SQL Editor
-- ============================================================

CREATE TABLE IF NOT EXISTS solicitudes_prestamo (
    id            UUID        DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id       UUID        NOT NULL,
    monto         DECIMAL     NOT NULL,
    plazo_meses   INTEGER     NOT NULL,
    tasa_anual    DECIMAL     NOT NULL,
    cuota_mensual DECIMAL     NOT NULL,
    proposito     VARCHAR(50) NOT NULL,
    estado        VARCHAR(20) NOT NULL DEFAULT 'pendiente',
    created_at    TIMESTAMPTZ DEFAULT NOW()
);

-- ============================================================
-- PASO 2: Politicas RLS (Row Level Security)
-- Supabase activa RLS por defecto. Sin politicas, todo falla.
-- ============================================================

-- Permitir INSERT desde la API (rol anonimo)
CREATE POLICY "Permitir insertar solicitudes"
ON solicitudes_prestamo
FOR INSERT
TO anon
WITH CHECK (true);

-- Permitir SELECT desde la API (rol anonimo)
CREATE POLICY "Permitir leer solicitudes"
ON solicitudes_prestamo
FOR SELECT
TO anon
USING (true);

-- Permitir DELETE desde la API (rol anonimo)
CREATE POLICY "Permitir eliminar solicitudes"
ON solicitudes_prestamo
FOR DELETE
TO anon
USING (true);

-- ============================================================
-- ALTERNATIVA RAPIDA (solo para laboratorio, no para produccion)
-- Si las politicas dan problemas, desactiva RLS temporalmente:
-- ALTER TABLE solicitudes_prestamo DISABLE ROW LEVEL SECURITY;
-- ============================================================

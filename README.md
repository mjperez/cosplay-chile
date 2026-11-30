# Cosplay Chile

Plataforma web para la comunidad cosplay chilena: guías educativas, directorio de proveedores y tiendas, calendario de eventos, foros, desafíos mensuales y moderación. Prototipo funcional del informe de requerimientos de TI3043 ([`docs/informe_requerimientos.pdf`](docs/informe_requerimientos.pdf)).

- **Backend:** Python 3.12+ · FastAPI async · Pydantic · SQLAlchemy 2 async · Alembic · PostgreSQL · JWT + argon2
- **Frontend:** React 19 · React Router 7 · Tailwind CSS 4 · Leaflet · Vite · Vitest + Testing Library
- **Patrones:** Singleton, Factory Method, Observer y Adapter
- **Calidad:** 106 pruebas de backend, 97% de cobertura, 59 pruebas de interfaz, 40/40 comprobaciones HTTP reales y CI con umbral de cobertura del 90%

## Ejecutar el proyecto

### Con Docker

```bash
docker compose up --build
```

| Servicio | URL |
|---|---|---|
| Aplicación | http://localhost:8080 |
| API y documentación OpenAPI | http://localhost:8000/docs |
| PostgreSQL | `localhost:5433` (usuario y clave `cosplay`) |

Al arrancar, el backend aplica las migraciones y carga los datos de demostración si la base está vacía.

### Sin Docker, con PostgreSQL local

Requisitos: Python 3.12+, Node 22+ y PostgreSQL 13+ con las extensiones `unaccent` y `pg_trgm`.

```sql
CREATE ROLE cosplay LOGIN PASSWORD 'cosplay';
CREATE DATABASE cosplay OWNER cosplay;
CREATE DATABASE cosplay_test OWNER cosplay;
```

Desde la raíz del repositorio:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\dev.ps1
```

El script crea `backend\.env` desde `.env.example`, instala dependencias, migra, carga los datos de demostración y levanta la API (http://localhost:8000/docs) y el frontend (http://localhost:5173). Si los puertos están ocupados, usa los siguientes libres y lo indica en consola. El modificador `-ResetSeed` recarga la demo.

## Cuentas de demostración

| Rol | Correo | Contraseña |
|---|---|---|
| Administrador/Moderador | `admin@cosplaychile.cl` | `Admin2026!` |
| Usuaria registrada | `camila@demo.cl` | `Cosplay2026!` |
| Cosmaker con ficha pública | `joaquin@demo.cl` | `Cosplay2026!` |
| Tienda con ficha pública | `tienda@demo.cl` | `Cosplay2026!` |
| Cuenta suspendida | `suspendido@demo.cl` | `Cosplay2026!` |

Los negocios, comunidades y eventos cargados son ficticios y usan dominios `.example`. Las ilustraciones son SVG propios con diversidad de cuerpos, géneros y capacidades (RNF-10).

Tras cinco intentos fallidos de inicio de sesión, la cuenta se bloquea durante 15 minutos. Los umbrales se configuran con `LOGIN_MAX_INTENTOS` y `LOGIN_BLOQUEO_MINUTOS`.

## Guion de demostración

1. **Visitante.** Portada con estadísticas; búsqueda de «EVA» con autocompletado; filtro del directorio por región desde el mapa; selección de un día en el calendario; compartir una guía.
2. **Identificación.** Clave incorrecta, luego `suspendido@demo.cl` para mostrar el aviso de suspensión y el enlace a contacto.
3. **Publicación.** Con `camila@demo.cl`, enviar un tutorial. Queda en estado *Pendiente* y genera un aviso en la campana y un correo simulado en la consola del backend.
4. **Moderación.** Con `admin@cosplaychile.cl`, aprobar el tutorial, resolver un reporte, publicar el evento sugerido y revisar la bitácora.
5. **Recuperación.** El enlace de restablecimiento aparece en la consola del backend como `[CORREO SIMULADO]`.

El guion completo está en [`GUIA_DEMO.md`](GUIA_DEMO.md).

## Pruebas

```bash
cd backend
python -m pytest -q --cov=app --cov-report=term-missing --cov-fail-under=90
python scripts/recorrido_http.py

cd ../frontend
npm ci && npm test && npm run build
```

| Verificación | Resultado |
|---|---|
| Backend (pytest sobre PostgreSQL) | 106 pruebas, 97% de cobertura |
| Interfaz (Vitest + Testing Library) | 59 pruebas |
| Recorrido HTTP real | 40/40 comprobaciones |
| OpenAPI | 60 rutas documentadas |
| Compilación de producción | correcta (`frontend/dist/`) |

`pytest` recrea el esquema con la migración de Alembic y vacía las tablas antes de cada prueba; no modifica la base de desarrollo. La cobertura usa el núcleo `sysmon` para medir correctamente el código asíncrono.

La matriz requerimiento-prueba está en [`backend/tests/casos_por_rf.md`](backend/tests/casos_por_rf.md).

## Flujos principales

| Flujo | Entrada | Proceso | Resultado |
|---|---|---|---|
| Publicar un tutorial | Título, descripción, nivel, categoría, pasos y video opcional | `ContenidoFactory` instancia `GuiaTutorial`, `Entrevista` o `ArticuloTecnico`; `GestorEventos` avisa al autor y a moderación | Contenido `PENDIENTE`, aviso interno, correo simulado y registro en bitácora; tras aprobación se publica |
| Completar la ficha del directorio | Nombre, servicios, precios, región, redes y portafolio | `PUT /api/directorio/mi-ficha` valida URLs y sincroniza `Perfil` con `DirectorioItem`; `directorio_sync` calcula coordenadas | Ficha pública en el mapa con el opt-in del perfil respetado |
| Sugerir y moderar un evento | Nombre, tipo, fechas, lugar y región | `POST /api/eventos/sugerir` crea el evento `PENDIENTE` y notifica; el panel aprueba o rechaza | Evento visible en el calendario, aviso al autor y traza en auditoría |

## Arquitectura

| Patrón | Ubicación | Función |
|---|---|---|
| Singleton | `backend/app/db/session_manager.py` | Motor y pool de conexiones únicos; sesiones por inyección (`get_db`) |
| Factory Method | `backend/app/patterns/contenido_factory.py` | Crea `GuiaTutorial`, `Entrevista` o `ArticuloTecnico` con validación propia |
| Observer | `backend/app/patterns/observer/` | `GestorEventos` notifica a los observadores de notificaciones, correo y auditoría |
| Adapter | `backend/app/patterns/storage/` | `LocalStorageAdapter` por defecto y `CloudinaryStorageAdapter` con `STORAGE_BACKEND=cloudinary` |

### Decisiones técnicas

- **FastAPI async y PostgreSQL.** El prototipo combina búsqueda, mapa y moderación con lecturas simultáneas. El ORM async y el pool acotado evitan bloquear el event loop. PostgreSQL permite `unaccent`, `pg_trgm` y columnas JSONB. El coste es requerir un servidor de base de datos.
- **React 19 y Tailwind 4.** Los tokens de la maquetación se mantienen en `index.css` sin configuración adicional. El frontend usa JSX.
- **Observer con `BackgroundTasks`.** Los observadores que escriben en base lo hacen en la transacción de la petición; el correo simulado queda diferido.
- **Adapter local en demostración, Cloudinary en producción.** El plan free de Render tiene disco efímero.
- **Entornos.** `local` (Docker o script), `test` (base `cosplay_test`, recreada en cada corrida) y `production` (Render con PostgreSQL administrado). Los secretos se leen de variables de entorno y `.env` está en `.gitignore`.

El detalle de las decisiones está en [`docs/DECISIONES.md`](docs/DECISIONES.md) y el mapa de módulos en [`estructura.md`](estructura.md).

## Seguridad y normativa

El prototipo aplica los controles OWASP A01, A02, A03 y A07, la **Ley 19.223** de delitos informáticos y la **Ley 21.719** de protección de datos personales. La auditoría de acciones de moderación sigue **ISO/IEC 27002** A.8.3 y A.8.15. No se publican datos personales reales y el directorio respeta el opt-in.

La verificación con OWASP ZAP está registrada en [`docs/evidencia_zap/`](docs/evidencia_zap/): escaneos pasivos y activos autenticados con dos roles, todos sin fallos. La configuración actual fija nginx 1.30.8 y desactiva `server_tokens` junto con cabeceras de seguridad. Quedan dos advertencias: `style-src 'unsafe-inline'`, requerida por los estilos en línea de React, y HTTP local sin TLS.

## Configuración

Todas las variables están en [`.env.example`](.env.example). El repositorio no contiene secretos. Para usar Neon, basta con apuntar `DATABASE_URL` a `postgresql+asyncpg://…`.

## Fuera de alcance

Pagos y transacciones, venta de entradas (solo enlaces externos), moderación automática de imágenes y prueba de carga para 10.000 usuarios.

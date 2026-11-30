# Guía de demostración

Recorrido para presentar el prototipo en clase, con la API real y las cuentas de demostración.

## Verificación previa

| Comprobación | Resultado |
|---|---|
| Backend (`pytest` sobre PostgreSQL) | 106 pruebas, 97% de cobertura |
| Interfaz (`npm test`) | 59 pruebas |
| Compilación (`npm run build`) | correcta, genera `dist/` |
| Recorrido HTTP real (`scripts/recorrido_http.py`) | 40/40 comprobaciones |
| API documentada | 60 rutas en `/docs` |

## Arranque

Con Docker:

```bash
docker compose up --build
```

- Web: http://localhost:8080
- API: http://localhost:8000/docs
- PostgreSQL: `localhost:5433`, usuario y clave `cosplay`

Sin Docker, con PostgreSQL local y las bases `cosplay` y `cosplay_test`:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\dev.ps1
```

- API: http://localhost:8000/docs
- Web: http://localhost:5173

El seed es idempotente. Para recargarlo: `python -m app.seed --reset` desde `backend/`.

## Cuentas

| Rol | Correo | Contraseña |
|---|---|---|
| Administrador/Moderador | `admin@cosplaychile.cl` | `Admin2026!` |
| Cosplayer | `camila@demo.cl` | `Cosplay2026!` |
| Cosmaker con ficha pública | `joaquin@demo.cl` | `Cosplay2026!` |
| Tienda | `tienda@demo.cl` | `Cosplay2026!` |
| Cuenta suspendida | `suspendido@demo.cl` | `Cosplay2026!` |

Las cuentas son inseguras por diseño y solo sirven para la demostración. No conviene dejarlas activas en un despliegue público.

Tras cinco intentos fallidos consecutivos, la cuenta se bloquea durante 15 minutos y la API responde `429`. Un inicio de sesión correcto reinicia el contador. En el guion de abajo, mostrar la clave incorrecta una sola vez y entrar después con la clave correcta.

## Guion de 12 minutos

1. **Portada (1 min).** Estadísticas de `/api/inicio`, buscador con autocompletado («EVA»), filtros rápidos por región y categoría.
2. **Directorio y mapa (1,5 min).** `/directorio`, tocar una región del mapa de Chile y abrir una ficha con precios, servicios y reseñas. «Ver mapa detallado» abre Leaflet.
3. **Guías (1 min).** `/guias`, filtrar por nivel, abrir una guía y compartirla. Mostrar video embebido y descarga HTML.
4. **Identificación (1 min).** Probar clave incorrecta y luego `suspendido@demo.cl` para mostrar el aviso de suspensión y el enlace a contacto.
5. **Publicar tutorial (1,5 min).** Entrar como `camila@demo.cl`, enviar un tutorial desde `/guias/publicar` con una imagen y ver el estado *Pendiente* y el aviso en la campana.
6. **Moderación (2 min).** Entrar como `admin@cosplaychile.cl`, aprobar el tutorial, resolver un reporte con «Ocultar y suspender», publicar el evento sugerido y abrir la bitácora.
7. **Comunidad y desafíos (1,5 min).** Responder un tema en `/comunidad` y participar en `/desafios` con foto y créditos.
8. **Perfil y seguridad (1 min).** Editar biografía y región en `/perfil`, activar el perfil público y revisar `/seguridad`.
9. **Calidad (1,5 min).** Mostrar `/docs` (60 rutas) y `.github/workflows/ci.yml` (106 pruebas de backend, 59 de interfaz, cobertura del 97%).
10. **Cierre (30 s).** Nombrar los cuatro patrones de diseño y el recorrido HTTP de 40/40.

## Endpoints útiles

| Acción | Ruta |
|---|---|
| Inicio de sesión | `POST /api/auth/login` con `{"email", "password"}` |
| Portada | `GET /api/inicio` |
| Búsqueda global | `GET /api/busqueda?q=EVA` y `/api/busqueda/sugerencias?q=EVA` |
| Mapa del directorio | `GET /api/directorio/mapa` |
| Enviar tutorial | `POST /api/contenidos` |
| Aprobar tutorial | `POST /api/moderacion/contenidos/{id}/publicar` |
| Sugerir evento | `POST /api/eventos/sugerir` |
| Reportar contenido | `POST /api/reportes` |
| Avisos | `GET /api/notificaciones`, `POST /api/notificaciones/leer-todas` |
| Auditoría (admin) | `GET /api/moderacion/auditoria` |
| Subir imagen | `POST /api/archivos` (multipart, campo `archivo`) |

## Demostración en Render

Las URLs públicas son:

- Web: https://cosplay-chile-web.onrender.com
- API: https://cosplay-chile-api.onrender.com/docs

El plan free entra en suspensión cuando no recibe tráfico. Abrir las URLs con cinco minutos de anticipación. Para comprobar el despliegue:

```bash
bash scripts/verificar_render.sh
```

Si el navegador muestra cifras o imágenes antiguas, es caché del navegador: abrir en ventana de incógnito o añadir `?v=2` a la URL.

## Checklist antes de entrar a clase

- [ ] `docker compose up --build` levanta web y API sin errores.
- [ ] `http://localhost:8000/docs` muestra 60 rutas.
- [ ] El inicio de sesión de `admin@cosplaychile.cl` y de `camila@demo.cl` responde 200; `suspendido@demo.cl` responde 403.
- [ ] La campana de `camila@demo.cl` muestra avisos después de responder un tema.
- [ ] `/moderacion` abre con la cuenta admin y muestra la bitácora.

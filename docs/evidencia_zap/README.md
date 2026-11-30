# Evidencia de verificación con OWASP ZAP

Los reportes se generaron con la imagen oficial `zaproxy/zap-stable` contra la pila local levantada con `docker compose` (frontend `localhost:8080`, API `localhost:8000`).

| Archivo | Alcance | Resultado |
|---|---|---|
| `zap_web_baseline.html`, `zap_web_baseline.json` | Baseline pasivo del frontend | 0 FAIL, 9 WARN, 59 PASS |
| `zap_api_baseline.html`, `zap_api_baseline.json` | Baseline pasivo de `/docs` | 0 FAIL, 7 WARN, 61 PASS |
| `zap_api_active_admin.html`, `zap_api_active_admin.json`, `zap_api_active_admin.md` | Active scan autenticado de la API, rol ADMIN | 86 URL importadas desde OpenAPI, 0 FAIL, 1 WARN, 122 PASS |
| `zap_api_active_user.html`, `zap_api_active_user.json`, `zap_api_active_user.md` | Active scan autenticado de la API, rol USUARIO | 86 URL importadas, 0 FAIL, 1 WARN, 122 PASS |
| `zap_web_active_pre_fix.html`, `zap_web_active_pre_fix.json`, `zap_web_active_pre_fix.md` | Active scan del frontend antes del ajuste de nginx | 0 FAIL, 8 WARN, 142 PASS; hallazgo alto `nginx Version with Known Vulnerabilities` (nginx 1.27.5) |
| `zap_web_active_final.html`, `zap_web_active_final.json`, `zap_web_active_final.md` | Active scan del frontend después del ajuste | 0 FAIL, 2 WARN, 148 PASS |
| `zap_hook.py` | Hook usado para limitar el active scan a 8 minutos, 2 minutos por regla y 4 hilos por host | — |

La alerta de severidad alta informó 32 CVE para nginx 1.27.5, entre ellos CVE-2026-113425, CVE-2026-118899, CVE-2026-123007 y CVE-2026-42533. La configuración actual fija `nginx:1.30.8-alpine` en `frontend/Dockerfile`, desactiva `server_tokens` y configura las cabeceras `Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `Cross-Origin-Opener-Policy`, `Cross-Origin-Embedder-Policy` y `Cross-Origin-Resource-Policy` en `frontend/nginx.conf`. Las versiones correctoras se verifican en los avisos oficiales de nginx (`https://nginx.org/en/security_advisories.html`) y en la tabla de reglas de ZAP (`https://www.zaproxy.org/docs/desktop/addons/passive-scan-rules/nginx-known-vulnerabilities/`).

Las dos advertencias que permanecen son `CSP: style-src unsafe-inline`, requerida por los estilos en línea de los componentes React, y `HTTP Only Site`, consecuencia de ejecutar el prototipo por HTTP en local. No se configuró TLS en este entorno.

Comandos de reproducción (desde la raíz del repositorio, con la pila levantada):

```bash
docker run --rm -v "$PWD/docs/evidencia_zap:/zap/wrk" \
  zaproxy/zap-stable zap-baseline.py \
  -t http://host.docker.internal:8080 -J zap_web_baseline.json -r zap_web_baseline.html -m 3 -I -s

docker run --rm -v "$PWD/docs/evidencia_zap:/zap/wrk" \
  -e ZAP_AUTH_HEADER_VALUE="Bearer $TOKEN_ADMIN" \
  -e ZAP_AUTH_HEADER_SITE="host.docker.internal:8000" \
  zaproxy/zap-stable zap-api-scan.py \
  -t http://host.docker.internal:8000/openapi.json -f openapi \
  -J zap_api_active_admin.json -r zap_api_active_admin.html -a -I -s -T 12 \
  --hook=/zap/wrk/zap_hook.py

docker run --rm -v "$PWD/docs/evidencia_zap:/zap/wrk" \
  zaproxy/zap-stable zap-full-scan.py \
  -t http://host.docker.internal:8080 -m 3 \
  -J zap_web_active_final.json -r zap_web_active_final.html -a -I -s -T 12 \
  --hook=/zap/wrk/zap_hook.py
```

Las cuentas temporales creadas para los dos escaneos autenticados (`zap.admin@demo.cl` y `zap.user@demo.cl`) se eliminaron al terminar. Las cuentas demo documentadas en `GUIA_DEMO.md` no se modificaron.

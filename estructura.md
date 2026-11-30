# Estructura del repositorio

Árbol principal y responsabilidad de cada módulo.

## Árbol

```text
cosplay-chile/
├── .github/workflows/ci.yml       pytest con cobertura y Vitest con build
├── .env.example                   variables de entorno, sin secretos
├── README.md                      puesta en marcha, pruebas y decisiones técnicas
├── GUIA_DEMO.md                   guion de demostración
├── estructura.md                  este archivo
├── docker-compose.yml             API, web y PostgreSQL
├── render.yaml                    despliegue de la API y del sitio estático
├── presentacion_3.docx            presentación de la Unidad 3
├── design/
│   └── Cosplay Chile — Frontend.html   maquetación de referencia
├── docs/
│   ├── informe_requerimientos.pdf RF-01…RF-40 y RNF-01…RNF-11
│   ├── DECISIONES.md              decisiones técnicas y de diseño
│   ├── TRAZABILIDAD.md            estado de cada requerimiento
│   ├── BRECHAS_DISENO.md          diferencias entre la maquetación y la API
│   └── evidencia_zap/             reportes y comandos de reproducción
├── backend/
│   ├── alembic/                   migraciones asíncronas
│   ├── app/
│   │   ├── main.py                compone routers, CORS, cabeceras y /media
│   │   ├── api/routers/           15 routers: auth, perfil, meta, archivos, contacto,
│   │   │                          contenidos, favoritos, notificaciones, moderación,
│   │   │                          directorio, eventos, reportes, comunidad, inicio, búsqueda
│   │   ├── core/                  configuración, dependencias JWT/roles, argon2
│   │   ├── db/                    session_manager.py (Singleton) y base.py
│   │   ├── models/                entidades SQLAlchemy
│   │   ├── patterns/
│   │   │   ├── contenido_factory.py      Factory Method
│   │   │   ├── observer/                 GestorEventos y tres observadores
│   │   │   └── storage/                  Adapter local y Cloudinary
│   │   ├── schemas/               contratos Pydantic
│   │   ├── services/              lógica de negocio por módulo
│   │   └── seed/                  datos de demostración e ilustraciones SVG
│   ├── scripts/recorrido_http.py  recorrido reproducible: 40/40 comprobaciones
│   └── tests/
│       ├── conftest.py            base de prueba, Alembic y limpieza por caso
│       ├── casos_por_rf.md        matriz requerimiento-prueba
│       └── test_*.py              106 pruebas de backend
├── evidencia/                     capturas de la interfaz
├── frontend/
│   ├── vite.config.js             proxy de /api y /media en desarrollo
│   ├── public/
│   └── src/
│       ├── api/client.js          cliente REST y traducción de errores
│       ├── App.jsx                tabla de rutas
│       ├── assets/diseno/         ilustraciones de la maquetación
│       ├── components/            componentes compartidos y de diseño
│       ├── contexto/              AuthContext y MetaContext
│       ├── pages/                 inicio, guías, directorio, calendario, comunidad,
│       │                          desafíos, perfil, favoritos, búsqueda, seguridad,
│       │                          privacidad y moderación
│       ├── index.css              tokens, tipografías y estilos
│       └── test/                  59 pruebas de interfaz en 8 archivos
└── scripts/
    ├── dev.ps1                    arranque local en Windows
    ├── configurar_render.py       configuración idempotente del servicio en Render
    └── verificar_render.sh        comprobación del despliegue
```

## Responsabilidades por capa

| Capa | Hace | No hace |
|---|---|---|
| `models` | Define entidades y reglas de integridad de la base | No valida HTTP |
| `schemas` | Valida entradas y da forma a las salidas | No accede a la base |
| `services` | Consultas y lógica de negocio | No conocen FastAPI |
| `api/routers` | HTTP, permisos y códigos de estado | No contiene reglas de negocio |
| `patterns` | Singleton, Factory, Observer y Adapter transversales | No sustituyen a un servicio |
| `main.py` | Compone la aplicación | No contiene lógica de negocio |
| `frontend/src/api` | Comunicación con `/api` y errores en español | No decide diseño |
| `frontend/src/pages` | Pantallas de la interfaz | No implementan reglas de negocio |

## Dependencias entre capas

- `models` no importa nada de `schemas`, `services` ni `api`.
- `schemas` puede importar `models` para aliases y enumerados.
- `services` no importa nada de `api`.
- `api` puede importar todo lo anterior.
- `main.py` solo compone.

"""Pruebas de calidad no funcional y controles OWASP sin herramientas externas.

Complementan la suite funcional con: cabeceras de respuesta, manipulación de
tokens, entradas hostiles, escalación de privilegios en el registro y una
comprobación de respuesta de los catálogos con datos cargados. El umbral de
tiempo es deliberadamente amplio: es un smoke de rendimiento, no una prueba de
carga.
"""
import time

import pytest

from app.seed.base import seed_base
from app.seed.comunidad import seed_comunidad
from app.seed.contenidos import seed_contenidos
from app.seed.imagenes import generar_todas
from tests.conftest import token_de


async def _sembrar_catalogos(db, tmp_path) -> None:
    contexto = {"imagenes": generar_todas(tmp_path)}
    await seed_base(db, contexto)
    await seed_contenidos(db, contexto)
    await seed_comunidad(db, contexto)
    await db.commit()


async def test_cabeceras_de_seguridad(client) -> None:
    respuesta = await client.get("/api/salud")
    assert respuesta.status_code == 200
    assert respuesta.headers["x-content-type-options"] == "nosniff"
    assert respuesta.headers["x-frame-options"] == "DENY"
    assert respuesta.headers["referrer-policy"] == "strict-origin-when-cross-origin"


async def test_token_modificado_no_autoriza(client, usuario) -> None:
    cabeceras = await token_de(client, usuario.email)
    token = cabeceras["Authorization"].split(" ", 1)[1]
    manipulado = token[:-2] + ("aa" if token[-2:] != "aa" else "bb")

    respuesta = await client.get(
        "/api/auth/me", headers={"Authorization": f"Bearer {manipulado}"}
    )
    assert respuesta.status_code == 401


@pytest.mark.parametrize("texto", ["' OR 1=1 --", "<script>alert(1)</script>", "%00"])
async def test_entradas_hostiles_en_busqueda_no_rompen_el_servicio(client, texto) -> None:
    respuesta = await client.get("/api/busqueda", params={"q": texto})
    assert respuesta.status_code == 200
    assert respuesta.json()["q"] == texto


async def test_registro_no_acepta_rol_de_administrador(client, db) -> None:
    respuesta = await client.post("/api/auth/registro", json={
        "nombre": "Intento de escalación",
        "email": "escalacion@test.cl",
        "password": "Prueba2026!",
        "acepta_privacidad": True,
        "rol": "ADMIN",
        "es_admin": True,
    })
    assert respuesta.status_code == 201, respuesta.text
    assert respuesta.json()["usuario"]["rol"] == "USUARIO"


async def test_smoke_de_rendimiento_con_catalogo_cargado(client, db, tmp_path) -> None:
    await _sembrar_catalogos(db, tmp_path)

    inicio = time.perf_counter()
    for _ in range(10):
        contenidos = await client.get("/api/contenidos", params={"por_pagina": 12})
        directorio = await client.get("/api/directorio", params={"por_pagina": 12})
        assert contenidos.status_code == 200
        assert directorio.status_code == 200
    transcurrido = time.perf_counter() - inicio

    assert transcurrido < 5, f"20 consultas tardaron {transcurrido:.2f} s"

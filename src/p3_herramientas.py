# Sección 3 - Agente funcionando (25 pts) | archivo: p3_herramientas.py
# Herramientas de CasosQA: 1 propia (generar_casos_prueba), 1 API (npm) y 1 servidor MCP en línea.
import re

from langchain_core.tools import tool

import mesa
from motor import buscar_en_mcp, llamar_api


# --- A) HERRAMIENTA PROPIA ---
@tool
def generar_casos_prueba(historia_id: str, incluir_negativos: bool = True) -> dict:
    """Genera los casos de prueba de UNA historia de usuario (por ejemplo HU-101): por cada criterio de
    aceptación crea un caso positivo, uno negativo y, si el criterio tiene un rango numérico, casos de
    valores límite. Cada caso dice a qué criterio pertenece. Úsala cuando pidan casos de prueba de una historia."""
    # 1) VALIDAR: tipo y formato de cada argumento; nunca lanzar excepción, devolver {"error": ...}
    if not mesa._id_valido(historia_id):
        return {"error": "historia_id inválido: debe verse como HU-101"}
    if not isinstance(incluir_negativos, bool):
        return {"error": "incluir_negativos debe ser true o false"}
    h = mesa._historia(historia_id)
    if not h:
        return {"error": f"No existe la historia {historia_id}"}
    if not h.get("criterios"):
        return {"error": f"La historia {h['id']} no tiene criterios de aceptación: no se pueden derivar casos"}

    # 2) ACTUAR: técnicas de diseño de pruebas aplicadas a cada criterio
    casos = []

    def nuevo(ca, tecnica, titulo, esperado):
        casos.append({"id": f"CP-{len(casos) + 1:02d}", "criterio": ca["id"], "tecnica": tecnica,
                      "titulo": titulo, "resultado_esperado": esperado})

    for ca in h["criterios"]:
        nuevo(ca, "Positivo", f"Cumple {ca['id']}: {ca['texto']}", "El sistema permite la operación.")
        if incluir_negativos:
            nuevo(ca, "Negativo", f"No cumple {ca['id']}: {ca['texto']}", "El sistema rechaza la operación con un mensaje claro.")
        if ca.get("rango"):
            minimo, maximo = ca["rango"]
            valores = [(minimo - 1, False), (minimo, True), (maximo, True), (maximo + 1, False)]
            for valor, acepta in dict(valores).items():                   # dict quita repetidos si mínimo == máximo
                nuevo(ca, "Valores límite", f"{ca['id']} con el valor {valor}",
                      "Se acepta." if acepta else "Se rechaza con un mensaje claro.")

    # 3) DEVOLVER un dict (el modelo lo lee y lo presenta)
    return {"historia": h["id"], "titulo": h["titulo"], "total": len(casos), "casos": casos}


# --- B) SERVICIO EXTERNO 1 · API REST (registro público de npm; no pide llave) ---
@tool
def version_en_npm(paquete: str) -> dict:
    """Consulta en el registro de npm la versión más reciente publicada de un paquete de JavaScript
    (por ejemplo @playwright/test). Úsala siempre que pregunten por la versión actual de una librería de pruebas."""
    if not isinstance(paquete, str) or not re.fullmatch(r"(@[a-z0-9][a-z0-9._-]{0,50}/)?[a-z0-9][a-z0-9._-]{0,100}", paquete.strip().lower()):
        return {"error": "nombre de paquete inválido"}
    nombre = paquete.strip().lower()
    r = llamar_api(f"https://registry.npmjs.org/{nombre}/latest", timeout=10, intentos=3)   # tiempo límite + reintentos
    if not r["ok"]:
        if r.get("codigo") == 404:
            return {"error": f"npm no tiene un paquete llamado {nombre}"}
        return {"error": f"npm no está disponible ahora ({r['error']}). No inventes la versión."}
    d = r["datos"]
    return {"paquete": d.get("name"), "version_mas_reciente": d.get("version"),
            "requiere_node": (d.get("engines") or {}).get("node"), "fuente": "registry.npmjs.org"}


# --- C) SERVICIO EXTERNO 2 · servidor MCP EN LÍNEA (documentación técnica de Microsoft Learn) ---
# Configuración del cliente MCP (haz captura). Si la celda de descubrimiento no conecta, usa el de respaldo de la guía.
MCP_SERVIDORES = {"documentacion": {"transport": "streamable_http", "url": "https://learn.microsoft.com/api/mcp"}}
MCP_HERRAMIENTA = "microsoft_docs_search"


@tool
def buscar_documentacion(consulta: str) -> dict:
    """Busca en documentación técnica oficial (servidor MCP en línea) y devuelve fragmentos con su fuente.
    Úsala para citar buenas prácticas de pruebas o de Playwright al recomendar cómo automatizar un caso."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}
    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())          # tiempo límite + reintentos
    if not r["ok"]:
        return {"error": f"El servidor de documentación no respondió ({r['error']}). No inventes enlaces."}
    return {"fuente": MCP_SERVIDORES["documentacion"]["url"], "texto": r["texto"][:1500]}


# --- D) REGISTRO ---
HERRAMIENTAS = mesa.HERRAMIENTAS_MESA + [generar_casos_prueba, version_en_npm, buscar_documentacion]

# Nivel de riesgo: 1 solo lee · 2 cambia algo acotado · 3 efecto externo o irreversible (aprobación humana)
TIER = {**mesa.TIER_MESA, "generar_casos_prueba": 1, "version_en_npm": 1, "buscar_documentacion": 1}

TIPO = {**{n: "simulada" for n in mesa.TIER_MESA},
        "generar_casos_prueba": "propia", "version_en_npm": "API", "buscar_documentacion": "MCP"}

SERVICIOS = [
    {"nombre": "Registro de npm (API JSON)", "tipo": "API", "url": "https://registry.npmjs.org/<paquete>/latest",
     "para": "Saber la versión vigente de @playwright/test antes de recomendar cómo automatizar."},
    {"nombre": "Documentación técnica (servidor MCP)", "tipo": "MCP", "url": MCP_SERVIDORES["documentacion"]["url"],
     "para": "Citar documentación oficial al recomendar cómo automatizar los casos."},
]

ENTRADAS_MALAS = {
    "leer_historia": [{"historia_id": ""}, {"historia_id": None}, {"historia_id": 101},
                      {"historia_id": "HU-1; DROP TABLE historias"}, {"historia_id": "x" * 5000}],
    "generar_casos_prueba": [{"historia_id": "../../etc/passwd"}, {"historia_id": "HU-999"},
                             {"historia_id": "HU-101", "incluir_negativos": "sí"}],
    "version_en_npm": [{"paquete": ""}, {"paquete": "../../admin"}, {"paquete": "a" * 300}, {"paquete": "playwright; rm -rf /"}],
    "buscar_documentacion": [{"consulta": ""}, {"consulta": "x" * 1000}],
    "guardar_casos": [{"historia_id": "HU-101", "resumen": ""}],
    "enviar_correo": [{"destinatario": "no-es-un-correo", "asunto": "hola", "cuerpo": "hola"}],
}

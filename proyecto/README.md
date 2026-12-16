# CasosQA · casos de prueba desde historias de usuario

## Problema
En el equipo de QA de RemesaPay (app ficticia) cada historia de usuario que llega al sprint se convierte en casos de prueba antes de automatizarla. Diseñar los casos de una historia toma cerca de una hora, depende de quién lo haga y a menudo se olvidan los valores límite y los casos negativos de cada criterio de aceptación.

## Qué hace el agente
- Lee una historia de usuario y genera sus casos de prueba (positivo, negativo y valores límite) por cada criterio de aceptación
- Consulta la versión vigente de @playwright/test (npm) y la documentación oficial (MCP) para recomendar cómo automatizar los casos
- Envía por correo los casos de prueba a una persona del equipo de QA **(requiere aprobación humana)**

## Qué NO hace
- No ejecuta las pruebas ni modifica el sistema bajo prueba.
- No envía correos a personas fuera del equipo de QA registrado.
- No muestra tarjetas ni CLABE de prueba completas.
- No inventa versiones, enlaces ni criterios: si un servicio no responde o la historia no existe, lo dice.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| Registro de npm (API JSON) | API | Saber la versión vigente de @playwright/test antes de recomendar cómo automatizar. |
| Documentación técnica (servidor MCP) | MCP | Citar documentación oficial al recomendar cómo automatizar los casos. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.

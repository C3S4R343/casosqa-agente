# Proyecto: CasosQA — casos de prueba a partir de historias de usuario.

PROYECTO = {
    "nombre": "CasosQA · casos de prueba desde historias de usuario",

    "situacion": "En el equipo de QA de RemesaPay (app ficticia) cada historia de usuario que llega al sprint se convierte en casos de prueba antes de automatizarla.",
    "brecha":    "Diseñar los casos de una historia toma cerca de una hora, depende de quién lo haga y a menudo se olvidan los valores límite y los casos negativos de cada criterio de aceptación.",
    "impacto":   "Las pruebas llegan tarde al sprint, la cobertura de los criterios es desigual y los defectos de bordes (montos mínimos y máximos, formatos) se escapan a producción.",
    "necesidad": "Un agente que lea la historia, genere casos trazables a cada criterio con técnicas de diseño (positivo, negativo, valores límite), consulte la versión vigente de Playwright y su documentación, y solo envíe los casos al equipo con aprobación humana.",

    "tareas": [
        ("Lee una historia de usuario y genera sus casos de prueba (positivo, negativo y valores límite) por cada criterio de aceptación", False, ""),
        ("Consulta la versión vigente de @playwright/test (npm) y la documentación oficial (MCP) para recomendar cómo automatizar los casos", False, ""),
        ("Envía por correo los casos de prueba a una persona del equipo de QA", True,
         "Un correo sale del agente y no se puede deshacer; si el destinatario es incorrecto o el cuerpo lleva datos de prueba sensibles, se filtran."),
    ],

    "no_hace": [
        "No ejecuta las pruebas ni modifica el sistema bajo prueba.",
        "No envía correos a personas fuera del equipo de QA registrado.",
        "No muestra tarjetas ni CLABE de prueba completas.",
        "No inventa versiones, enlaces ni criterios: si un servicio no responde o la historia no existe, lo dice.",
    ],

    "requisitos_funcionales": [
        "Listar y leer historias de usuario con sus criterios de aceptación.",
        "Generar casos de prueba trazables a cada criterio (CA1, CA2…).",
        "Consultar la versión más reciente de un paquete en el registro de npm.",
        "Buscar en documentación técnica mediante un servidor MCP en línea.",
        "Enviar los casos por correo solo con aprobación humana.",
    ],
    "requisitos_no_funcionales": [
        "Responder cada solicitud en menos de 30 s con el modelo gratuito (Gemini).",
        "Pausar antes de cualquier envío hasta que una persona apruebe y recuperar la conversación si el proceso se reinicia.",
        "Seguridad: ninguna llave en el código y ningún dato sensible de prueba completo en las respuestas.",
    ],
}

ENLACE_REPO = "https://github.com/C3S4R343/casosqa-agente"

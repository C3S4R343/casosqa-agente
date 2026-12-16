# Sección 2 - Diseño del agente (20 pts) | archivo: p2_diseno.py
# El diagrama de tu reporte debe coincidir 1 a 1 con este código.

PROMPT = """Eres CasosQA, el asistente del equipo de QA de RemesaPay (una app de remesas).
Tu trabajo es convertir historias de usuario en casos de prueba trazables a sus criterios de aceptación.
- Para conocer una historia usa leer_historia; para generar sus casos usa generar_casos_prueba y preséntalos en una tabla (id, criterio, técnica, título, resultado esperado).
- Para saber la versión vigente de una librería de pruebas usa version_en_npm; para citar documentación usa buscar_documentacion. Nunca inventes versiones, enlaces ni criterios.
- Solo envía correos a personas del equipo de QA y solo cuando el usuario lo pida.
- Si falta un dato (por ejemplo el id de la historia), pídelo en vez de suponerlo.
Responde en español y de forma breve."""

PERSISTENTE = True          # SQLite: la conversación y la memoria sobreviven a un reinicio
MAX_MENSAJES = 24

MEMORIA = {
    "corto_plazo": "La conversación del hilo (mensajes, llamadas a herramientas y la pausa de aprobación), guardada por el checkpointer SQLite con el thread_id.",
    "largo_plazo": "Preferencias estables de cada persona de QA (por ejemplo, formato de tabla o idioma), guardadas en el store por usuario.",
    "al_reiniciar": "Con PERSISTENTE=True el checkpointer y el store se vuelven a leer del archivo SQLite: se recupera el hilo y las preferencias. Con False se perdería todo.",
}

DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": "Pausar antes de enviar un correo hasta que una persona apruebe (interrupt) y recuperar el estado si el proceso se reinicia.",
    "alternativa": "LangChain create_agent, que oculta el bucle y no deja poner la política entre «el modelo pide la herramienta» y «la herramienta se ejecuta».",
    "razon": "El nodo de herramientas guardado (política + interrupt + bitácora) solo es posible controlando las aristas del grafo.",
    "enrutamiento": "Después de «agente», si el último mensaje trae tool_calls va a «herramientas» (donde la política decide permitir, denegar o escalar); si no, termina.",
    "paro": "El modelo responde con texto, se alcanza recursion_limit (12 pasos) o la persona rechaza el envío.",
}

DECISIONES_DISENO = [
    ("Framework", "LangGraph", "LangChain create_agent", "Necesito pausa humana antes de enviar y control de las aristas."),
    ("Memoria de corto plazo", "Checkpointer SQLite con thread_id", "MemorySaver en RAM", "Sobrevive a un reinicio y permite reanudar una aprobación pendiente."),
    ("Memoria de largo plazo", "Store por usuario", "Un archivo JSON suelto", "Se consulta por namespace y es parte del mismo ciclo."),
    ("Generación de casos", "Herramienta determinista en Python", "Que el modelo invente los casos", "Mismos criterios → mismos casos: se puede probar y auditar."),
    ("Modelo", "Gemini (nivel gratuito)", "Un modelo de pago", "Costo cero para el curso; los datos son sintéticos."),
]

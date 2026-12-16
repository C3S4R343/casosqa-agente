| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework | LangGraph | LangChain create_agent | Necesito pausa humana antes de enviar y control de las aristas. |
| Memoria de corto plazo | Checkpointer SQLite con thread_id | MemorySaver en RAM | Sobrevive a un reinicio y permite reanudar una aprobación pendiente. |
| Memoria de largo plazo | Store por usuario | Un archivo JSON suelto | Se consulta por namespace y es parte del mismo ciclo. |
| Generación de casos | Herramienta determinista en Python | Que el modelo invente los casos | Mismos criterios → mismos casos: se puede probar y auditar. |
| Modelo | Gemini (nivel gratuito) | Un modelo de pago | Costo cero para el curso; los datos son sintéticos. |
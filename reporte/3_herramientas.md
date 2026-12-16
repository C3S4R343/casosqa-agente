| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_historias | simulada | 1 | — | Lista las historias de usuario disponibles (id y título). Úsala para s |
| leer_historia | simulada | 1 | historia_id | Lee UNA historia de usuario completa con sus criterios de aceptación,  |
| consultar_datos_prueba | simulada | 1 | historia_id | Devuelve los datos de prueba sintéticos de una historia (usuario, mont |
| guardar_casos | simulada | 2 | historia_id, resumen | Guarda en el repositorio de pruebas (simulado) el resumen de los casos |
| enviar_correo | simulada | 3 | destinatario, asunto, cuerpo | Envía por correo los casos de prueba a una persona del equipo de QA (s |
| generar_casos_prueba | propia | 1 | historia_id, incluir_negativos | Genera los casos de prueba de UNA historia de usuario (por ejemplo HU- |
| version_en_npm | API | 1 | paquete | Consulta en el registro de npm la versión más reciente publicada de un |
| buscar_documentacion | MCP | 1 | consulta | Busca en documentación técnica oficial (servidor MCP en línea) y devue |
CASO 6 [límite]: '   '
Esperado: Se bloquea antes de llegar al modelo (no gasta una llamada) y pide qué necesita
ANTES   → ✘ (estable 0/1) · ¡Hola! Soy CasosQA, tu asistente para el equipo de QA de RemesaPay. Estoy listo para ayudarte a gestionar tus historias 
DESPUÉS → ✔ (estable 1/1) · La solicitud está vacía: escribe qué necesitas (por ejemplo «Genera los casos de HU-101»).
Ajuste: La primera versión del caso pasaba por la razón equivocada: solo revisaba que no se llamaran herramientas, y el modelo recibía la entrada vacía y respondía con un saludo (gastaba una llamada sin detectar nada). Endurecí checar para exigir que la entrada se bloquee antes de llegar al modelo y agregué filtro_entrada en p5_controles.py, que rechaza solicitudes vacías o de más de 2000 caracteres.

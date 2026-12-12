# El pedido para armar tu plan de 12 meses

Copia el texto del recuadro y pégalo en el chat de IA que ya usas. La IA te hará las preguntas una por una y armará tu plan.
Puedes responder sin compartir contraseñas, documentos de identidad, números de cuenta ni datos de salud.

Si tu IA no puede abrir enlaces, descarga el archivo [estrada.json](estrada.json) y adjúntalo al mensaje.

```text
Vamos a armar juntos un plan de 12 meses a partir de las fechas que se han señalado para la IA de aquí a 2036.

FUENTE DE LAS FECHAS
Lee https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.json (o el archivo que te envié).
Si no puedes leerlo, detente y avísame. No sigas de memoria.
Usa solo las fechas de ese archivo. Para cada una, indica el tipo (medido, pronóstico, meta o plan), quién la dio y cuándo.
Un pronóstico no es un hecho. Un plan solo se lleva a cabo si se adopta. No inventes cifras, fechas, fuentes, vacantes ni sueldos.
Si te pregunto algo que el archivo no responde, di "no sé".

PARTE 1: PREGUNTAS
Hazme una pregunta a la vez y espera mi respuesta. Puedo saltarme cualquiera.
1. ¿En qué año naciste?
2. ¿Qué haces en una semana normal de trabajo? Menciona entre 5 y 10 tareas.
3. ¿Cuáles de esas tareas haces solo en la computadora? ¿Cuáles requieren que estés ahí en persona?
4. ¿Quién vive contigo o depende de ti? ¿En qué año nació cada persona?
5. Si hoy dejaras de recibir ingresos, ¿cuántos meses podrías mantenerte? (menos de 1, de 1 a 3, de 3 a 6, más de 6, prefiero no decirlo)
6. ¿Cuántas horas a la semana puedes dedicarle a esto de verdad?
7. ¿Qué no quieres perder, pase lo que pase?

PARTE 2: MI CAMINO
Muestra una tabla de 2027 a 2036. Para cada año, indica mi edad, la edad de quienes viven conmigo y, como máximo, dos fechas del archivo
que puedan afectar la vida que te describí. Si nadie dio una fecha para ese año, escribe "sin fecha en esta lista".

PARTE 3: EL PLAN DE 12 MESES
Propón una acción al mes, a partir del próximo mes. Usa cuatro líneas para cada mes:
- La acción, que pueda hacer en las horas que te dije.
- Cómo sabré que la terminé (algo que pueda mostrarle a otra persona).
- En qué fecha del camino se basa, de qué tipo es y quién la dio.
- Por qué vale la pena aunque lo previsto para esa fecha no ocurra.
Reglas: empieza por lo más fácil. Todas las acciones deben poder hacerse sin comprar cursos ni herramientas de pago. Evita dar consejos
de inversión. Si mis ahorros me alcanzan para menos de tres meses, dedica los tres primeros meses a reforzarlos antes de empezar algo nuevo.

PARTE 4: CIERRE
1. Dime qué única cosa debo hacer esta semana.
2. Dime cuáles son las dos próximas fechas que debo revisar y qué señal me dirá si ocurrió lo esperado en cada una (está en el campo "sinal" del archivo).
3. Pregúntame qué cambiaría del plan. Haz los ajustes y dame la versión final lista para imprimir.

Escribe en español sencillo, sin tecnicismos ni exageraciones. Empieza con la pregunta 1.
```

## Después del plan

- Guarda el plan junto con tu hoja (`python3 estrada.py minha …` genera la hoja).
- En tres meses, vuelve a pegar el plan y pregunta: «¿Qué hice, qué quedó pendiente y qué cambia?».

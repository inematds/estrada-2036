# PLAYBOOK — Estrada 2036, desde una carpeta vacía hasta una página que muestra tu edad en cada fecha

Guía (qué es y por qué importa): https://inematds.github.io/estrada-2036/guia/es/ · Kit listo para usar: https://github.com/inematds/estrada-2036

## 1. Lo que vas a construir

Una línea de tiempo personal. Ingresas tu año de nacimiento y ves qué edad tienes en cada fecha marcada, junto con la fuente y una acción que puedes tomar. El ejemplo usa la IA. Cambia las fechas para usar la línea de tiempo con otros temas, como las obras de tu barrio, la jubilación o la escuela de tus hijos.

```text
estrada.json ──> estrada.py minha ─────> estrada.html (imprimir) + estrada.md (editar)
     │      └──> estrada.py conferir ──> marcas.json ──> estrada.py placar
     └── + traducoes/ ──> gerar_dados_guia.py ──> guia/assets/estrada-dados-*.js ──> estrada.js (página)
PROMPT.es.md ──> la IA conversacional ──> plan de 12 meses
```

## 2. Antes de empezar

- Necesitas Python 3.8 o una versión posterior y un navegador. No necesitas bibliotecas adicionales ni API. Es gratis.
- Si ya tienes los archivos, te tomará cerca de una hora. Lo que más tarda es encontrar y leer las fuentes.
- Estos pasos se probaron el 12/12/2026 en Linux, con Python 3.12 y en una carpeta vacía.

## 3. La estructura final

```text
estrada-2036/
├── estrada.json               # las fechas
├── estrada.py                 # minha, conferir, placar
├── PROMPT.es.md                  # entrevista + plan de 12 meses
├── gerar_dados_guia.py        # lleva el JSON a la página
├── traducoes/en.json, es.json
├── testes/test_estrada.py
├── exemplo/                   # hoja de una familia ficticia
└── guia/index.html, en/, es/, assets/
```

## 4. Pasos

Quién hace cada paso: 🧠 tú · ⚙️ script · 🤖 Claude Code o Codex.

### Paso 1 — Crear la carpeta (🧠)

```bash
mkdir -p estrada-2036/testes && cd estrada-2036
```

Comprueba que la salida de `pwd` termine en `estrada-2036`.

### Paso 2 — Escribir las fechas (🧠)

Cada fecha es una parada en `estrada.json`. Abre la fuente antes de escribir. Así se ve una parada completa:

```json
{
  "id": "lua-artemis", "de": 2028, "ate": 2028, "tipo": "META", "tema": "mundo",
  "titulo": "Astronautas voltam a pisar na Lua",
  "afirmacao": "A NASA mira o começo de 2028 para o primeiro pouso com gente na Lua do programa Artemis, na missão Artemis IV.",
  "cautela": "O pouso depende de um módulo que ainda está em desenvolvimento.",
  "quem": "NASA", "dito_em": "2026", "fonte": "https://www.nasa.gov/event/artemis-iv/",
  "sinal": "Transmissão da NASA com astronautas andando na Lua.",
  "conferir_em": "2028-06-30", "estado": "aberta",
  "mudou_de_prazo": {"antes": "em janeiro de 2024, o pouso estava marcado para setembro de 2026, na Artemis III",
    "agora": "começo de 2028, na Artemis IV", "sentido": "depois",
    "fonte": "https://www.nasa.gov/news-release/nasa-shares-progress-toward-early-artemis-moon-missions-with-crew/"},
  "acao": "Combine de ver o pouso com quem mora com você."
}
```

Hay cuatro tipos: `MEDIDO` (ya ocurrió), `PREVISÃO` (alguien cree que ocurrirá), `META` (la empresa se la fijó) y `PLANO` (solo se hará si se adopta).
Para un rango de años, usa `de` y `ate`. Para «2030, un año más o menos», agrega también `"centro": 2030`.

Para empezar con el archivo del kit:

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.json
```

Comprueba que `python3 -c "import json;print(len(json.load(open('estrada.json'))['paradas']))"` muestre `17`.

### Paso 3 — Escribir el programa (🤖 o copia)

Abre la IA en la carpeta y pídele lo siguiente:

```text
Lee estrada.json y crea estrada.py en Python 3.8+, con la biblioteca estándar, sin internet y con tres comandos.
minha: recibe --nasci, --nome, --trabalho, --mora "Nome:ano" (se puede repetir) y --saida. Calcula la edad de cada persona de 2027 a 2036 y guarda estrada.md y estrada.html. Cada parada muestra el tipo, el título, quién lo dijo, cuándo, la fuente, qué tener en cuenta, la señal, si el plazo ya cambió y la acción. Incluye una casilla para marcar. Si un año no tiene fechas, indica que nadie fijó ninguna. Genera un solo archivo HTML, con CSS para imprimir en A4. Escapa todo el texto que introduzca la persona.
conferir: enumera las paradas que tienen el campo conferir_em vencido y siguen sin marcar. --marcar ID=aconteceu|atrasou|nao_aconteceu exige --prova con una URL y guarda el resultado en marcas.json.
placar: muestra los aciertos por persona. Cuenta solo las paradas de tipo PREVISÃO y META cuyo plazo ya venció. Las de tipo PLANO nunca cuentan.
Acepta --hoje AAAA-MM-DD para probar fechas futuras. Si el año no es válido, muestra un mensaje que explique cómo corregirlo y devuelve el código de salida 2. Escribe también las pruebas.
```

También puedes copiar el programa ya hecho:

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.py
curl -fsSL -o testes/test_estrada.py https://raw.githubusercontent.com/inematds/estrada-2036/main/testes/test_estrada.py
```

Este fragmento de `estrada.py` decide en qué año aparece la parada:

```python
novas = [p for p in dados["paradas"] if p.get("centro", p["de"]) == ano]
seguem = [p for p in dados["paradas"] if p["de"] <= ano <= p["ate"] and p not in novas]
```

Para comprobarlo, ejecuta:

```bash
python3 estrada.py minha --nasci 1988 --nome Marina --trabalho contadora --mora "Davi:2015" --saida minha
```

→ `Em 2036, Marina faz 48 anos.` También se crean los archivos `minha/estrada.html` y `minha/estrada.md`.

### Paso 4 — Revisar los plazos (⚙️)

```bash
python3 estrada.py conferir
python3 estrada.py --hoje 2028-01-01 conferir
```

El primer comando debe mostrar la próxima fecha (31/12/2027). El segundo debe enumerar las fechas que ya vencieron al 1 de enero de 2028.

### Paso 5 — Pedir el plan (🧠)

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/PROMPT.es.md
```

En el texto, reemplaza la dirección de `estrada.json` por la tuya. Para comprobarlo, pega el texto en un chat con una IA. La primera respuesta debe ser una sola pregunta.

### Paso 6 — La página con el camino (🤖 o copia)

Lo más rápido es usar el kit completo, reemplazar `estrada.json` y volver a generar los datos de la página:

```bash
cd .. && git clone https://github.com/inematds/estrada-2036.git kit && cd kit
python3 gerar_dados_guia.py
python3 -m unittest discover -s testes
python3 -m http.server 8000
```

Las pruebas deben terminar con `OK`. En `http://localhost:8000/guia/`, escribe 1988 y toca 2030 → `Em 2030, você completa 42 anos.`

La página carga los datos desde un archivo `.js` y hace el cálculo en el navegador. Funciona sin `fetch` y sin guardar datos.

### Paso 7 — Publicar (🧠)

```bash
gh repo create SEU-USUARIO/minha-estrada --public --source . --push
```

Activa GitHub Pages en Settings → Pages. Comprueba que la página cargue en `https://SEU-USUARIO.github.io/minha-estrada/guia/es/`.

## 5. Programación y seguimiento

No hace falta dejar nada encendido. Para recibir un recordatorio, programa una revisión mensual en `crontab -e`:

```text
0 9 1 * * cd /caminho/estrada-2036 && python3 estrada.py conferir >> conferir.log
```

El resultado te dice cuántos plazos vencieron y siguen pendientes de que los marques.

## 6. Si algo sale mal

- `'…' não é um ano`: usa cuatro dígitos, como 1988.
- `Não entendi '…'` en `--mora`: escribe el nombre, dos puntos y el año, todo entre comillas: `"Davi:2015"`.
- Falla la prueba `test_dados_do_guia_em_dia`: cambiaste `estrada.json` y no ejecutaste `gerar_dados_guia.py`.
- `traducoes/en.json não tem os mesmos campos`: falta traducir una parada nueva.
- La hoja sale sin fotos: las imágenes están en `guia/assets/anos/`. Si solo tienes el archivo `estrada.py`, la hoja funciona igual, pero se genera sin fotos.

## 7. Próximos pasos

- Cambia el tema y las fechas. Conserva los campos.
- Cuando venza un plazo, registra el resultado con una prueba y revisa el `placar`.
- Anota tus propias fechas (fin del financiamiento, graduación) junto a los pronósticos.

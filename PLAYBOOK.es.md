# PLAYBOOK — Estrada 2036, de una carpeta vacía a una página que muestra tu edad en cada fecha

Guía (qué es y por qué importa): https://inematds.github.io/estrada-2036/guia/es/ · Kit listo para usar: https://github.com/inematds/estrada-2036

## 1. Lo que vas a construir

Una línea de tiempo personal. Indicas en qué año naciste y ves qué edad tendrás en cada fecha marcada, junto con la fuente y una acción. El ejemplo trata sobre la IA. Cambia las fechas para usarla con otro tema, como las obras de tu barrio, la jubilación o la escuela de tus hijos.

```text
estrada.json ──> estrada.py minha ─────> estrada.html (imprimir) + estrada.md (editar)
     │      └──> estrada.py conferir ──> marcas.json ──> estrada.py placar
     └── + traducoes/ ──> gerar_dados_guia.py ──> guia/assets/estrada-dados-*.js ──> estrada.js (página)
PROMPT.es.md ──> IA conversacional ──> plan de 12 meses
```

## 2. Antes de empezar

- Python 3.8 o una versión más reciente y un navegador. No necesitas bibliotecas adicionales ni API. Es gratis.
- Tiempo: alrededor de una hora si ya tienes los archivos listos. Lo que más tarda es encontrar y leer las fuentes.
- Los pasos de abajo se probaron el 12/12/2026 en Linux, con Python 3.12 y en una carpeta vacía.

## 3. La estructura final de archivos

```text
estrada-2036/
├── estrada.json               # las fechas
├── estrada.py                 # minha, conferir, placar
├── PROMPT.es.md                  # entrevista y plan de 12 meses
├── gerar_dados_guia.py        # lleva los datos del JSON a la página
├── traducoes/en.json, es.json
├── testes/test_estrada.py
├── exemplo/                   # hoja de una familia ficticia
└── guia/index.html, en/, es/, assets/
```

## 4. Pasos

Quién lo hace: 🧠 tú · ⚙️ script · 🤖 Claude Code o Codex.

### Paso 1 — Crear la carpeta (🧠)

```bash
mkdir -p estrada-2036/testes && cd estrada-2036
```

Para verificar, ejecuta `pwd`. La ruta debe terminar en `estrada-2036`.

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

Los tipos son `MEDIDO` (ya ocurrió), `PREVISÃO` (alguien cree que ocurrirá), `META` (la empresa se la fijó) y `PLANO` (solo ocurrirá si se adopta).
Para un rango de años, usa `de` y `ate`. Para «2030, con un año de margen», agrega también `"centro": 2030`.

Para empezar con el archivo del kit:

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.json
```

Para verificar, ejecuta `python3 -c "import json;print(len(json.load(open('estrada.json'))['paradas']))"`. Debe mostrar `17`.

### Paso 3 — Escribir el programa (🤖 o copiarlo)

Abre la IA en esa carpeta y pídele lo siguiente:

```text
Lee estrada.json y crea estrada.py en Python 3.8 o posterior. Usa solo la biblioteca estándar, sin acceso a internet. Incluye tres comandos.
minha: recibe --nasci, --nome, --trabalho, --mora "Nome:ano" (puede repetirse) y --saida. Calcula la edad de cada persona de 2027 a 2036 y guarda estrada.md y estrada.html. Cada parada muestra el tipo, el título, quién lo dijo, cuándo, la fuente, qué tener en cuenta, la señal, si ya cambió el plazo y la acción, con una casilla para marcar. En los años sin fecha, indica que nadie fijó una. El HTML debe ser un solo archivo, con CSS para imprimir en A4. Escapa todo el texto que ingrese el usuario.
conferir: enumera las paradas cuya fecha conferir_em ya pasó y que siguen sin marcar. Si se usa --marcar ID=aconteceu|atrasou|nao_aconteceu, exige --prova con una URL y guarda el resultado en marcas.json.
placar: muestra los aciertos por persona y cuenta solo las entradas PREVISÃO y META cuyo plazo ya venció. PLANO nunca cuenta.
Acepta --hoje AAAA-MM-DD para probar fechas futuras. Si el año no es válido, muestra cómo corregirlo y devuelve el código de salida 2. Incluye las pruebas.
```

O copia los archivos listos para usar:

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.py
curl -fsSL -o testes/test_estrada.py https://raw.githubusercontent.com/inematds/estrada-2036/main/testes/test_estrada.py
```

Este fragmento de `estrada.py` decide en qué año aparece la parada:

```python
novas = [p for p in dados["paradas"] if p.get("centro", p["de"]) == ano]
seguem = [p for p in dados["paradas"] if p["de"] <= ano <= p["ate"] and p not in novas]
```

Para verificar, ejecuta:

```bash
python3 estrada.py minha --nasci 1988 --nome Marina --trabalho contadora --mora "Davi:2015" --saida minha
```

→ Muestra `Em 2036, Marina faz 48 anos.` y crea los archivos `minha/estrada.html` y `minha/estrada.md`.

### Paso 4 — Revisar los plazos (⚙️)

```bash
python3 estrada.py conferir
python3 estrada.py --hoje 2028-01-01 conferir
```

El primer comando debe mostrar la próxima fecha (31/12/2027). El segundo debe listar las fechas que ya vencieron para el 1 de enero de 2028.

### Paso 5 — Pedir el plan (🧠)

```bash
curl -fsSLO https://raw.githubusercontent.com/inematds/estrada-2036/main/PROMPT.es.md
```

Reemplaza en el texto la dirección de `estrada.json` por la tuya. Para verificar, pega el texto en un chat con IA. La primera respuesta debe ser una sola pregunta.

### Paso 6 — Crear la página con el camino (🤖 o copiarla)

Lo más rápido es partir del kit completo, reemplazar `estrada.json` y volver a generar los datos de la página:

```bash
cd .. && git clone https://github.com/inematds/estrada-2036.git kit && cd kit
python3 gerar_dados_guia.py
python3 -m unittest discover -s testes
python3 -m http.server 8000
```

Las pruebas deben terminar con `OK`. En `http://localhost:8000/guia/`, escribe 1988 y toca 2030. Debe aparecer `Em 2030, você completa 42 anos.`

La página funciona sin `fetch` y sin guardar datos. Carga los datos desde un archivo `.js` y hace el cálculo en el navegador.

### Paso 7 — Publicar (🧠)

```bash
gh repo create SEU-USUARIO/minha-estrada --public --source . --push
```

Activa GitHub Pages en Settings → Pages. Para verificar, abre `https://SEU-USUARIO.github.io/minha-estrada/guia/es/` y comprueba que cargue la página.

## 5. Programación y seguimiento

No necesitas dejar nada encendido. Para recibir un recordatorio, programa una revisión mensual en `crontab -e`:

```text
0 9 1 * * cd /caminho/estrada-2036 && python3 estrada.py conferir >> conferir.log
```

El programa te indica cuántas fechas ya pasaron y aún te falta marcar.

## 6. Si algo sale mal

- `'…' não é um ano`: usa cuatro dígitos, como 1988.
- `Não entendi '…'` en `--mora`: escribe el nombre, dos puntos y el año. Pon todo entre comillas: `"Davi:2015"`.
- Falla la prueba `test_dados_do_guia_em_dia`: cambiaste `estrada.json` y te falta ejecutar `gerar_dados_guia.py`.
- `traducoes/en.json não tem os mesmos campos`: falta traducir una parada nueva.
- La hoja sale sin fotos: las imágenes están en `guia/assets/anos/`. Si solo tienes `estrada.py`, el programa funciona y genera la hoja sin fotos.

## 7. Próximos pasos

- Cambia el tema: conserva los campos y ajusta las fechas.
- Cuando venza un plazo, márcalo con una prueba y consulta el `placar`.
- Anota tus propias fechas (el fin del financiamiento, la graduación) junto a las previsiones.

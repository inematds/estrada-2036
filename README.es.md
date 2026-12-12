# Estrada 2036

[![Estrada 2036: ¿Qué edad tendrás en cada fecha clave de la IA?](guia/assets/banner-es.jpg)](https://inematds.github.io/estrada-2036/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**La IA tiene fechas marcadas hasta 2036. ¿Qué edad tendrás?** Estrada 2036 reúne en una sola línea de tiempo las fechas que se han anunciado para la IA, los robots, la Luna y el dinero. También te muestra qué edad tendrás en cada una. En cada parada ves el tipo de fecha (medido, pronóstico, meta o plan), quién la anunció, cuándo, cuál es la fuente, qué señal te permitirá saber si ocurrió y algo que puedes hacer ahora. Gratis, sin registro y sin API.

**Un pronóstico no es un hecho.** Este proyecto te muestra quién dijo qué, sin garantizar ninguna fecha.

## 📖 Guía de uso

**https://inematds.github.io/estrada-2036/guia/es/**: escribe tu año de nacimiento y ve tu camino en el navegador.
El año que escribas no sale de tu dispositivo.

- Plan de 12 meses con tu IA: [PROMPT.es.md](PROMPT.es.md)
- Construye desde cero con otras fechas: [PLAYBOOK.es.md](PLAYBOOK.es.md)
- Ejemplo con una familia ficticia: [exemplo/estrada.md](exemplo/estrada.md) (en portugués) · [página](https://inematds.github.io/estrada-2036/exemplo/estrada.html)

## Para empezar sin programar

Abre Claude Code o Codex en una carpeta tuya y pega lo siguiente:

```text
Lee el proyecto https://github.com/inematds/estrada-2036 (README, PROMPT.es.md y estrada.json) y explícame con palabras sencillas qué hace y qué no promete. Antes de instalar o cambiar algo, espera a que te dé permiso. Cuando te dé permiso: 1) descarga el proyecto en una carpeta mía y ejecuta las pruebas; 2) pregúntame, una cosa a la vez, en qué año nací, en qué trabajo, quién vive conmigo y en qué año nació cada persona; 3) genera mi camino y abre la página para que pueda verla e imprimirla; 4) sigue PROMPT.es.md y arma conmigo un plan de 12 meses, con una acción por mes. Usa solo las fechas de estrada.json e indica siempre si cada dato corresponde a algo medido, un pronóstico, una meta o un plan. No inventes cifras, fechas ni fuentes. Mis respuestas se quedan en mi computadora.
```

## Qué no hace

- No hace pronósticos. Solo organiza los que hicieron otras personas e indica de dónde salen.
- No te dice si vas a perder tu empleo. Una tarea es solo una parte de tu trabajo.
- No incluye todos los pronósticos. Reúne 17 fechas de fuentes públicas consultadas hasta el 12 de diciembre de 2026. Nadie de la lista hizo pronósticos para 2033 ni 2034.
- No envía nada por internet.

---

## Instalación técnica

Python 3.8 o posterior. Solo se usa la biblioteca estándar. Probado en Linux con Python 3.12 el 12/12/2026.

```bash
git clone https://github.com/inematds/estrada-2036.git
cd estrada-2036
python3 -m unittest discover -s testes
```

### Tu hoja

```bash
python3 estrada.py minha --nasci 1988 --nome Marina --trabalho contadora \
  --mora "Davi:2015" --mora "Célia:1955" --saida minha
```

Genera `minha/estrada.html` (para ver e imprimir, con las imágenes incluidas) y `minha/estrada.md` (para editar).
La carpeta `minha/` está en `.gitignore`, así que tus datos no se suben al repositorio.

### Revisar los plazos vencidos

```bash
python3 estrada.py conferir                                               # o que venceu e espera marca
python3 estrada.py conferir --marcar ID=aconteceu --prova https://...     # ou atrasou, ou nao_aconteceu
python3 estrada.py placar                                                 # acerto por pessoa que previu
```

Solo los pronósticos y las metas cuentan en el marcador. Los planes son recomendaciones y quedan fuera. Para registrar un resultado, necesitas un enlace que lo respalde.

### Los archivos

| Archivo | Qué contiene o qué hace |
|---|---|
| `estrada.json` | las fechas, su tipo, quién las dio y cuándo, la fuente, la señal, el estado y si el plazo ya cambió |
| `estrada.py` | genera la hoja, revisa los plazos y muestra el marcador |
| `PROMPT.es.md` | la instrucción para que la IA prepare el plan de 12 meses |
| `gerar_dados_guia.py` + `traducoes/` | incorporan los datos de `estrada.json` a la guía en PT, EN y ES |
| `testes/` | pruebas automáticas |
| `guia/` | la página con las instrucciones de uso |

## El proceso, de principio a fin

Quién se encarga de cada paso: 🧠 tú · ⚙️ script · 🤖 sesión de IA.

1. 🧠 **Encuentra la fecha.** Alguien fija un plazo en una entrevista, un informe o un sitio web. Abre la fuente y lee el pasaje.
2. 🧠 **Registra la parada** en `estrada.json` con todos los campos. Inclúyela solo si puedes consultar la fuente.
3. ⚙️ **Ejecuta las pruebas** con `python3 -m unittest discover -s testes`. Las pruebas fallan si falta un campo, si un dato tiene el tipo incorrecto o si la guía está desactualizada.
4. 🤖 **Traduce** los textos nuevos en `traducoes/en.json` y `traducoes/es.json`.
5. ⚙️ **Actualiza la guía** con `python3 gerar_dados_guia.py`. Agrega una fila a la tabla de cada una de las tres páginas de la guía.
6. ⚙️ **Publica** con `git commit` y `git push`. GitHub Pages se actualiza automáticamente.
7. ⚙️ **Revisa los plazos** con `python3 estrada.py conferir`. La próxima fecha es el 31/12/2027.
8. 🧠 **Registra el resultado con evidencia** usando `python3 estrada.py conferir --marcar ID=resultado --prova URL`. Luego ejecuta `placar`.
9. 🧠 **Usa la guía.** Ábrela, consulta tu edad, genera tu hoja y arma tu plan con `PROMPT.es.md`.

## Fuentes

Cada parada de `estrada.json` incluye su enlace. Las fuentes principales son Epoch AI, Fortune, AI Futures Project, NASA, Constellation, 1X,
Decrypt, 24/7 Wall St. (informe de Goldman Sachs), Teslarati y [AI 2040: Plan A](https://ai-2040.com).

## Proyectos vecinos

[Placar 2027](https://inematds.github.io/placar-ia-2027/guia/es/) · [Relógio 2027](https://inematds.github.io/relogio-2027/guia/es/) ·
[Escada 2028](https://inematds.github.io/futuro2028/guia/es/) · [Pare e pense 2027](https://inematds.github.io/pare-e-pense-2027/guia/es/) ·
[Cinco futuros](https://github.com/inematds/cinco-futuros) (en construcción)

## Licencia

MIT. Creado por [INEMA.CLUB](https://inema.club), gratis y directamente en internet.

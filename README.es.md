# Estrada 2036

[![Estrada 2036: ¿qué edad tendrás en cada fecha clave de la IA?](guia/assets/banner-es.jpg)](https://inematds.github.io/estrada-2036/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**La IA tiene fechas marcadas hasta 2036. ¿Qué edad tendrás?** Estrada 2036 reúne en una sola línea de tiempo las fechas anunciadas para la IA,
los robots, la Luna y el dinero. También te muestra qué edad tendrás en cada una. En cada parada verás el tipo de fecha (medido, previsión, meta o
plan), quién la dio, cuándo, la fuente, la señal para comprobar si ocurrió y algo que puedes hacer ahora. Gratis, sin registro y sin API.

**Una previsión no es un hecho.** Este proyecto muestra quién dijo qué, sin garantizar ninguna fecha.

## 📖 Guía de uso

**https://inematds.github.io/estrada-2036/guia/es/**: escribe el año en que naciste y mira tu camino en el navegador.
El año que escribas se queda en tu dispositivo.

**🎬 Video:** [¿Cuántos años tendrás en 2036? Cuatro fechas de la IA, de 2027 a 2036](https://www.youtube.com/watch?v=_TngrkXyg7Y) (45 segundos, en portugués)

**🎬 Video:** [¿1 millón de dólares por persona en 2035? ¿Tú entras en esa cuenta?](https://www.youtube.com/watch?v=T9HwioWdk6A) (43 segundos, en portugués)

- Plan de 12 meses con tu IA: [PROMPT.es.md](PROMPT.es.md)
- Construye desde cero con otras fechas: [PLAYBOOK.es.md](PLAYBOOK.es.md)
- Ejemplo con una familia ficticia: [exemplo/estrada.md](exemplo/estrada.md) (en portugués) · [página](https://inematds.github.io/estrada-2036/exemplo/estrada.html)

## Para empezar sin programar

Abre Claude Code o Codex en una carpeta tuya y pega esto:

```text
Lee el proyecto https://github.com/inematds/estrada-2036 (el README, el PROMPT.es.md y el estrada.json) y explícame en palabras sencillas qué hace y qué no promete. No instales ni cambies nada hasta que te dé permiso. Cuando te dé permiso: 1) descarga el proyecto en una carpeta mía y ejecuta las pruebas; 2) pregúntame, una cosa a la vez, en qué año nací, en qué trabajo y quién vive conmigo, con el año de nacimiento de cada persona; 3) genera mi camino y abre la página para que pueda verla e imprimirla; 4) sigue el PROMPT.es.md y arma conmigo un plan de 12 meses, con una acción por mes. Usa solo las fechas de estrada.json e indica siempre si cada dato es medido, una previsión, una meta o un plan. No inventes cifras, fechas ni fuentes. Mis respuestas se quedan en mi computadora.
```

## Qué no hace

- No hace previsiones. Solo organiza las que hicieron otras personas e indica la fuente.
- No te dice si tu empleo va a desaparecer. Una tarea no es lo mismo que un empleo.
- No reúne todas las previsiones. Incluye 17 fechas de fuentes públicas consultadas hasta el 12 de diciembre de 2026. Nadie de la lista señaló una fecha específica para 2033 o 2034.
- No envía nada por internet.

---

## Instalación técnica

Python 3.8 o posterior. Solo se usa la biblioteca estándar. Se probó en Linux con Python 3.12 el 12/12/2026.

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
La carpeta `minha/` está en `.gitignore`, así que tus datos quedan fuera del repositorio.

### Revisa los plazos vencidos

```bash
python3 estrada.py conferir                                               # o que venceu e espera marca
python3 estrada.py conferir --marcar ID=aconteceu --prova https://...     # ou atrasou, ou nao_aconteceu
python3 estrada.py placar                                                 # acerto por pessoa que previu
```

En el marcador solo cuentan las previsiones y las metas. Los planes son recomendaciones y quedan fuera. Para registrar un resultado, necesitas un enlace que sirva de prueba.

### Los archivos

| Archivo | Para qué sirve |
|---|---|
| `estrada.json` | guarda las fechas, el tipo, quién las anunció, cuándo, la fuente, la señal, el estado y si el plazo ya cambió |
| `estrada.py` | genera la hoja, revisa los plazos y muestra el marcador |
| `PROMPT.es.md` | contiene el pedido para que la IA prepare el plan de 12 meses |
| `gerar_dados_guia.py` + `traducoes/` | levam o `estrada.json` para o guia em PT, EN e ES |
| `testes/` | contiene las pruebas automáticas |
| `guia/` | contiene la guía de uso (el `index.html` de la raíz lleva a esa página) |

## El proceso, de principio a fin

Quién lo hace: 🧠 tú · ⚙️ script · 🤖 sesión de IA.

1. 🧠 **Encuentra la fecha.** Alguien fija un plazo en una entrevista, un informe o un sitio web. Abre la fuente y lee el fragmento.
2. 🧠 **Escribe la parada** en `estrada.json` y completa todos los campos. Solo puedes agregarla si abres la fuente.
3. ⚙️ **Ejecuta las pruebas**: `python3 -m unittest discover -s testes`. Las pruebas fallan si falta un campo, si un dato tiene el tipo incorrecto o si la guía está desactualizada.
4. 🤖 **Traduce** los textos nuevos en `traducoes/en.json` y `traducoes/es.json`.
5. ⚙️ **Actualiza la guía**: `python3 gerar_dados_guia.py`. Agrega la fila nueva a la tabla de cada una de las tres páginas de la guía.
6. ⚙️ **Publica**: `git commit` y `git push`. GitHub Pages se actualiza automáticamente.
7. ⚙️ **Revisa los plazos**: `python3 estrada.py conferir`. Próxima fecha: 31/12/2027.
8. 🧠 **Registra el resultado con una prueba**: `python3 estrada.py conferir --marcar ID=resultado --prova URL`, y luego `placar`.
9. 🧠 **Usa la guía.** Ábrela, consulta tu edad, genera tu hoja y arma tu plan con `PROMPT.es.md`.

## Fuentes

Cada parada de `estrada.json` incluye un enlace. Las fuentes principales son Epoch AI, Fortune, AI Futures Project, NASA, Constellation, 1X,
Decrypt, 24/7 Wall St. (informe de Goldman Sachs), Teslarati y [AI 2040: Plan A](https://ai-2040.com).

## Vecinos

[Placar 2027](https://inematds.github.io/placar-ia-2027/guia/es/) · [Relógio 2027](https://inematds.github.io/relogio-2027/guia/es/) ·
[Escada 2028](https://inematds.github.io/futuro2028/guia/es/) · [Pare e pense 2027](https://inematds.github.io/pare-e-pense-2027/guia/es/) ·
[Cinco futuros](https://github.com/inematds/cinco-futuros) (en construcción)

## Licencia

MIT. Creado por [INEMA.CLUB], gratis y directamente en Internet.

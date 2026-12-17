<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1102" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1102" width="120"></p>

# ARA 1102 — Diario de Sueño Saludable

**Un cuaderno nocturno azul petróleo para tu sueño: cada noche registrada, duración, regularidad y evolución a la vista, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1102/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1102 es un diario de sueño local y privado. Registras cada noche — fecha, hora de dormir, hora de despertar, calidad autoevaluada (1–5), síntomas y notas — y calcula la duración del sueño (cruzando la medianoche), la duración media y mediana, un índice de regularidad a partir de la variación de los horarios de dormir/despertar, la tendencia/evolución entre la primera y la segunda mitad del diario, las noches bajo tu meta personal, tu racha en la meta, la mejor/peor noche y un resumen de síntomas.

- Interfaz de cuaderno nocturno: línea de tiempo de noches en barras menta (ámbar bajo la meta), páginas clicables, etiquetas de síntomas
- Registra una noche nueva directamente en la página, o pega el JSON del diario y analiza localmente
- Gráfico de duración generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1102](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutarlo

Sin dependencias externas. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1102 demo
./bin/ara1102 diario exemplo/noites.json
./bin/ara1102 grafico assets/grafico.svg
./bin/ara1102 serve   # http://127.0.0.1:11020
make check
```

La CLI también acepta `--lang en|pt|es` y `--goal <horas>` (meta personal de sueño, predeterminada 8).

## Demo determinista

```text
ARA 1102 — Diario de Sueño Saludable (demo, 2026-12-17)
- 2026-12-03  00:40->06:20   5.67 h  q2! woke at night, morning headache
- 2026-12-10  23:30->07:00    7.5 h  q4!
- 2026-12-16  23:00->07:20   8.33 h  q5
14 noches · media 7.26 h · regularidad 77/100 · tendencia +76.4 min · 11 bajo la meta (8 h) · calidad media 3.86/5
síntomas: woke at night ×3, dry mouth ×2, snoring ×2, morning headache ×1
```

## Ejemplo de entrada

Ver [`exemplo/`](exemplo/): datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Cada registro tiene `date`, `bedtime`, `wake`, `quality` (1–5), `symptoms` (lista) y `notes`; `goal_hours` es opcional.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1102","porta":11020}` |
| GET | `/api/demo` | resumen determinista del diario demo |
| POST | `/api/diario` | analiza `{"entries":[...],"goal_hours":8}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tu diario nunca sale de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Este diario solo organiza lo que registras. No diagnostica trastornos del sueño y no sustituye a un profesional de la salud. Los síntomas registrados aquí son registros personales, no una evaluación clínica. Si los problemas de sueño persisten, los ronquidos son fuertes o la somnolencia diurna afecta tu vida, consulta a un médico.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).

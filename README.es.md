# ara1694 — Atlas de las Mujeres en la Ciencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Nombres que cambiaron la ciencia, mapeados con orgullo.

## Qué hace

Atlas de las Mujeres en la Ciencia: atlas de científicas por áreas y épocas: conteos por área, época y país, nota de diversidad y nacimientos más antiguo/reciente de tu colección. Trilingual interface (English default, Português, Español) with saved preference, dark premium UI (portrait lab cards, accent #4ade80), local-first on `127.0.0.1:16940`, standard library only (Python), zero dependencies.

## Salida real de la demostración

```bash
./bin/ara1694 demo
./bin/ara1694 analyze exemplo/exemplo.json
```

```json
{
  "agent": "ara1694",
  "count": 6,
  "score": 84,
  "fields": {
    "Physics": 2,
    "Mathematics": 2,
    "Chemistry": 1,
    "Medicine": 1
  },
  "countries": {
    "Poland": 1,
    "China": 2,
    "United States": 1,
    "United Kingdom": 1,
    "Iran": 1
  },
  "eras": {
    "1800s": 1,
    "1900-1949": 4,
    "1950+": 1
  },
  "earliest": {
    "name": "Marie Curie",
    "field": "Physics",
    "country": "Poland",
    "born": 1867,
    "era": "1800s"
  },
  "latest": {
    "name": "Maryam Mirzakhani",
    "field": "Mathematics",
    "country": "Iran",
    "born": 1977,
    "era": "1950+"
  },
  "span_years": 110,
  "items": [
    {
      "name": "Marie Curie",
      "field": "Physics",
      "country": "Poland",
      "born": 1867,
      "era": "1800s"
    },
    {
      "name": "Chien-Shiung Wu",
      "field": "Physics",
      "country": "China",
      "born": 1912,
      "era": "1900-1949"
    },
    {
      "name": "Katherine Johnson",
      "field": "Mathematics",
      "country": "United States",
      "born": 1918,
      "era": "1900-1949"
    },
    {
      "name": "Rosalind Franklin",
      "field": "Chemistry",
      "country": "United Kingdom",
      "born": 1920,
      "era": "1900-1949"
    },
    {
      "name": "Tu Youyou",
      "field": "Medicine",
      "country": "China",
      "born": 1930,
      "era": "1900-1949"
    },
    {
      "name": "Maryam Mirzakhani",
      "field": "Mathematics",
      "country": "Iran",
      "born": 1977,
      "era": "1950+"
    }
  ],
  "metrics": [
    {
      "label": "scientists",
      "value": 6
    },
    {
      "label": "fields",
      "value": 4
    },
    {
      "label": "countries",
      "value": 5
    },
    {
      "label": "span years",
      "value": 110
    },
    {
      "label": "score",

  … (full output via ./bin/ara1694 demo)
```

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

```bash
./bin/ara1694 serve   # http://127.0.0.1:16940
./bin/ara1694 --version
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1694","porta":16940}`
- `GET /api/demo` → demo input + result
- `POST /api/analyze` → JSON input (see `exemplo/exemplo.json`) → result JSON

## Pruebas

`make check` runs the test suite (including EN/PT/ES dictionary parity and README links), regenerates the chart and diffs it byte-for-byte, and runs demo + analyze on the example. Offline and deterministic.

## Privacidad

Binds only to `127.0.0.1:16940`. No external network, CDN, accounts or telemetry; your JSON never leaves your machine.

## Límites honestos

Herramienta local educativa/organizativa con datos ficticios deterministas (fecha de referencia 2026-12-18). No sustituye orientación profesional, de laboratorio, académica u oficial; verifica entradas y conclusiones de forma independiente. Sin red externa, cuentas ni telemetría.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).

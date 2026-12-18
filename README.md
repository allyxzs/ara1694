# ara1694 — Women in Science Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Names that changed science, mapped with pride.

## What it does

Women in Science Atlas: women scientists atlas across fields and eras: counts by field, era and country, diversity score and earliest/latest births in your collection. Trilingual interface (English default, Português, Español) with saved preference, dark premium UI (portrait lab cards, accent #4ade80), local-first on `127.0.0.1:16940`, standard library only (Python), zero dependencies.

## Real demo output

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

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

```bash
./bin/ara1694 serve   # http://127.0.0.1:16940
./bin/ara1694 --version
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1694","porta":16940}`
- `GET /api/demo` → demo input + result
- `POST /api/analyze` → JSON input (see `exemplo/exemplo.json`) → result JSON

## Tests

`make check` runs the test suite (including EN/PT/ES dictionary parity and README links), regenerates the chart and diffs it byte-for-byte, and runs demo + analyze on the example. Offline and deterministic.

## Privacy

Binds only to `127.0.0.1:16940`. No external network, CDN, accounts or telemetry; your JSON never leaves your machine.

## Honest limits

Local educational/organizational tool with deterministic demo data (reference date 2026-12-18). It does not replace professional, laboratory, academic or official guidance; verify inputs and conclusions independently. No external network, accounts or telemetry.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).

# ara1694 — Atlas das Mulheres na Ciência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Nomes que mudaram a ciência, mapeados com orgulho.

## O que faz

Atlas das Mulheres na Ciência: atlas de cientistas mulheres por áreas e épocas: contagens por área, época e país, nota de diversidade e nascimentos mais antigo/recente da sua coleção. Trilingual interface (English default, Português, Español) with saved preference, dark premium UI (portrait lab cards, accent #4ade80), local-first on `127.0.0.1:16940`, standard library only (Python), zero dependencies.

## Saída real da demonstração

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

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1694 serve   # http://127.0.0.1:16940
./bin/ara1694 --version
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1694","porta":16940}`
- `GET /api/demo` → demo input + result
- `POST /api/analyze` → JSON input (see `exemplo/exemplo.json`) → result JSON

## Testes

`make check` runs the test suite (including EN/PT/ES dictionary parity and README links), regenerates the chart and diffs it byte-for-byte, and runs demo + analyze on the example. Offline and deterministic.

## Privacidade

Binds only to `127.0.0.1:16940`. No external network, CDN, accounts or telemetry; your JSON never leaves your machine.

## Limites honestos

Ferramenta local educacional/organizacional com dados fictícios determinísticos (data de referência 2026-12-18). Não substitui orientação profissional, laboratorial, acadêmica ou oficial; confira entradas e conclusões de forma independente. Sem rede externa, contas ou telemetria.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).

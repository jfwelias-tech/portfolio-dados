# Project 02 | Human Development in Brazilian Municipalities — Python & Pandas

**Exploratory analysis of 5,565 municipalities (1991, 2000 and 2010), with a separate 2022 Census contextual indicator.**

[Interactive case study](https://jfwelias-tech.github.io/portfolio-dados/projects/idhm-brasil/index.html) · [Documentação em português](README.md) · [Python script](scripts/analyze_idhm.py)

> The 2022 figure in this project is **NOT municipal IDHM**. It is Brazil's **national illiteracy rate for people aged 15+**, charted separately for 2000, 2010 and 2022. We do not construct a fictional 2022 municipal IDHM series.

## 01. The Problem
### 1.1 Context and objective
How did municipal human development change from 1991 to 2010, across education, income and longevity? What do newly available 2022 Census findings tell us about a *different* social indicator, without conflating measures?

### 1.2 Data sources
- Historical municipal IDHM (1991, 2000, 2010): Atlas Brasil (UNDP/PNUD, Ipea and FJP), [official site](https://www.atlasbrasil.org.br/); [simplified project extract](data/idhm_municipios_1991_2000_2010.csv).
- National illiteracy (15+), 2000/2010/2022: Brazilian Census (IBGE), [2000 and 2010](https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/14122-asi-censo-2010-mais-da-metade-dos-emigrantes-brasileiros-sao-mulheres), [2022](https://educa.ibge.gov.br/jovens/conheca-o-brasil/populacao/22321-alfabetizacao.html); [versioned supplementary CSV](data/censo_analfabetismo_brasil_2000_2010_2022.csv).

## 02. The Approach
### 2.1 Methods and tools
Python and pandas validate and reshape the municipality-year panel, compute unweighted averages, index-point changes and rankings, and export JSON for the static HTML/CSS/JavaScript dashboard.

**AI transparency:** Codex (OpenAI/ChatGPT) supported code development and review. The project author is responsible for source selection, statistical interpretation, methodological decisions and validation.

### 2.2 Development and validation
From the repository root, using Python 3.10+:

```bash
python -m pip install -r projects/idhm-brasil/requirements.txt
python projects/idhm-brasil/scripts/analyze_idhm.py
python projects/idhm-brasil/scripts/validate_censo_contexto.py
python projects/idhm-brasil/scripts/test_analysis.py
python -m http.server 8000
```

Visit `http://localhost:8000/projects/idhm-brasil/`.

Validation covers the 16,695 municipality-year observations (5,565 × 3), no duplicate municipality-year keys, complete indicator values between 0 and 1, and the distinct provenance and units of the 2022 context data.

## 03. The Results
### 3.1 Analysis and visualization

| Measure | Result |
|---|---:|
| Municipalities | 5,565 |
| Municipal IDHM years | 1991, 2000, 2010 |
| Unweighted municipal mean IDHM, 1991 | 0.381 |
| Unweighted municipal mean IDHM, 2010 | 0.659 |
| Change in the municipal mean | +0.278 index points |
| Highest 2010 municipal IDHM | São Caetano do Sul (SP): 0.862 |
| Largest absolute 1991–2010 change | Bodó (RN): +0.493 |

**Independent national indicator (IBGE Census, illiteracy among people aged 15+):** 13.6% in 2000; 9.6% in 2010; 7.0% in 2022. This is a decline of 6.6 percentage points, **not** an IDHM change.

### 3.2 Findings and conclusions
- The unweighted municipal mean IDHM rose between 1991 and 2010; the education subindex posted the largest gain in index points.
- Brazil's national illiteracy rate declined through 2022; this does not establish what municipal IDHM would have been in that year.
- Unweighted municipal averages are not the official national IDHM. No causal effect of policies can be inferred from these descriptive comparisons.

**Limitations:** historical municipal geography is harmonized to 2010 boundaries. The 2022 observations use a *different geographical level* (Brazil) and *different metric* (percentage of people aged 15+). Genuine 2010–2022 municipal comparisons would require a new IBGE extract, territorial-key alignment and comparable municipal variables; none has been fabricated.

**Credits:** João Felipe. Public historical statistics by Atlas Brasil and IBGE. Codex used in code development and review; analytical responsibility remains with the author. Not affiliated with the source institutions.

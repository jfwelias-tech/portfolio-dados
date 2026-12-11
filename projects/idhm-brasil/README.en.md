# Project 02 | Human Development in Brazilian Municipalities — Python & Pandas

**Exploratory analysis of 5,565 Brazilian municipalities in 1991, 2000 and 2010.**

[Interactive study](https://jfwelias-tech.github.io/portfolio-dados/projects/idhm-brasil/index.html) · [Português](README.md) · [Python code](scripts/analyze_idhm.py)

## 01. The Problem

### 1.1 Context and objective
How did municipal human development change in Brazil between 1991 and 2010? What happened across the education, income and longevity dimensions?

### 1.2 Data source
The dataset comes from the [Atlas of Human Development in Brazil](https://www.atlasbrasil.org.br/) (UNDP/PNUD, Ipea and Fundação João Pinheiro), based on the 1991, 2000 and 2010 censuses. The project uses a [simplified CSV extract](data/idhm_municipios_1991_2000_2010.csv).

There are **16,695 observations**, representing **5,565 municipalities across three census years**.

## 02. The Approach

### 2.1 Tools and methods
- **Python and pandas:** data import, integrity checks, municipality-year reshaping, unweighted averages, absolute changes and rankings.
- **HTML, CSS and JavaScript:** interactive dashboard and filters.
- **Codex (OpenAI/ChatGPT):** assistance with code development and review. The author retains responsibility for data sources, methodology, interpretation and validation.

Historical municipality geography is harmonised to 2010 boundaries.

### 2.2 Development and validation
From the repository root with Python 3.10+:

```bash
python -m pip install -r projects/idhm-brasil/requirements.txt
python projects/idhm-brasil/scripts/analyze_idhm.py
python projects/idhm-brasil/scripts/test_analysis.py
python -m http.server 8000
```

Open `http://localhost:8000/projects/idhm-brasil/`. The script checks required columns, complete coverage, duplicate municipality-year keys, missing values, and index bounds of zero to one. It produces `data/idhm_dashboard.json`.

## 03. The Results

### 3.1 Analysis and visualisation

| Measure | Result |
|---|---:|
| Municipalities | 5,565 |
| Census years | 1991, 2000 and 2010 |
| Unweighted mean municipal IDHM (1991) | 0.381 |
| Unweighted mean municipal IDHM (2010) | 0.659 |
| Change in the mean | +0.278 index points |
| Highest 2010 municipal IDHM | São Caetano do Sul (SP), 0.862 |
| Largest absolute improvement (1991–2010) | Bodó (RN), +0.493 |

The interactive page includes component trends and rankings by state, year, indicator and order.

### 3.2 Findings and conclusions
The unweighted municipal mean IDHM increased between 1991 and 2010. Education had the largest increase in index points among the three dimensions.

**Limitations:** unweighted municipal averages do not represent the official national IDHM. Three census years do not form an annual time series, and descriptive comparisons do not establish causality. Geographical harmonisation requires caution when interpreting outliers.

**Credits:** João Felipe. Atlas Brasil data (UNDP/PNUD, Ipea and FJP). Codex assisted with programming; analytical responsibility remains with the author. No institutional affiliation with the data providers.

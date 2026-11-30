# Projeto 02 | IDHM nos Municípios Brasileiros — Python & Pandas

**Análise exploratória de 5.565 municípios (1991, 2000 e 2010), com contexto adicional do Censo 2022.**

[Ver estudo interativo](https://jfwelias-tech.github.io/portfolio-dados/projects/idhm-brasil/index.html) · [English documentation](README.en.md) · [Código Python](scripts/analyze_idhm.py)

> **Nota metodológica:** a série de **IDHM municipal** tem três anos (1991, 2000 e 2010). Os resultados de **2022** são de **outro indicador**, a taxa nacional de analfabetismo, e aparecem em um painel independente — **não existe um IDHM municipal de 2022 calculado neste projeto**.

## 01. O problema / The Problem

### 1.1 Contexto e objetivo
Como o desenvolvimento humano municipal evoluiu no Brasil entre 1991 e 2010? O que mudou nas dimensões de educação, renda e longevidade, e quais municípios se destacaram?

Para estabelecer uma ponte com o Censo 2022 sem criar uma série artificial de IDHM, acrescentamos uma segunda pergunta: **como evoluiu a taxa nacional de analfabetismo de pessoas com 15 anos ou mais em 2000, 2010 e 2022?** É um indicador distinto, analisado separadamente.

### 1.2 Fontes dos dados
- **IDHM municipal:** Atlas do Desenvolvimento Humano no Brasil — PNUD, Ipea e Fundação João Pinheiro. [Atlas Brasil](https://www.atlasbrasil.org.br/). Base simplificada do projeto: `data/idhm_municipios_1991_2000_2010.csv`.
- **Analfabetismo, Brasil (15+):** IBGE, Censos 2000, 2010 e 2022. [IBGE — 2000/2010](https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/14122-asi-censo-2010-mais-da-metade-dos-emigrantes-brasileiros-sao-mulheres) · [IBGE — 2022](https://educa.ibge.gov.br/jovens/conheca-o-brasil/populacao/22321-alfabetizacao.html). Dados consolidados e fonte por observação: [CSV complementar](data/censo_analfabetismo_brasil_2000_2010_2022.csv).

## 02. A solução e o processo / The Approach

### 2.1 Ferramentas e metodologia
- **Python e pandas:** leitura do CSV, checagem de integridade, reorganização município–ano, médias simples, diferenças e rankings.
- **HTML, CSS e JavaScript:** visualização interativa no GitHub Pages.
- **Codex (OpenAI/ChatGPT):** apoio na criação e revisão dos códigos. A seleção das fontes, as interpretações, as decisões metodológicas e a responsabilidade pelas validações permanecem com o autor.

A série histórica reúne **16.695 registros** (5.565 municípios × 3 anos), harmonizados segundo a malha municipal de 2010. Variáveis: `ANO`, `Codmun7`, `Codmun6`, `Municipio`, `UF_sigla`, `UF`, `IDHM`, `IDHM_E`, `IDHM_L`, `IDHM_R`.

O painel do IDHM é alimentado pelo arquivo `data/idhm_dashboard.json`, gerado a partir do CSV pelo script `scripts/analyze_idhm.py`. O painel do Censo 2022 usa apenas os dados nacionais publicados pelo IBGE, transcritos com referências no CSV complementar, sem imputar valores municipais.

### 2.2 Desenvolvimento e validação
Execute a partir da **raiz do repositório** (Python 3.10+):

```bash
python -m pip install -r projects/idhm-brasil/requirements.txt
python projects/idhm-brasil/scripts/analyze_idhm.py
python projects/idhm-brasil/scripts/validate_censo_contexto.py
python projects/idhm-brasil/scripts/test_analysis.py
python -m http.server 8000
```

Depois abra `http://localhost:8000/projects/idhm-brasil/`.

As verificações incluem existência das colunas, 5.565 municípios por ano, ausência de duplicidades `Codmun7 + ANO`, valores de IDHM entre 0 e 1 e integridade dos anos. A série do IBGE tem sua própria validação, exigindo indicador, escala nacional e valores de 2000/2010/2022. Nenhuma chamada externa é necessária para reproduzir os arquivos versionados.

## 03. Resultados e visualização / The Results

### 3.1 Análises e visualizações

| Indicador | Resultado |
|---|---:|
| Municípios analisados | 5.565 |
| Anos do IDHM municipal | 1991, 2000, 2010 |
| Média municipal simples do IDHM — 1991 | 0,381 |
| Média municipal simples do IDHM — 2010 | 0,659 |
| Variação da média municipal simples | +0,278 ponto de índice |
| Maior IDHM municipal em 2010 | São Caetano do Sul (SP), 0,862 |
| Maior variação absoluta 1991–2010 | Bodó (RN), +0,493 |

**Contexto complementar — taxa de analfabetismo no Brasil, população de 15 anos ou mais (IBGE):**

| Censo | Taxa nacional |
|---|---:|
| 2000 | 13,6% |
| 2010 | 9,6% |
| 2022 | 7,0% |

A taxa nacional caiu **6,6 pontos percentuais** entre 2000 e 2022. Esses percentuais **não** são IDHM e **não** substituem os dados municipais do Atlas.

### 3.2 Conclusões e descobertas
- A média simples do IDHM dos municípios aumentou de 1991 a 2010, e a dimensão educação teve o maior avanço em pontos de índice.
- A série nacional de analfabetismo também apresenta redução até 2022, mas **não permite concluir qual teria sido o IDHM municipal em 2022**.
- As médias por município **não são ponderadas por população** e não equivalem ao IDHM oficial do Brasil. As mudanças observadas são descritivas, não evidência causal.

**Limitações:** os dados do Atlas foram harmonizados à geografia de 2010; os valores de 2022 usam outra unidade de análise (Brasil) e outra métrica (% da população 15+); os três pontos no tempo não descrevem trajetórias anuais. Para comparar resultados **municipais de 2010 com 2022**, seria necessária uma nova extração territorial do IBGE, revisão das correspondências de códigos e escolha de indicadores comparáveis. Isso não foi simulado aqui.

## Arquivos principais

```text
projects/idhm-brasil/
├── index.html
├── dashboard.js
├── idhm-censo2022-v1.css
├── data/
│   ├── idhm_municipios_1991_2000_2010.csv
│   ├── idhm_dashboard.json
│   └── censo_analfabetismo_brasil_2000_2010_2022.csv
├── scripts/
│   ├── analyze_idhm.py
│   ├── validate_censo_contexto.py
│   └── test_analysis.py
├── README.md
└── README.en.md
```

**Créditos:** estudo de João Felipe com dados públicos do Atlas Brasil e do IBGE. Apoio do Codex no desenvolvimento do código; a responsabilidade pelo conteúdo analítico é do autor. Este projeto não é afiliado ao IBGE, ao PNUD, ao Ipea ou à FJP.

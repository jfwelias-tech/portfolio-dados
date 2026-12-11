# Projeto 02 | IDHM nos Municípios Brasileiros — Python & Pandas

**Análise exploratória de 5.565 municípios brasileiros nos anos de 1991, 2000 e 2010.**

[Estudo interativo](https://jfwelias-tech.github.io/portfolio-dados/projects/idhm-brasil/index.html) · [English](README.en.md) · [Código Python](scripts/analyze_idhm.py)

## 01. O problema / The Problem

### 1.1 Contexto e objetivo
Como o IDHM evoluiu nos municípios brasileiros entre 1991 e 2010? Como se comportaram as dimensões de educação, renda e longevidade?

### 1.2 Fonte dos dados
A base foi extraída do [Atlas do Desenvolvimento Humano no Brasil](https://www.atlasbrasil.org.br/) (PNUD, Ipea e Fundação João Pinheiro), com base nos Censos Demográficos de 1991, 2000 e 2010. O extrato simplificado deste projeto está em [data/idhm_municipios_1991_2000_2010.csv](data/idhm_municipios_1991_2000_2010.csv).

São **16.695 observações**, correspondentes a **5.565 municípios em três anos**. O painel inclui IDHM geral e suas dimensões (educação, renda e longevidade), além dos códigos dos municípios e UFs.

## 02. A solução e o processo / The Approach

### 2.1 Ferramentas e metodologia
- **Python e pandas:** importação, verificações de integridade, transformação da base município–ano, médias simples, variações e rankings.
- **HTML, CSS e JavaScript:** dashboard e filtros interativos.
- **Codex (OpenAI/ChatGPT):** apoio à elaboração e revisão de código. As decisões sobre fontes, metodologia, interpretação e validação são responsabilidade do autor.

A série histórica utiliza geografia municipal harmonizada ao quadro territorial de 2010.

### 2.2 Desenvolvimento e validação
Na raiz do repositório, com Python 3.10+:

```bash
python -m pip install -r projects/idhm-brasil/requirements.txt
python projects/idhm-brasil/scripts/analyze_idhm.py
python projects/idhm-brasil/scripts/test_analysis.py
python -m http.server 8000
```

Acesse `http://localhost:8000/projects/idhm-brasil/`. O script verifica as colunas obrigatórias, a cobertura dos municípios por ano, chaves duplicadas, campos ausentes e valores de índice entre 0 e 1, gerando `data/idhm_dashboard.json`.

## 03. Resultados e visualização / The Results

### 3.1 Análises e visualizações

| Indicador | Resultado |
|---|---:|
| Municípios | 5.565 |
| Anos da análise | 1991, 2000 e 2010 |
| Média simples do IDHM municipal (1991) | 0,381 |
| Média simples do IDHM municipal (2010) | 0,659 |
| Variação da média simples | +0,278 ponto de índice |
| Maior IDHM municipal em 2010 | São Caetano do Sul (SP), 0,862 |
| Maior aumento absoluto (1991–2010) | Bodó (RN), +0,493 |

O painel apresenta séries por dimensão e permite filtrar rankings por estado, ano, indicador e ordem.

### 3.2 Conclusões e descobertas
A média simples do IDHM dos municípios aumentou entre 1991 e 2010. Educação teve o maior crescimento em pontos de índice entre as dimensões avaliadas.

**Limitações:** médias simples dos municípios não equivalem ao IDHM oficial nacional, que possui metodologia própria. As observações são de apenas três anos censitários, não uma série anual; resultados descritivos não estabelecem causalidade. A harmonização territorial exige cautela ao interpretar valores extremos.

**Créditos:** João Felipe. Dados do Atlas Brasil (PNUD, Ipea e FJP); apoio do Codex no código. A responsabilidade analítica permanece com o autor, sem afiliação com as instituições.

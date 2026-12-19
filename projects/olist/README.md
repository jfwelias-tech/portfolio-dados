# Projeto 01 | Desafio Olist

**Status:** publicado · Power BI, Power Query e DAX. · [English](README.en.md)

[Estudo de caso no portfólio](https://jfwelias-tech.github.io/portfolio-dados/projects/olist/) · [Apresentação em PDF (PT)](../../downloads/Desafio_Olist_Resultados_PowerBI_PT.pdf) · [Presentation PDF (EN)](../../downloads/Olist_Challenge_PowerBI_Results_EN.pdf) · [Baixar o arquivo Power BI pelo site](https://jfwelias-tech.github.io/portfolio-dados/projects/olist/#results)

Estudo acadêmico independente, inspirado em uma simulação de consultoria da Harve Escola de Tecnologia. Não foi contratado pela Olist e não descreve sua operação atual.

**Resultado entregue:** painel Power BI de oito páginas, apresentações em português e inglês e arquivo PBIX para inspeção das medidas e do modelo.

## O desafio

Investigar o desempenho comercial, os meios de pagamento, a recorrência de clientes, os atrasos de entrega, a satisfação e as categorias de produtos em dados históricos públicos.

## Dados e método

Fonte: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), aproximadamente 100 mil pedidos de 2016 a 2018, em nove CSVs. Os dados originais não são redistribuídos aqui.

1. Importação e tratamento no Power Query, incluindo correção de números monetários com localidade en-US.
2. Revisão de chaves e granularidade, tabela calendário e medidas DAX.
3. Checagem de filtros, período, contagens distintas e agregações.
4. Construção de oito páginas e apresentação com cores suaves, hierarquia visual e casos relevantes em destaque.

## Principais achados e hipóteses

- A recompra corresponde a cerca de 3% dos clientes. A segmentação RFM ajuda a priorizar ações de retenção.
- No fim do período, o valor pago via crédito diminui e a participação do débito cresce. Propõe-se investigar aprovações e recusas do cartão nos três últimos meses; a base não prova uma falha do processador.
- Alguns estados combinam mais atrasos e avaliações menores. A associação não estabelece causalidade.
- Beleza e Saúde lidera em valor de vendas; Cama, Mesa e Banho em volume de itens.

Os PDFs estão disponíveis em português e inglês. A versão em inglês traduz os textos de apresentação, mantendo os prints originais do painel e o arquivo PBIX em português. Usei o ChatGPT como tutor para esclarecer dúvidas de Power BI e DAX; testei sugestões e conferi os resultados.

## Arquivo Power BI e integridade

O download do PBIX é montado no navegador a partir de sete partes armazenadas em `downloads/`, devido ao limite de tamanho por envio do conector de publicação. Tamanho final: 61.223.967 bytes; SHA-256: `f09b3d8c03b62ea81839d6f37219b4f1597a4de1307b9cfb239208a847acd370`.

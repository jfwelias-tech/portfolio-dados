# Project 01 | Olist Challenge

**Status:** published · Power BI, Power Query and DAX. · [Português](README.md)

[Portfolio case study](https://jfwelias-tech.github.io/portfolio-dados/projects/olist/) · [Presentation PDF (EN)](../../downloads/Olist_Challenge_PowerBI_Results_EN.pdf) · [Presentation PDF (PT)](../../downloads/Desafio_Olist_Resultados_PowerBI_PT.pdf) · [Download the Power BI file from the website](https://jfwelias-tech.github.io/portfolio-dados/projects/olist/#results)

This independent academic study was inspired by a simulated consulting assignment at Harve Escola de Tecnologia. It was not commissioned by Olist and does not describe its current operations.

**Deliverables:** an eight-page Power BI dashboard, English and Portuguese presentations, and a PBIX file for inspecting the measures and data model.

## The question

Investigate commercial performance, payment methods, repeat purchases, delivery delays, customer satisfaction and product categories using historical public data.

## Data and methods

Source: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), approximately 100,000 orders from 2016 to 2018 across nine CSV files. The original files are not redistributed here.

1. Imported and prepared data in Power Query, including monetary fields requiring the en-US locale.
2. Reviewed keys and grain, created a calendar table and DAX measures.
3. Checked filters, time periods, distinct counts and aggregations.
4. Built eight report pages with a clear visual hierarchy and highlighted findings.

## Findings and hypotheses

- About 3% of customers made a repeat purchase. RFM segmentation can help prioritize retention efforts.
- Near the end of the observed period, credit card payment value declined while debit card share rose. Investigating approval and rejection rates is a proposed next step; this dataset does not establish a payment processor failure.
- Some states combine more delivery delays with lower reviews. This association does not establish causality.
- Health and Beauty leads in sales value; Bed, Bath and Table leads in item volume.

The English PDF translates the presentation text but retains screenshots of the original Portuguese dashboard. The PBIX is also in Portuguese. I used ChatGPT as a tutor for Power BI and DAX questions, tested suggestions and checked the results.

## Power BI file integrity

The browser assembles the PBIX download from seven files in `downloads/` because the publishing connector limits each upload size. Final size: 61,223,967 bytes; SHA-256: `f09b3d8c03b62ea81839d6f37219b4f1597a4de1307b9cfb239208a847acd370`.

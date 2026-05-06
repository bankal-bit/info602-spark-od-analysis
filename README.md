# INFO 602 — Drug Overdose ED Visits Analysis (Virginia)

## Overview
Spark-based analysis of drug overdose emergency department visits in Virginia using the VDH PUD Overdose ED Visits by Year and Geography dataset from the Virginia Open Data Portal.

## Proposition
Drug overdose ED visit rates in Virginia vary significantly by geography and drug type, and have declined steadily since 2021.

## Files
- `analysis.py` — PySpark data cleaning and Spark SQL analysis
- `charts.py` — Matplotlib chart generation from aggregated results

## Key Findings
- Overall OD rates declined 36% from 2021 to 2026
- Opioids are the dominant drug type (~48% of all OD visits)
- Heroin rates dropped 92% since 2021
- Amherst and Lynchburg have the highest rates (~97 per 10,000 visits)

## Tools
- Apache Spark 4.1.1
- PySpark + Spark SQL
- Python 3.11, Matplotlib, Pandas

## Course
INFO 602 Big Data Analytics with Cloud Platforms — Dr. Etudo, Spring 2026

# Construction Operations: Quality & Safety Data Audit

## Project Overview

This project explores construction project management data to assess data quality and examine operational performance.

Using construction project forms and task records, the analysis investigates missing information, record identifiers, task priorities, overdue work, and workflow statuses. Python-based analysis and visualizations are used to identify potential data-quality issues and operational patterns.

## Objectives

- Assess the completeness and consistency of operational records.
- Identify missing values, repeated references, and potential data-quality issues.
- Analyze task status, priority, and overdue work across project groups.
- Investigate inconsistencies between recorded target dates and status-change dates.
- Develop visual reporting to communicate findings and support operational decision-making.

## Tools

- Python
- pandas
- Matplotlib
- Google Colab
- GitHub

## Key Findings

- **Overdue tasks:** 858 of 12,424 task records (6.9%) were flagged as overdue.
- **Overdue rates:** Quality had the highest overdue rate at 32.65%, followed by Design Team at 30.55%.
- **Missing priorities:** Approximately 81% of task records had no recorded priority.
- **Record identifiers:** Repeated reference values were identified, but combining project identifiers with reference values produced unique composite identifiers.
- **Date discrepancies:** 71.33% of overdue records had a recorded status-change date before their target date, highlighting a potential inconsistency requiring further investigation.

## Project Structure

- `data/` – Dataset information and source documentation.
- `notebooks/` – Data cleaning, quality checks, and analysis.
- `reports/` – Data quality findings, written analysis, and visualizations.
- `dashboard/` – Planned interactive dashboard.

## Data Source

Construction and Project Management Example Data, sourced from Kaggle.

[View the dataset on Kaggle](https://www.kaggle.com/datasets/claytonmiller/construction-and-project-management-example-data)

The analysis uses two CSV files containing project form records and project task records.

## Project Status

Initial data exploration, quality checks, analysis, and visualizations completed. Written reporting and repository documentation are in progress. An interactive dashboard is a potential future addition.

## Limitations

This is an exploratory analysis of publicly available sample data. The dataset contains historical records primarily from 2019–2020 and should not be interpreted as representative of the entire construction industry.

The meaning of certain

# Business Analytics Dashboard — Django Backend

## Tagline

A Django-based analytics API that processes uploaded CSV datasets with Pandas and NumPy and returns structured insights to an interactive business dashboard.

## 📌 Overview

This repository contains the **backend and data-processing layer** of the Business Analytics Dashboard Application.

The backend receives CSV files uploaded from the React frontend, processes the dataset using **Python, Pandas, and NumPy**, performs data-quality and statistical analysis, and returns the results as structured JSON.

The backend is designed as a reusable analytics service that separates **data processing** from the frontend presentation layer.

---

## ❗ Problem Statement

Business data is often stored and exchanged as CSV or spreadsheet files. Before useful analysis can be performed, users may need to manually inspect:

- Missing values
- Duplicate records
- Column data types
- Dataset structure
- Numerical statistics
- Overall data quality

This process can become repetitive and time-consuming when working with multiple datasets.

The backend addresses this problem by providing a reusable processing workflow that accepts a CSV file and automatically generates structured analytical results.

---

## 💡 Our Solution

The backend provides a Django API that accepts an uploaded CSV file and processes it through a dedicated analysis service.

The core workflow is:

```text
CSV Upload
    ↓
Django API
    ↓
Uploaded File
    ↓
Pandas DataFrame
    ↓
Pandas + NumPy Analysis
    ↓
Data Quality + Statistics
    ↓
JSON-Compatible Results
    ↓
React Dashboard
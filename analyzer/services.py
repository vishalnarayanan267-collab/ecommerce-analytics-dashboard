import pandas as pd
import numpy as np

# =========================
# Configuration
# =========================
MISSING_WEIGHT = 0.7
DUPLICATE_WEIGHT = 0.3


def analyze_csv(uploaded_file):

    # =========================
    # Read CSV
    # =========================
    df = pd.read_csv(uploaded_file)

    row_count = len(df)
    column_count = len(df.columns)

    summary = {}

    # =========================
    # Memory Usage
    # =========================
    summary["memory_usage"] = int(df.memory_usage(deep=True).sum())

    # =========================
    # Missing Values Report
    # =========================
    missing_report = []

    total_missing = 0

    for column in df.columns:

        missing_count = df[column].isnull().sum()
        total_missing += missing_count

        missing_percentage = (
            (missing_count / row_count) * 100
            if row_count > 0 else 0
        )

        missing_report.append({
            "column": column,
            "missing_count": int(missing_count),
            "missing_percentage": round(missing_percentage, 2)
        })

    summary["missing_report"] = missing_report

    # =========================
    # Data Type Report
    # =========================
    datatype_report = []

    for column in df.columns:

        datatype_report.append({
            "column": column,
            "datatype": str(df[column].dtype)
        })

    summary["datatype_report"] = datatype_report

    # =========================
    # Duplicate Report
    # =========================
    duplicate_count = int(df.duplicated().sum())

    duplicate_percentage = (
        (duplicate_count / row_count) * 100
        if row_count > 0 else 0
    )

    summary["duplicate_count"] = duplicate_count
    summary["duplicate_percentage"] = round(
        duplicate_percentage,
        2
    )

    # =========================
    # Data Quality Score
    # =========================
    total_cells = row_count * column_count

    missing_percentage = (
        (total_missing / total_cells) * 100
        if total_cells > 0 else 0
    )

    quality_score = 100 - (
        (missing_percentage * MISSING_WEIGHT) +
        (duplicate_percentage * DUPLICATE_WEIGHT)
    )

    quality_score = max(0, round(quality_score, 2))

    summary["quality_score"] = quality_score

    # =========================
    # Statistics Report
    # =========================
    statistics_report = []

    numeric_df = df.select_dtypes(include=["number"])

    for column in numeric_df.columns:

        statistics_report.append({

            "column": column,

            "mean": round(numeric_df[column].mean(), 2),

            "median": round(numeric_df[column].median(), 2),

            "min": int(numeric_df[column].min().item()),

            "max": int(numeric_df[column].max().item()),

            "std": round(numeric_df[column].std(), 2)

        })

    summary["statistics_report"] = statistics_report

    # =========================
    # Alerts
    # =========================
    alerts = []

    if duplicate_count > 0:
        alerts.append({
            "type": "warning",
            "message": f"{duplicate_count} duplicate rows detected."
        })

    if total_missing > 0:
        alerts.append({
            "type": "warning",
            "message": f"{total_missing} missing values detected."
        })

    if quality_score >= 90:
        health_status = "Excellent"
    elif quality_score >= 75:
        health_status = "Good"
    elif quality_score >= 50:
        health_status = "Needs Attention"
    else:
        health_status = "Poor"

    # =========================
    # Dashboard Contract
    # =========================
    dashboard_data = {  

        "metadata": {

            "file_name": uploaded_file.name,
            "row_count": row_count,
            "column_count": column_count,
            "memory_usage": summary["memory_usage"]

        },

        "upload": {

            "filename": uploaded_file.name,
            "filesize": int(uploaded_file.size)

        },

        "kpis": {

            "total_rows": row_count,
            "total_columns": column_count,
            "duplicate_rows": duplicate_count,
            "missing_columns": len([
                x for x in missing_report
                if x["missing_count"] > 0
            ]),
            "quality_score": quality_score,
            "memory_usage": summary["memory_usage"]

        },

        "quality": {

            "health_status": health_status,
            "score": quality_score,
            "missing_values": int(total_missing),
            "duplicate_rows": duplicate_count,
            "memory_usage": summary["memory_usage"]

        },

        "statistics": statistics_report,

        "tables": {

            "missing": missing_report,
            "datatypes": datatype_report,
            "statistics": statistics_report

        },

        "charts": {

            "monthly_sales": [],
            "inventory_distribution": [],
            "regional_sales": [],
            "payment_collection": [],
            "top_products": [],
            "low_stock_trend": []

        },

        "alerts": alerts,

        "preview": df.head().astype(object).where(pd.notnull(df.head()), None).to_dict(orient="records"),

        "ai": {

            "enabled": False,
            "suggestions": []

        }
    }
    
            # =========================
    # Convert NumPy types to Python types
    # =========================
    def convert_numpy(obj):
        if isinstance(obj, dict):
            return {k: convert_numpy(v) for k, v in obj.items()}

        elif isinstance(obj, list):
            return [convert_numpy(i) for i in obj]

        elif isinstance(obj, np.integer):
            return int(obj)

        elif isinstance(obj, np.floating):
            return float(obj)

        elif isinstance(obj, np.ndarray):
            return obj.tolist()

        return obj

    dashboard_data = convert_numpy(dashboard_data)

    return dashboard_data

    
import pandas as pd
from io import BytesIO

def validate_csv_columns(df: pd.DataFrame):
    required = {"name", "email", "age"}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing columns: {required - set(df.columns)}")

def generate_export(df: pd.DataFrame, format: str) -> BytesIO:
    buffer = BytesIO()
    if format == "csv":
        df.to_csv(buffer, index=False)
    elif format in ["xls", "xlsx"]:
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df.to_excel(writer, index=False)
    else:
        raise ValueError("Invalid format")
    buffer.seek(0)
    return buffer

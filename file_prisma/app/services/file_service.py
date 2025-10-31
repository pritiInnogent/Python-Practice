import pandas as pd
from io import BytesIO
from fastapi import HTTPException
from app.db.db import db

async def process_csv(file):
    df = pd.read_csv(file.file)
    if df.empty:
        raise HTTPException(status_code=400, detail="CSV file is empty")

    for _, row in df.iterrows():
        await db.filerecord.create(
            data={
                "name": str(row["name"]),
                "email": str(row["email"]),
                "age": int(row["age"]),
            }
        )
    return "CSV uploaded and data saved successfully"


async def add_manual_record(data: dict):
    record = await db.filerecord.create(data=data)
    return record


async def download_records(format: str):
    records = await db.filerecord.find_many()
    if not records:
        raise HTTPException(status_code=404, detail="No data found")

    df = pd.DataFrame(records)

    buffer = BytesIO()
    if format == "csv":
        df.to_csv(buffer, index=False)
        buffer.seek(0)
        return buffer, "text/csv", "records.csv"
    else:
        df.to_excel(buffer, index=False, engine="openpyxl")
        buffer.seek(0)
        return buffer, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "records.xlsx"
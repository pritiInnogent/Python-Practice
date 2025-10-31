from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from app.utils.db import prisma
from app.schemas.data_schemas import RecordCreate
from app.utils.file_utils import validate_csv_columns, generate_export
import pandas as pd
from fastapi.responses import StreamingResponse

router = APIRouter(prefix="/data", tags=["Data Operations"])

@router.post("/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    try:
        df = pd.read_csv(file.file)
        validate_csv_columns(df)
        records = df.to_dict(orient="records")
        for r in records:
            await prisma.record.create(data=r)
        return {"message": f"{len(records)} records inserted"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/add")
async def add_record(data: RecordCreate):
    rec = await prisma.record.create(data=data.dict())
    return rec

@router.get("/download")
async def download_data(format: str = "csv", limit: int = Query(None, gt=0)):
    records = await prisma.record.find_many(take=limit)
    if not records:
        raise HTTPException(status_code=404, detail="No data found")
    df = pd.DataFrame([r.dict() for r in records])
    buffer = generate_export(df, format)
    media_type = (
        "text/csv" if format == "csv" else
        "application/vnd.ms-excel" if format == "xls" else
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    return StreamingResponse(buffer, media_type=media_type,
                             headers={"Content-Disposition": f"attachment; filename=data.{format}"})

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import shutil
import os

from app.ocr_engine import extract_text
from app.utils import (
    generate_unique_filename,
    validate_image_extension,
    create_upload_folder
)
from app.schemas import OCRResponse

app = FastAPI(title="OCR Text Extraction API")

UPLOAD_FOLDER = "uploads"

create_upload_folder(UPLOAD_FOLDER)


@app.get("/")
def home():
    return {
        "message": "OCR API Running"
    }


@app.post(
    "/extract-text",
    response_model=OCRResponse
)
async def extract_text_api(file: UploadFile = File(...)):

    if not validate_image_extension(file.filename):
        raise HTTPException(
            status_code=400,
            detail="Invalid image format"
        )

    unique_filename = generate_unique_filename(file.filename)

    file_path = os.path.join(
        UPLOAD_FOLDER,
        unique_filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text(file_path)

    return OCRResponse(
        filename=unique_filename,
        extracted_text=extracted_text
    )
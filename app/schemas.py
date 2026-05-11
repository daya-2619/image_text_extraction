from pydantic import BaseModel
from typing import Optional


class OCRResponse(BaseModel):
    filename: str
    extracted_text: str


class ErrorResponse(BaseModel):
    error: str


class HealthResponse(BaseModel):
    status: str
    message: str


class OCRWordData(BaseModel):
    word: str
    confidence: Optional[float]
from fastapi import APIRouter, UploadFile, File
from app.services.ocr_services import extract_text

router = APIRouter(prefix="/ocr", tags=["OCR"])

@router.post("/upload")
async def upload_invoice(file: UploadFile = File(...)):
    try:
        contents = await file.read()

        if not contents:
            return {"error": "Empty file uploaded"}
        
        text = extract_text(contents, file.filename)

        return {
            "filename": file.filename,
            "extracted_text": text
        }
    
    except Exception as e:
        return {"error": str(e)}
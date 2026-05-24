from fastapi import FastAPI, UploadFile, File
from ..services.ocr_service import extract_text_from_image
from ..services.pdf_service import extract_text_from_pdf
from ..services.llm_service import analyze_medical_report
import os
import gc
import shutil
from fastapi import APIRouter

router = APIRouter(prefix="/api")

UPLOAD_DIR ="uploads"
os.makedirs(UPLOAD_DIR,exist_ok=True)

@router.post("/analyze")
async def analyze_report(file:UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR,file.filename)
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)

        #determine file type
        file_ext = os.path.splitext(file.filename)[1].lower()

        text = ""

        if file_ext == ".pdf":
            text = extract_text_from_pdf(file_path)
        else:
            text = extract_text_from_image(file_path)

        #Analyze with LLM
        analysis = analyze_medical_report(text,file_path)

        gc.collect()

        #Clean up
        os.remove(file_path)

        return {"analysis":analysis}    
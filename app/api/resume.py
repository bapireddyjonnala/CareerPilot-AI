from app.services.ats_scorer import calculate_ats_score
from fastapi import APIRouter, UploadFile, File
from app.services.pdf_parser import extract_text_from_pdf
from app.services.skill_extractor import extract_skills
import os

router = APIRouter()

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    text = extract_text_from_pdf(file_path)

    skills = extract_skills(text)
    ats_result = calculate_ats_score(text, skills)

    return {
    "filename": file.filename,
    "characters": len(text),
    "skills": skills,
    "ats_analysis": ats_result,
    "resume_text": text[:500]
}
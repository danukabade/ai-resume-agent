from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import logging
from dotenv import load_dotenv
from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from ats_score import calculate_ats_score
from ai_agent import generate_suggestions
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
load_dotenv()

app = FastAPI()
# app.mount("/static", StaticFiles(directory="../frontend/dist"), name="static")  # Disabled for Docker
# @app.get("/favicon.ico")
# async def favicon():
#     return FileResponse("frontend/public/favicon.ico")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {"message": "AI Resume Analyzer API Running"}


@app.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...), job_description: str = Form(...)):
    try:
        if not job_description or job_description.strip() == "":
            raise HTTPException(status_code=400, detail="Job description is required")
        
        # Browsers can sometimes send a path-like filename; keep only the basename.
        filename = os.path.basename(file.filename) if file.filename else "uploaded_resume.pdf"
        file_path = os.path.join(UPLOAD_FOLDER, filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        resume_text = extract_text_from_pdf(file_path)
        skills = extract_skills(resume_text)
        ats_score, matched_skills, missing_skills = calculate_ats_score(
            skills, job_description
        )

        # Only ONE call, inside try/except
        try:
            suggestions = generate_suggestions(resume_text, missing_skills)
        except Exception as e:
            logger.error(f"AI suggestions error: {e}")
            suggestions = "Error generating suggestions"

        return {
            "filename": filename,
            "skills": skills,
            "ats_score": ats_score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "suggestions": suggestions,
        }
    except Exception as e:
        # Swagger will show this JSON instead of appearing to "hang".
        logger.error(f"Upload error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

from fastapi import FastAPI

from app.api.resume import router as resume_router
from app.api.job_match import router as job_router

app = FastAPI(
    title="CareerPilot AI"
)

app.include_router(resume_router)
app.include_router(job_router)

@app.get("/")
def home():
    return {
        "message": "CareerPilot AI Backend Running Successfully"
    }
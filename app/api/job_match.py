from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class JobMatchRequest(BaseModel):
    resume_text: str
    job_description: str

@router.post("/job-match")
async def job_match(data: JobMatchRequest):

    resume_words = set(data.resume_text.lower().split())
    jd_words = set(data.job_description.lower().split())

    common_words = resume_words.intersection(jd_words)

    score = int(
        (len(common_words) / max(len(jd_words), 1))
        * 100
    )

    return {
        "match_score": score,
        "matched_keywords": list(common_words)
    }
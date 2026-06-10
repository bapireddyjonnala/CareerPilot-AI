import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-1.5-flash")


async def analyze_resume_with_gemini(
    resume_text: str,
    job_description: str
):

    prompt = f"""
You are an Expert ATS (Applicant Tracking System) Analyst.

Analyze the resume against the job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Return in this format:

Match Score:
Missing Skills:
Strengths:
Weaknesses:
Recruiter Decision:
"""

    response = model.generate_content(prompt)

    return response.text
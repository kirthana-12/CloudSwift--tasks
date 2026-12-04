import json
from enum import Enum
from pathlib import Path
import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

client = genai.Client()  # reads GEMINI_API_KEY from environment
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

class Domain(str, Enum):
    BACKEND = "Backend"
    FRONTEND = "Frontend"
    AI_ML = "AI/ML"
    CLOUD_DEVOPS = "Cloud/DevOps"
    OTHER = "Other"

class CandidateProfile(BaseModel):
    name: str = Field(description="Candidate's full name")
    email: str = Field(description="Candidate's email address")
    skills: list[str] = Field(description="List of candidate skills")
    experience_years: float = Field(description="Total work experience in years")
    primary_domain: Domain = Field(description="Candidate's primary technical domain")

SYSTEM_PROMPT = """
You are an expert AI resume parser.
Extract candidate details from the resume.

Rules:
1. Extract the candidate's full name.
2. Extract the email address.
3. Extract technical skills as a list.
4. Extract total experience in years (convert months to fractions of a year).
5. Identify the primary technical domain.
6. Choose only from the provided Enum values.
7. If the domain is unclear, select Other.
8. Do not invent missing information.
"""

def extract_candidate_profile(resume_text: str) -> CandidateProfile:
    response = client.models.generate_content(
        model=MODEL,
        contents=resume_text,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=CandidateProfile,
        ),
    )

    if response.parsed is not None:
        return response.parsed
    return CandidateProfile.model_validate_json(response.text)

sample_resumes = [
    
    """
    Rahul Sharma
    Email: rahul@gmail.com

    Skills: Python, Django, PostgreSQL, REST API
    Experience: 2 years
    Domain: Backend Development
    """,

    """
    NAME - Priya R
    contact : priya.r@gmail.com

    technical things i know:
    React, HTML, CSS, JavaScript,
    Tailwind, TypeScript

    worked as a frontend developer
    for around 1.5 yrs.
    """,


    """
    Candidate: Arjun Kumar
    Mail ID: arjun.kumar@gmail.com

    PROFESSIONAL SUMMARY:
    AI enthusiast with 3 years of experience
    in developing machine learning applications.

    Technical Skills:
    Python, Machine Learning, TensorFlow,
    Pandas, NumPy, Deep Learning
    """,

    
    """
    meera nair || meera.nair@outlook.com || +91 98xxxxxx12
    ~~ DevOps / cloud ~~
    Jan 2022 - Jun 2022  intern @ StartupX (docker, jenkins)
    Jul 2022 - present   Cloud Engineer @ TechCorp
    -> AWS, Terraform, Kubernetes, CI/CD, linux
    """,
]

if __name__ == "__main__":
    results = []

    for i, resume in enumerate(sample_resumes, start=1):
        print("\n" + "=" * 60)
        print(f"RESUME {i} - EXTRACTED CANDIDATE PROFILE")
        print("=" * 60)
        try:
            profile = extract_candidate_profile(resume)
            print(profile.model_dump_json(indent=4))
            results.append(profile.model_dump(mode="json"))
        except Exception as error:
            print(f"Error processing resume {i}: {error}")

    print("\n" + "=" * 60)
    print("ALL RESULTS (JSON)")
    print("=" * 60)
    print(json.dumps(results, indent=4))
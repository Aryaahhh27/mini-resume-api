from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import List
from uuid import uuid4

app = FastAPI()

# In-memory storage
resumes = []

# Resume Model (Validation)
class Resume(BaseModel):
    name: str
    email: EmailStr
    phone: str
    skills: List[str]
    experience: int  # years


# Health Check Endpoint
@app.get("/health")
def health_check():
    return {"status": "API is running"}

# Add Resume
@app.post("/resume")
def add_resume(resume: Resume):
    resume_id = str(uuid4())

    resume_data = resume.dict()
    resume_data["id"] = resume_id

    resumes.append(resume_data)

    return {
        "message": "Resume added successfully",
        "resume_id": resume_id
    }

# Get All Resumes
@app.get("/resumes")
def get_resumes():
    return {"total": len(resumes), "data": resumes}

# Get Resume by ID
@app.get("/resume/{resume_id}")
def get_resume(resume_id: str):
    for resume in resumes:
        if resume["id"] == resume_id:
            return resume
    raise HTTPException(status_code=404, detail="Resume not found")
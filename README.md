# Mini Resume Collector API

This project is a REST API built using FastAPI that collects and manages candidate resume details.

---

## Python Version
Python 3.10+

---

## Installation Steps

1. Clone the repository

2. Create virtual environment
python -m venv venv

3. Activate virtual environment (Windows)
venv\Scripts\activate

4. Install dependencies
pip install -r requirements.txt

---

## Run the Application

uvicorn main:app --reload

Server will run at:
http://127.0.0.1:8000

API Documentation:
http://127.0.0.1:8000/docs

---

## API Endpoints

GET /health  
Check whether API is running

POST /resume  
Add candidate resume

GET /resumes  
Retrieve all resumes

GET /resume/{resume_id}  
Retrieve a specific resume by ID

---

## Example Request

POST /resume

{
"name":"Arya Krishna",
"email":"arya@gmail.com",
"phone":"9876543210",
"skills":["Python","HTML","CSS"],
"experience":1
}

---

## Technologies Used
- FastAPI
- Python
- Uvicorn
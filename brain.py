from fastapi import FastAPI, UploadFile, File, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai
import PyPDF2
import io
import json
from typing import List, Dict, Any

# 1. Start the Brain
app = FastAPI()

# 2. Allow the UI to talk to the Brain safely
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Connect to Google's AI (YOUR KEY GOES HERE)
genai.configure(api_key="AIzaSyDeqeaJLHIDXPNlxcgFbcrHbxW_wottPnw")
model = genai.GenerativeModel('gemini-2.5-flash')

# 4. The Resume Reader
@app.post("/api/parse-resume")
async def parse_resume(file: UploadFile = File(...)):
    try:
        # Read the PDF text
        contents = await file.read()
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(contents))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()

        # Ask the AI to extract skills
        prompt = f"""
        Extract the following from this resume: Candidate Name, top 5 technical skills, and a 1-sentence summary.
        Return ONLY a raw JSON object. Do not use formatting like ```json.
        Resume: {text}
        """
        
        response = model.generate_content(prompt)
        return {"status": "success", "data": json.loads(response.text.strip())}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}
    
# --- New Code for Phase 2 ---

class InterviewRequest(BaseModel):
    resume_data: Dict[str, Any]
    history: List[Dict[str, str]]

@app.post("/api/generate-question")
async def generate_question(req: InterviewRequest):
    try:
        # Create a prompt for Gemini
        prompt = f"""
        You are an expert technical interviewer. 
        The candidate's resume data is: {json.dumps(req.resume_data)}
        
        This is the conversation history so far:
        {json.dumps(req.history)}
        
        Based on their resume and the conversation so far, ask ONE challenging technical interview question. 
        If this is the first question, ask about one of their core skills. 
        If there is history, ask a logical follow-up question or pivot to a new skill.
        
        Return ONLY a raw JSON object with a single key "question". Do not use markdown formatting like ```json.
        """
        
        response = model.generate_content(prompt)
        ai_data = json.loads(response.text.strip())
        
        return {"status": "success", "data": ai_data}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}
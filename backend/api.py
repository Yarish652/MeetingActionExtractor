from fastapi import FastAPI
from pydantic import BaseModel
from extractor import extract_meeting_data
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MeetingNotes(BaseModel):
    notes: str

@app.get("/")
def root():
    return {"message": "Hello, World!"}

@app.post("/extract_meeting_data")
def extract_meeting_data_endpoint(request: MeetingNotes):
    result = extract_meeting_data(request.notes)
    return result


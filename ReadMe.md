Meeting Action Extractor

A small AI-powered application that converts unstructured meeting notes
into a structured summary, decisions, and actionable tasks.

This project was built as a fundamentals exercise for learning how an
LLM-powered application works end to end, rather than as a
production-ready or recruiter-focused application.

Features

Paste raw meeting notes into the frontend.

Send notes to a FastAPI backend.

Generate a structured response using an LLM through OpenRouter.

Extract:

Meeting summary

Key decisions

Action items

Action-item owner

Deadline

Display structured results in the React frontend.

Basic loading state and input validation.

Parse structured JSON returned by the model.

Architecture

React + TypeScript
|
| POST /extract_meeting_data
v
FastAPI
|
v
extractor.py
|
+-- Build prompt
|
+-- Call OpenRouter
|
+-- Parse JSON
|
v
OpenRouter LLM
|
v
Structured JSON
|
v
FastAPI
|
v
React frontend

Tech Stack

Frontend

React

TypeScript

Vite

CSS

Backend

Python

FastAPI

Pydantic

Uvicorn

AI

OpenRouter API

OpenAI-compatible Python SDK

A general-purpose LLM model

Project Structure

meetingExtractor/
|
+-- backend/
| +-- api.py
| +-- config.py
| +-- extractor.py
| +-- main.py
|
+-- frontend/
+-- src/
| +-- App.tsx
| +-- App.css
|
+-- package.json
+-- vite.config.ts

Backend

The backend exposes one main endpoint:

POST /extract_meeting_data

Request

{
"notes": "John will prepare the project plan by Friday. Sarah will review the budget."
}

Response

{
"summary": "The team discussed the project plan and budget.",
"decisions": [],
"action_items": [
{
"owner": "John",
"task": "Prepare the project plan",
"deadline": "Friday"
},
{
"owner": "Sarah",
"task": "Review the budget",
"deadline": ""
}
]
}

Configuration

The backend reads OpenRouter settings from `backend/.env` through
`backend/config.py`.

Put your local secret there:

```env
OPEN_ROUTER_API_KEY=your-api-key
```

The backend `.gitignore` keeps that file out of GitHub, so the key stays
local.

Typical non-secret settings live in `backend/config.py`:

MODEL_NAME = "openai/gpt-oss-20b:free"
BASE_URL = "https://openrouter.ai/api/v1"
MAX_TOKENS = 400
TEMPERATURE = 0.2

Running the Project

1. Start the backend

Navigate to the backend directory:

cd backend

Start FastAPI:

uvicorn api:app --reload

The API will be available at:

http://127.0.0.1:8000

FastAPI's interactive documentation is available at:

http://127.0.0.1:8000/docs

2. Start the frontend

Open another terminal:

cd frontend

Install dependencies:

npm install

Start Vite:

npm run dev

The frontend will normally be available at:

http://localhost:5173

How It Works

1. User enters meeting notes

The React application stores the meeting notes using React state.

2. Frontend sends the notes

When the user clicks Extract Meeting Data, the frontend sends the
notes as JSON to:

POST /extract_meeting_data

3. FastAPI receives the request

Pydantic validates the request body:

class MeetingNotes(BaseModel):
notes: str

The notes are then passed to the extraction function.

4. Prompt construction

The extractor builds a prompt instructing the model to return structured
JSON containing:

summary
decisions
action_items

Each action item contains:

owner
task
deadline

5. LLM request

The backend sends the prompt to OpenRouter using an OpenAI-compatible
client.

6. JSON parsing

The model response is parsed using Python's json.loads().

This converts the model's JSON string into a Python dictionary.

7. FastAPI returns the result

FastAPI sends the structured data back to the browser.

8. React renders the result

The frontend maps through the returned arrays and displays:

Summary

Decisions

Action items

Example

Input

The team discussed the new website launch.

John will prepare the deployment plan by Friday.
Sarah will review the marketing budget by Wednesday.
Akash will test authentication before the next meeting.

The team decided to postpone the mobile app release.
The new website launch was approved.

Output

{
"summary": "Team discussed the new website launch, approved it, decided to postpone the mobile app release, and assigned action items for deployment planning, marketing budget review, and authentication testing.",
"decisions": [
"Postpone mobile app release",
"Approve new website launch"
],
"action_items": [
{
"owner": "John",
"task": "Prepare deployment plan",
"deadline": "Friday"
},
{
"owner": "Sarah",
"task": "Review marketing budget",
"deadline": "Wednesday"
},
{
"owner": "Akash",
"task": "Test authentication before next meeting",
"deadline": "next meeting"
}
]
}

Learning Objectives

The primary purpose of this project was to understand the fundamentals
of an LLM application.

The project covers:

Making an API request to an LLM.

Building prompts programmatically.

Using an OpenAI-compatible SDK.

Handling structured model output.

Parsing JSON returned by an LLM.

Creating a FastAPI endpoint.

Defining request schemas with Pydantic.

Connecting a React frontend to a Python backend.

Sending JSON between frontend and backend.

Rendering API responses in React.

Understanding CORS.

Separating API logic from LLM/application logic.

Testing an LLM-backed endpoint locally.

Limitations

This is intentionally a simple project.

It does not currently include:

Authentication

Database storage

User accounts

Meeting history

Persistent action items

Background processing

Streaming responses

Production-grade error handling

Advanced JSON/schema validation

Automatic deadline normalization

Authentication or authorization

Deployment configuration

These features were intentionally left out because the goal was to
understand the basic LLM application pipeline rather than build a
production meeting-management platform.

Development Notes

During development, the project also demonstrated several practical
issues that commonly occur when working with LLM APIs:

API credit limits can prevent requests even when the code is
correct.

Free model availability can change.

A safety/moderation model can return a non-JSON response when it is
used as the extraction model, causing json.loads() to fail.

An invalid OpenRouter model ID produces a 400 BadRequestError.

An LLM may return malformed or unexpected output, so production
systems need stronger structured-output validation.

FastAPI's development server reload can occasionally produce
temporary Windows multiprocessing/reload messages while files are
changing.

These issues are useful parts of the learning process because the
application is not simply an API call. The surrounding system also has
to handle model selection, response validation, errors, and changing
provider behavior.

Current Status

Functional MVP complete.

The complete local pipeline has been implemented:

Meeting notes
|
v
React frontend
|
v
FastAPI endpoint
|
v
Prompt construction
|
v
OpenRouter
|
v
LLM
|
v
Structured JSON
|
v
Python JSON parsing
|
v
FastAPI response
|
v
React UI

The project successfully accepts meeting notes from the frontend and
displays the generated summary, decisions, and action items.

Why This Project Exists

This project is deliberately small.

The objective is not to demonstrate a complicated AI architecture. The
objective is to understand what happens between a user's text and a
useful LLM-powered application:

Input
-> Prompt
-> Model API
-> Model response
-> JSON parsing
-> Backend
-> Frontend
-> User

Understanding this basic pipeline provides a foundation for more
advanced AI engineering concepts later.

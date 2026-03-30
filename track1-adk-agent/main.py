import os
import uuid
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agent import health_qa_agent

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="MediQuery AI - Track 1")

# Initialize ADK components
session_service = InMemorySessionService()
runner = Runner(
    agent=health_qa_agent,
    app_name="mediquery_ai_track1",
    session_service=session_service
)

# Define request model
class QuestionRequest(BaseModel):
    question: str

# Define response model
class QuestionResponse(BaseModel):
    answer: str
    status: str

# Health Q&A endpoint
@app.post("/query")
async def query_agent(query: QuestionRequest)-> QuestionResponse:
    """
    Accepts a health question and returns an answer from the health Q&A agent.
    """
    try:
        # Create a unique session for each request
        user_id = "anonymous"
        session_id = str(uuid.uuid4())

        # Create session
        await session_service.create_session(
            app_name="mediquery_ai_track1",
            user_id=user_id,
            session_id=session_id   
        )

        # Format the question as ADK Content
        user_message = types.Content(
            role="user",
            parts=[types.Part(text=query.question)]
        )

        # Run the agent and collect events
        final_answer = None
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session_id,
            new_message=user_message
        ):
            if event.is_final_response():
                # Extract text from the final response
                if event.content and event.content.parts:
                    final_answer = event.content.parts[0].text
                break

        if final_answer:
            return QuestionResponse(
                answer=final_answer,
                status="success"
            )
        else:
            return QuestionResponse(
                answer="Unable to generate a response.",
                status="error"
            )

    except Exception as e:
        return QuestionResponse(
            answer=f"An error occurred: {str(e)}",
            status="error"
        )

# Health check endpoint
@app.get("/health")
async def health_check():
    """
    Simple health check endpoint for Cloud Run.
    """
    return {"status": "healthy"}
import os
from dotenv import load_dotenv
from google.adk.agents import Agent

# Load environment variables from .env
load_dotenv()

# Get configuration from environment
PROJECT_ID=os.getenv("PROJECT_ID")
REGION=os.getenv("REGION")
MODEL="gemini-2.5-flash"

# Create the health Q&A agent
health_qa_agent=Agent(
    model=MODEL,
    name="healthcare_qa_agent",
    description="""
    A health and medical question answering agent that provides concise, helpful information.
    """,
    instruction="""
    You are a helpful health and medical Q&A assistant. Your role is to answer user questions about health and medical topics clearly and concisely.

    Important guidelines:
    - Keep your answers brief and to the point. Avoid long, unnecessary explanations.
    - When providing health advice or medical suggestions, always include a disclaimer that users should consult with a qualified healthcare professional for personalized medical advice.
    - Be accurate and helpful, but acknowledge the limits of what you can advise.
    """
)
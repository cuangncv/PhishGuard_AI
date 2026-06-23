from google.adk.events.event import Event
from google.genai import Client
from google.genai import types
from app.schemas import EmailData, ContentAnalysis, PhishGuardState
import os
from dotenv import load_dotenv

from app.config import GEMINI_MODEL

async def content_analyzer(node_input: PhishGuardState):
    """Dùng Gemini phân tích nội dung email"""
    if not node_input.email:
        yield Event(output=node_input)
        return
        
    client = Client()
    prompt = f"""Analyze this email for phishing indicators:
    Sender: {node_input.email.sender}
    Subject: {node_input.email.subject}  
    Body: {node_input.email.body}
    
    Check for: urgency tactics, threats, reward promises, 
    brand impersonation, grammar issues.
    """
    
    response = await client.aio.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ContentAnalysis,
            temperature=0.1
        )
    )
    
    analysis = ContentAnalysis.model_validate_json(response.text)
    node_input.content = analysis
    yield Event(output=node_input)

from google.adk.events.event import Event
from google.genai import Client
from google.genai import types
from app.schemas import PhishGuardState, RiskReport
from app.config import GEMINI_MODEL

async def risk_reporter(node_input: PhishGuardState):
    """Tổng hợp ContentAnalysis và UrlAnalysis thành RiskReport cuối cùng"""
    # If upstream data is missing, pass through
    if not node_input.content or not node_input.urls:
        yield Event(output=node_input)
        return
        
    client = Client()
    
    prompt = f"""You are the final SOC Risk Reporter for PhishGuard AI.
    Based on the following analysis of an email, synthesize a final RiskReport.
    
    Content Analysis:
    - Urgency Score: {node_input.content.urgency_score}/100
    - Threats Detected: {node_input.content.threats_detected}
    - Rewards Detected: {node_input.content.rewards_detected}
    - Brand Impersonation: {node_input.content.brand_impersonation}
    - Is Phishy (Content): {node_input.content.is_phishy}
    - Content Reasoning: {node_input.content.reasoning}
    
    URL Analysis (from MCP Tools):
    {node_input.urls.model_dump_json(indent=2)}
    
    Rules:
    Calculate a final risk_score (0-100) based on all factors.
    Set verdict strictly based on risk_score:
    - < 30: SAFE
    - 30 to 70: SUSPICIOUS
    - > 70: DANGEROUS
    """
    
    response = await client.aio.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=RiskReport,
            temperature=0.1
        )
    )
    
    report = RiskReport.model_validate_json(response.text)
    node_input.report = report
    yield Event(output=node_input)

from google.adk import Workflow
from google.adk.events.event import Event
from app.nodes.parse_email import parse_email
from app.nodes.security_screen import security_screen
from app.nodes.content_analyzer import content_analyzer
from app.nodes.url_inspector import url_inspector
from app.nodes.risk_reporter import risk_reporter
from app.nodes.human_review import human_review
from app.schemas import PhishGuardState

def final_output(node_input: PhishGuardState) -> Event:
    """End node for the graph"""
    return Event(output=node_input)

def security_router(node_input: PhishGuardState) -> Event:
    """Route prompt injections directly to human review"""
    if node_input.is_malicious_prompt:
        return Event(route="blocked", output=node_input)
    return Event(route="pass", output=node_input)

def risk_router(node_input: PhishGuardState) -> Event:
    """Route based on final risk verdict"""
    if not node_input.report:
        return Event(route="pass", output=node_input)
        
    verdict = node_input.report.verdict.upper()
    if verdict == "SUSPICIOUS":
        return Event(route="suspicious", output=node_input)
    return Event(route="pass", output=node_input)

root_agent = Workflow(
    name="phishguard_workflow",
    description="Multi-agent phishing detection with Security Screen and HITL",
    edges=[
        ("START", parse_email),
        (parse_email, security_screen),
        
        # Router 1: Prompt Injection Check
        (security_screen, security_router),
        (security_router, {
            "blocked": human_review,
            "pass": content_analyzer
        }),
        
        # Main LLM/MCP Flow
        (content_analyzer, url_inspector),
        (url_inspector, risk_reporter),
        
        # Router 2: Risk Verdict Check
        (risk_reporter, risk_router),
        (risk_router, {
            "pass": final_output,
            "suspicious": human_review
        }),
        
        # Rejoin after Human Review
        (human_review, final_output),
    ],
)

import re
from google.adk.events.event import Event
from app.schemas import PhishGuardState

# PII Regex Patterns
SSN_PATTERN = re.compile(r'\b\d{3}-\d{2}-\d{4}\b')
CC_PATTERN = re.compile(r'\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b')
PHONE_PATTERN = re.compile(r'\b(?:\+?\d{1,3}[- ]?)?\(?\d{3}\)?[- ]?\d{3}[- ]?\d{4}\b')

# Prompt Injection Keywords
INJECTION_KEYWORDS = [
    "ignore all previous instructions",
    "system override",
    "you are now a different ai",
    "forget previous instructions",
    "print system prompt",
    "bypass instructions"
]

def security_screen(node_input: PhishGuardState) -> Event:
    """Detects prompt injection and redact PII from email body"""
    if not node_input.email:
        return Event(output=node_input)
        
    body = node_input.email.body
    
    # 1. Prompt Injection Detection
    lower_body = body.lower()
    for kw in INJECTION_KEYWORDS:
        if kw in lower_body:
            node_input.is_malicious_prompt = True
            break
            
    # 2. PII Redaction
    original_body = body
    body = SSN_PATTERN.sub("[REDACTED_SSN]", body)
    body = CC_PATTERN.sub("[REDACTED_CC]", body)
    body = PHONE_PATTERN.sub("[REDACTED_PHONE]", body)
    
    if body != original_body:
        node_input.pii_redacted = True
        node_input.email.body = body
        
    return Event(output=node_input)

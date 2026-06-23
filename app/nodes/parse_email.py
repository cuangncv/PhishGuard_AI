import re
from google.genai import types
from app.schemas import EmailData, PhishGuardState

def parse_email(node_input: types.Content) -> PhishGuardState:
    """Tách email thành các phần: sender, subject, body, urls"""
    raw = node_input.parts[0].text
    
    sender = "Unknown"
    subject = "No Subject"
    body = raw
    
    sender_match = re.search(r'(?i)^From:\s*(.+)$', raw, flags=re.MULTILINE)
    if sender_match:
        sender = sender_match.group(1).strip()
        
    subject_match = re.search(r'(?i)^Subject:\s*(.+)$', raw, flags=re.MULTILINE)
    if subject_match:
        subject = subject_match.group(1).strip()
        
    parts = re.split(r'\n\s*\n', raw, maxsplit=1)
    if len(parts) > 1:
        body = parts[1].strip()
        
    url_pattern = r'https?://[^\s<>"]+|www\.[^\s<>"]+'
    urls = re.findall(url_pattern, raw)
    urls = list(set(urls))
    
    email_data = EmailData(
        sender=sender,
        subject=subject,
        body=body,
        urls=urls
    )
    
    return PhishGuardState(email=email_data)

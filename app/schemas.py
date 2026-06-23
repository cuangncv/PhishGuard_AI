from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class EmailData(BaseModel):
    sender: str
    subject: str
    body: str
    urls: List[str]

class ContentAnalysis(BaseModel):
    urgency_score: int = Field(description="Score from 0-100 indicating how urgent the email sounds")
    threats_detected: bool = Field(description="True if the email contains threats or intimidation")
    rewards_detected: bool = Field(description="True if the email promises rewards or money")
    brand_impersonation: Optional[str] = Field(description="Name of the brand being impersonated, if any")
    reasoning: str = Field(description="Explanation of the analysis")
    is_phishy: bool = Field(description="Overall boolean verdict from content perspective")

class UrlAnalysis(BaseModel):
    results: List[Dict[str, Any]]

class RiskReport(BaseModel):
    risk_score: int = Field(description="Overall risk score from 0 to 100")
    verdict: str = Field(description="Must be 'SAFE', 'SUSPICIOUS', or 'DANGEROUS'")
    top_reasons: List[str] = Field(description="Top 3 reasons for the verdict")
    recommended_actions: List[str] = Field(description="Recommended actions for the user")
    soc_report_summary: str = Field(description="A brief summary suitable for a SOC team")

class PhishGuardState(BaseModel):
    email: Optional[EmailData] = None
    content: Optional[ContentAnalysis] = None
    urls: Optional[UrlAnalysis] = None
    report: Optional[RiskReport] = None
    
    # Security & HITL flags
    is_malicious_prompt: bool = False
    human_review_result: Optional[str] = None
    pii_redacted: bool = False

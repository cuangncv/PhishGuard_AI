# Local Project Context & Secure Coding Standards

## Core Paved Roads
As an AI agent developing the PhishGuard AI project, you must adhere strictly to these secure pathways for email phishing detection:
- **Zero-Trust Input Processing**: Assume all incoming email texts are malicious. Extract and sanitize headers (Sender, Subject) and body content using robust regex or secure parsing libraries.
- **Fail-Safe MCP Tools**: When making calls to MCP security-tools (WHOIS lookup, URL heuristics), explicitly handle timeouts, rate limits, and invalid domains. Never crash the workflow due to an external tool failure.
- **Structured LLM Outputs**: Rely exclusively on Pydantic schemas (`response_schema`) for all Gemini model generations to prevent hallucinated verdict states and enforce strict `0-100` risk scores.

1. Tool Input Validation: Every agent tool must validate incoming parameters against strict Pydantic schemas.
2. No Shell Execution: Never use run_command unless explicitly approved.
3. PII Redaction: Email addresses, phone numbers, SSN, credit card numbers must be redacted before reaching any LLM.
4. Prompt Injection Defense: Detect and block injection patterns in email content before passing to LLM.
5. Pre-Commit Remediation Loop: If git commit fails due to Semgrep, treat it as a refactoring task, fix and commit again.
6. TDD Planning Gate: Every implementation plan must include a Security Boundaries section with edge cases.

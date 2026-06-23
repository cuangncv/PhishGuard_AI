# STRIDE Threat Model: PhishGuard AI

## 1. System Overview
PhishGuard AI is an automated email triage system. It uses an ADK Graph Workflow containing LLM agents (Gemini 3.1 Flash Lite) and a custom MCP Server to evaluate emails and flag phishing attempts.

## 2. Threat Analysis (STRIDE)

| Threat Type | Description in PhishGuard AI Context | Mitigation Implemented |
| :--- | :--- | :--- |
| **Spoofing** | Attacker impersonates the MCP server to return fake "safe" WHOIS or URL scanning results. | The MCP Server (`security-tools`) communicates via local `stdio` rather than open HTTP endpoints, ensuring only the local ADK workflow can trigger the tools. |
| **Tampering** | Attacker sends a malicious email crafted with prompt injection commands (e.g., "Ignore previous instructions") to alter the LLM's classification. | **Prompt Injection Check**: The `security_screen` node evaluates the email body for known injection keywords *before* routing the input to the Gemini models. |
| **Repudiation** | Analyst denies making a specific "Confirm Phishing" or "Mark Safe" override decision. | All Human-In-The-Loop (HITL) overrides are logged with the specific `session_id` to maintain an audit trail of manual decisions. |
| **Information Disclosure** | LLMs inadvertently memorize or leak sensitive user data (PII) found in the processed email bodies. | **PII Redaction**: The `security_screen` node aggressively redacts SSNs, Credit Cards, and Phone numbers with regex before the text reaches the `content_analyzer` agent. |
| **Denial of Service (DoS)** | Attacker floods the API with excessively long emails, exhausting Gemini API quota or causing server timeouts. | **Input Validation**: The FastMCP server and FastAPI endpoints reject heavily malformed inputs. The ADK limits the max tokens processed per node. |
| **Elevation of Privilege** | An attacker gains access to the local runtime and uses the Gemini API key. | **DevSecOps**: The `.env` file containing the `GEMINI_API_KEY` is strictly added to `.gitignore`. We use `pre-commit` hooks and `Semgrep` to actively scan the codebase and ensure secrets are never committed to version control. |

## 3. Conclusion
By addressing these threats early in the lifecycle using a "Shift-Left" security approach, PhishGuard AI maintains high integrity during automated processing and ensures user data remains secure before interacting with external AI models.

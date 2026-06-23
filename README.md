# 🛡️ PhishGuard AI

**Multi-Agent Phishing Detection & Security Copilot**

![PhishGuard Cover](assets/cover.png)

PhishGuard AI is an advanced, multi-agent system designed to automatically analyze, classify, and report on suspected phishing emails. It combines the power of LLMs (Gemini 3.1 Flash Lite) through the Google Agent Development Kit (ADK) with external security tools via the Model Context Protocol (MCP).

## 🌟 Key Features

- **Multi-Agent Architecture**: Built with Google ADK 2.0, utilizing a graph workflow with specialized agents.
- **Content Analysis**: Evaluates email urgency, threats, rewards, and brand impersonation.
- **URL Inspection via MCP**: Uses a custom MCP Server (`security-tools`) to perform WHOIS lookups, typosquatting checks, and heuristic analysis.
- **Human-In-The-Loop (HITL)**: Automatically routes "SUSPICIOUS" emails to a human operator for final verdict.
- **Security First**: Built-in protection against prompt injection and automatic PII (Personally Identifiable Information) redaction before LLM processing.
- **Glassmorphism UI**: A sleek, modern FastAPI + Jinja2 dashboard for SOC analysts.

### Dashboard Previews

**1. Dangerous Verdict (Auto-blocked)**
![Dangerous Email Analysis](assets/screenshot1.png)

**2. Suspicious Verdict (Human-In-The-Loop)**
![Suspicious Email with HITL](assets/screenshot2.png)

**3. Safe Verdict (Auto-passed)**
![Safe Email Verification](assets/screenshot3.png)

## 🏗️ Architecture

```mermaid
graph TD
    USER["👤 User"] --> FRONTEND["🎨 FastAPI Dashboard"]
    FRONTEND -->|"POST /api/analyze"| WORKFLOW["🤖 ADK Graph Workflow"]
    
    WORKFLOW --> PARSE["🔧 Node 1: parse_email"]
    PARSE --> CONTENT["🧠 Agent 1: content_analyzer"]
    PARSE --> URL["🔗 Agent 2: url_inspector"]
    URL -.->|"MCP Protocol"| MCP["🔌 MCP Server (security-tools)"]
    
    CONTENT --> RISK["⚖️ Agent 3: risk_reporter"]
    URL --> RISK
    
    RISK -->|"route: safe"| DONE["📊 Output"]
    RISK -->|"route: suspicious"| HUMAN["👤 Human Review (HITL)"]
    RISK -->|"route: dangerous"| DONE
    
    HUMAN -->|"approve/reject"| DONE
```

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- A Google Gemini API Key

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/cuangncv/PhishGuard_AI.git
cd PhishGuard_AI
```

2. **Set up virtual environment & install dependencies:**
```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -e .
```

3. **Configure Environment:**
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### Running the App

Start the FastAPI web server:
```bash
python -m uvicorn frontend.main:app --host 0.0.0.0 --port 8000
```
Then, open your browser and navigate to `http://localhost:8000`.

## 🧪 Testing

You can run the terminal test scripts to see the agents in action:
```bash
python tests/test_full_pipeline.py
```

## 📜 License
This project is built for the **Agents for Good** hackathon. 100% Free and Open Source.

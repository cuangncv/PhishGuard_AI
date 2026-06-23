import asyncio
from google.genai import types
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from app.agent import root_agent

async def main():
    email_text = """From: Netflix <update@netflix-billing.com>
Subject: URGENT: Update your payment information

Dear customer,
Your account will be suspended in 24 hours if you do not update your billing info.
Click here to update: http://netflix-update-billing.info/login
"""
    input_content = types.Content(role="user", parts=[types.Part.from_text(text=email_text)])
    
    session_service = InMemorySessionService()
    session = session_service.create_session_sync(user_id="test_user", app_name="test_app")
    runner = Runner(agent=root_agent, session_service=session_service, app_name="test_app")

    print("Running PhishGuard AI Workflow (MCP Tools Integration Test)...")
    async for event in runner.run_async(
        new_message=input_content,
        user_id="test_user",
        session_id=session.id
    ):
        print(f"Workflow Event: {event}")

if __name__ == "__main__":
    asyncio.run(main())

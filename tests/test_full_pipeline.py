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

    print("Running PhishGuard AI Workflow (Full Pipeline Test)...")
    print("Wait for agents to process (Content -> URL Inspector -> Risk Reporter)...\n")
    
    final_state = None
    async for event in runner.run_async(
        new_message=input_content,
        user_id="test_user",
        session_id=session.id
    ):
        # Get the output from the final node
        if event.node_info.path.endswith("final_output@1"):
            final_state = event.output
            # Removed 'break' to let ADK gracefully finish and avoid OpenTelemetry errors
            
    if final_state and final_state.report:
        r = final_state.report
        print("\n=== [PHISHGUARD AI: FINAL RISK REPORT] ===")
        print(f"VERDICT:      {r.verdict}")
        print(f"RISK SCORE:   {r.risk_score}/100")
        print("\nTop Reasons:")
        for i, reason in enumerate(r.top_reasons, 1):
            print(f"  {i}. {reason}")
            
        print("\nRecommended Actions:")
        for i, action in enumerate(r.recommended_actions, 1):
            print(f"  {i}. {action}")
            
        print("\nSOC Summary:")
        print(f"  {r.soc_report_summary}")
        print("===========================================")
    else:
        print("Failed to generate a risk report.")

if __name__ == "__main__":
    asyncio.run(main())

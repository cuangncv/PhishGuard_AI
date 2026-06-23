from google.adk.events.event import Event
from app.schemas import PhishGuardState

def human_review(node_input: PhishGuardState) -> Event:
    """
    Human-In-The-Loop Node.
    Returns interrupt=True so the ADK Runner pauses execution.
    The caller (or frontend) should capture this, prompt the human,
    update the PhishGuardState with the decision, and then resume the workflow.
    """
    # Simply interrupt the workflow. The output is the current state.
    return Event(output=node_input, interrupt=True)

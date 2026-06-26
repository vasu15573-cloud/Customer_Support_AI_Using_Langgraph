from typing import TypedDict, List

class SupportState(TypedDict):
    customer_id: str
    query: str
    intent: str
    retrieved_context: str
    conversation_history: List[str]
    requires_approval: bool
    approval_status: str
    draft_response: str
    final_response: str
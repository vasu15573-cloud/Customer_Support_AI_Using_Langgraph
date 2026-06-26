from graph import graph

state = {
    "customer_id": "123",
    "query": "My application crashes whenever I upload a file.",
    "intent": "",
    "retrieved_context": "",
    "conversation_history": [],
    "requires_approval": False,
    "approval_status": "",
    "draft_response": "",
    "final_response": ""
}

result = graph.invoke(state)

print("\n========================")
print("FINAL RESPONSE")
print("========================")
print(result["final_response"])
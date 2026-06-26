from rag import retrieve_context

def billing_agent(state):

    context = retrieve_context(
        state["query"]
    )

    state["retrieved_context"] = context

    state["draft_response"] = (
        f"Billing Information:\n\n{context}"
    )

    return state
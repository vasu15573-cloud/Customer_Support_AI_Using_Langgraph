from rag import retrieve_context

def account_agent(state):

    context = retrieve_context(
        state["query"]
    )

    state["retrieved_context"] = context

    state["draft_response"] = (
        f"Account Information:\n\n{context}"
    )

    return state
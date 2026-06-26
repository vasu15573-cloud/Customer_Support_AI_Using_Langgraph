from rag import retrieve_context

def technical_agent(state):

    context = retrieve_context(
        state["query"]
    )

    state["retrieved_context"] = context

    state["draft_response"] = (
        f"Technical Support Information:\n\n{context}"
    )

    return state
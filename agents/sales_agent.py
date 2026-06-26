from rag import retrieve_context

def sales_agent(state):

    context = retrieve_context(
        state["query"]
    )

    state["retrieved_context"] = context

    state["draft_response"] = (
        f"Sales Information:\n\n{context}"
    )

    return state
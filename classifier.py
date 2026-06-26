def classify_intent(state):

    query = state["query"].lower()

    state["requires_approval"] = False

    if any(word in query for word in
           [
               "refund",
               "cancel subscription",
               "account closure",
               "close account",
               "compensation",
               "management"
           ]):
        state["requires_approval"] = True






    # Memory Recall
    if "previous" in query:
        state["intent"] = "memory"

    # Sales
    elif any(word in query for word in
             ["pricing", "subscription", "plan", "product"]):
        state["intent"] = "sales"

    # Technical Support
    elif any(word in query for word in
             ["error", "crash", "install", "login", "bug"]):
        state["intent"] = "technical"

    # Billing
    elif any(word in query for word in
             ["refund", "invoice", "payment", "billing"]):
        state["intent"] = "billing"

    # Account
    elif any(word in query for word in
             ["password", "account", "profile"]):
        state["intent"] = "account"

    # Default
    else:
        state["intent"] = "sales"

    return state
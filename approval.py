def approval_node(state):

    print("\n==============================")
    print("HUMAN APPROVAL REQUIRED")
    print("==============================")
    print(state["draft_response"])

    decision = input(
        "\nApprove response? (yes/no): "
    ).lower()

    if decision == "yes":
        state["approval_status"] = "approved"
    else:
        state["approval_status"] = "rejected"

    return state
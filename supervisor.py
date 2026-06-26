def supervisor_agent(state):

    draft = state["draft_response"]

    final_response = f"""
Dear Customer,

Thank you for contacting ABC Technologies.

{draft}

If you need any further assistance, please contact our support team.

Best Regards,
ABC Technologies Support Team
"""

    state["final_response"] = final_response

    return state
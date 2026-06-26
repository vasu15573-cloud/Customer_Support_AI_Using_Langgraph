from langgraph.graph import StateGraph, END

from state import SupportState
from classifier import classify_intent

from memory import save_memory, recall_memory

from agents.sales_agent import sales_agent
from agents.technical_agent import technical_agent
from agents.billing_agent import billing_agent
from agents.account_agent import account_agent

from approval import approval_node

from supervisor import supervisor_agent

def approval_router(state):

    if state["requires_approval"]:
        return "approval"

    return "supervisor"



def router(state):

    if state["intent"] == "memory":
        return "recall_memory"

    return state["intent"]


builder = StateGraph(SupportState)

# Nodes
builder.add_node(
    "supervisor",
    supervisor_agent
)


builder.add_node(
    "approval",
    approval_node
)




builder.add_node(
    "intent_classifier",
    classify_intent
)

builder.add_node(
    "sales",
    sales_agent
)

builder.add_node(
    "technical",
    technical_agent
)

builder.add_node(
    "billing",
    billing_agent
)

builder.add_node(
    "account",
    account_agent
)

builder.add_node(
    "save_memory",
    save_memory
)

builder.add_node(
    "recall_memory",
    recall_memory
)

# Entry Point
builder.set_entry_point(
    "intent_classifier"
)

# Routing
builder.add_conditional_edges(
    "intent_classifier",
    router,
    {
        "sales": "sales",
        "technical": "technical",
        "billing": "billing",
        "account": "account",
        "recall_memory": "recall_memory"
    }
)

# Department → Save Memory
builder.add_conditional_edges(
    "sales",
    approval_router,
    {
        "approval": "approval",
        "supervisor": "supervisor"
    }
)

builder.add_conditional_edges(
    "technical",
    approval_router,
    {
        "approval": "approval",
        "supervisor": "supervisor"
       
    }
)

builder.add_conditional_edges(
    "billing",
    approval_router,
    {
        "approval": "approval",
        "supervisor": "supervisor"
    }
)

builder.add_conditional_edges(
    "account",
    approval_router,
    {
        "approval": "approval",
        "supervisor": "supervisor"
    }
)

# End Nodes
builder.add_edge("save_memory", END)
builder.add_edge("recall_memory", END)

builder.add_edge(
    "approval",
    "supervisor"
)

builder.add_edge(
    "supervisor",
    "save_memory"
)

graph = builder.compile()
from langgraph.graph import StateGraph, END

from app.state import QAState

from app.nodes.load_documents import load_documents

from app.nodes.requirement_analyst import requirement_analyst
from app.nodes.risk_analyst import risk_analyst
from app.nodes.security_analyst import security_analyst
from app.nodes.api_analyst import api_analyst

from app.nodes.generate_scenarios import generate_scenarios
from app.nodes.generate_testcases import generate_testcases

from app.nodes.publish_jira import publish_jira

from app.router.agent_router import should_run_agent


builder = StateGraph(QAState)

# ==========================================
# Nodes
# ==========================================

builder.add_node("load_documents", load_documents)

builder.add_node("requirement", requirement_analyst)
builder.add_node("risk", risk_analyst)
builder.add_node("security", security_analyst)
builder.add_node("api", api_analyst)

builder.add_node("scenarios", generate_scenarios)
builder.add_node("testcases", generate_testcases)

builder.add_node("jira", publish_jira)

# ==========================================
# Entry
# ==========================================

builder.set_entry_point("load_documents")

# ==========================================
# Conditional Flow
# ==========================================

builder.add_conditional_edges(
    "load_documents",
    lambda state: should_run_agent(
        state,
        "requirement",
        "requirement",
        "risk"
    )
)

builder.add_conditional_edges(
    "requirement",
    lambda state: should_run_agent(
        state,
        "risk",
        "risk",
        "security"
    )
)

builder.add_conditional_edges(
    "risk",
    lambda state: should_run_agent(
        state,
        "security",
        "security",
        "api"
    )
)

builder.add_conditional_edges(
    "security",
    lambda state: should_run_agent(
        state,
        "api",
        "api",
        "scenarios"
    )
)

builder.add_conditional_edges(
    "api",
    lambda state: should_run_agent(
        state,
        "scenarios",
        "scenarios",
        "testcases"
    )
)

builder.add_conditional_edges(
    "scenarios",
    lambda state: should_run_agent(
        state,
        "testcases",
        "testcases",
        "jira"
    )
)

builder.add_conditional_edges(
    "testcases",
    lambda state: should_run_agent(
        state,
        "jira",
        "jira",
        END
    )
)

builder.add_edge("jira", END)

graph = builder.compile()
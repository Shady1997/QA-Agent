from typing import TypedDict, List, Optional


class QAState(TypedDict, total=False):

    documents: List[str]

    selected_agents: List[str]

    requirement_analysis: str
    risk_analysis: str
    security_analysis: str
    api_analysis: str

    scenarios: List[str]

    test_cases: List[str]

    jira_keys: List[str]
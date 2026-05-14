import time

from app.llm import llm
from app.state import QAState

from app.rag.hybrid_retriever import hybrid_search

from app.utils.logger import (
    log_agent_start,
    log_agent_end,
    log_error,
    log_step,
    log_success
)


def generate_scenarios(state: QAState):

    agent = "Scenario Generator"

    start = time.time()

    try:

        log_agent_start(agent)

        # ---------------------------------
        # Retrieve Scenario Context
        # ---------------------------------

        log_step("Retrieving scenario generation context...")

        retrieval_query = """
        business workflows validations user journeys
        edge cases APIs integrations security
        concurrency usability negative flows
        """

        context = hybrid_search(
            query=retrieval_query
        )

        log_success(
            f"Retrieved scenario context "
            f"({len(context)} chars)"
        )

        # ---------------------------------
        # Build Prompt
        # ---------------------------------

        log_step("Building scenario generation prompt...")

        prompt = f"""
        You are a senior QA analyst.

        Generate complete QA scenarios using:

        - retrieved SRS requirements
        - business workflows
        - validations
        - integrations
        - APIs
        - security requirements
        - identified risks

        Include:

        - positive scenarios
        - negative scenarios
        - boundary scenarios
        - validation scenarios
        - security scenarios
        - integration scenarios
        - API scenarios
        - concurrency scenarios
        - usability scenarios

        For every scenario include:

        - Scenario Title
        - Objective
        - Preconditions
        - Test Flow
        - Expected Result
        - Priority
        - Scenario Type
        - Related Requirement
        - Related Risk

        Return clean structured sections.

        Retrieved SRS Context:

        {context}

        Requirement Analysis:

        {state.get('requirement_analysis', '')}

        Risks:

        {state.get('risk_analysis', '')}

        Security:

        {state.get('security_analysis', '')}

        API Analysis:

        {state.get('api_analysis', '')}
        """

        # ---------------------------------
        # Invoke LLM
        # ---------------------------------

        log_step("Invoking LLM for scenario generation...")

        response = llm.invoke(prompt)

        # ---------------------------------
        # Parse Scenarios
        # ---------------------------------

        scenarios = [
            s.strip()
            for s in response.content.split("\n\n")
            if s.strip()
        ]

        log_success(
            f"Generated {len(scenarios)} scenarios"
        )

        log_agent_end(agent, start)

        return {

            # Main output
            "scenarios": scenarios,

            # Traceability
            "scenario_context": context,

            # Debugging
            "scenario_retrieval_query": retrieval_query
        }

    except Exception as e:

        log_error(agent, e)

        raise e
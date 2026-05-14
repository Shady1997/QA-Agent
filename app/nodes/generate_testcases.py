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


def generate_testcases(state: QAState):

    agent = "Test Case Generator"

    start = time.time()

    try:

        log_agent_start(agent)

        # ---------------------------------
        # Prepare Scenarios
        # ---------------------------------

        scenarios = "\n\n".join(
            state.get("scenarios", [])
        )

        log_success(
            f"Loaded {len(state.get('scenarios', []))} scenarios"
        )

        # ---------------------------------
        # Retrieve Context
        # ---------------------------------

        log_step("Retrieving testcase generation context...")

        retrieval_query = """
        validations workflows APIs boundaries
        integrations security business rules
        negative flows concurrency usability
        """

        context = hybrid_search(
            query=retrieval_query
        )

        log_success(
            f"Retrieved testcase context "
            f"({len(context)} chars)"
        )

        # ---------------------------------
        # Build Prompt
        # ---------------------------------

        log_step("Building testcase generation prompt...")

        prompt = f"""
        You are a senior QA engineer.

        Generate comprehensive QA test cases using:

        - retrieved SRS requirements
        - workflows
        - validations
        - APIs
        - edge cases
        - integration rules
        - security rules
        - concurrency considerations

        Include:

        - positive scenarios
        - negative scenarios
        - boundary validations
        - integration tests
        - API tests
        - security validations
        - usability tests
        - concurrency tests

        Format each testcase EXACTLY as:

        Title:
        Requirement:
        Scenario:
        Preconditions:
        Test Data:
        Steps:
        Expected Result:
        Priority:
        Type:
        Severity:
        Automation Candidate:

        Requirements:

        - each testcase must be detailed
        - avoid duplicates
        - generate realistic validations
        - include negative validations
        - include API validation cases
        - include integration validations
        - include edge cases
        - include traceability references

        Retrieved Context:

        {context}

        Requirement Analysis:

        {state.get('requirement_analysis', '')}

        Risk Analysis:

        {state.get('risk_analysis', '')}

        Security Analysis:

        {state.get('security_analysis', '')}

        API Analysis:

        {state.get('api_analysis', '')}

        Generated Scenarios:

        {scenarios}
        """

        # ---------------------------------
        # Invoke LLM
        # ---------------------------------

        log_step("Invoking LLM for testcase generation...")

        response = llm.invoke(prompt)

        # ---------------------------------
        # Parse Testcases
        # ---------------------------------

        test_cases = [
            tc.strip()
            for tc in response.content.split("\n\n")
            if tc.strip()
        ]

        log_success(
            f"Generated {len(test_cases)} testcases"
        )

        log_agent_end(agent, start)

        return {

            # Main output
            "test_cases": test_cases,

            # Traceability
            "testcase_context": context,

            # Debugging
            "testcase_retrieval_query": retrieval_query
        }

    except Exception as e:

        log_error(agent, e)

        raise e
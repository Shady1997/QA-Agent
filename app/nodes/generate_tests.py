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


def generate_tests(state: QAState):

    agent = "QA Test Generator"

    start = time.time()

    try:

        log_agent_start(agent)

        # ---------------------------------
        # Load Scenarios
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

        log_step("Retrieving QA testing context...")

        retrieval_query = """
        validations workflows APIs integrations
        edge cases boundaries security
        concurrency usability authentication
        authorization transactions retries
        """

        context = hybrid_search(
            query=retrieval_query
        )

        log_success(
            f"Retrieved testing context "
            f"({len(context)} chars)"
        )

        # ---------------------------------
        # Build Prompt
        # ---------------------------------

        log_step("Building QA test generation prompt...")

        prompt = f"""
        You are a senior QA automation engineer.

        Generate comprehensive QA test cases using:

        - retrieved SRS requirements
        - requirement analysis
        - risk analysis
        - security analysis
        - API analysis
        - generated scenarios

        Include:

        - positive tests
        - negative tests
        - boundary tests
        - validation tests
        - API tests
        - integration tests
        - security tests
        - concurrency tests
        - usability tests

        Format each testcase EXACTLY as:

        Title:
        Requirement:
        Scenario:
        Preconditions:
        Test Data:
        Steps:
        Expected Result:
        Priority:
        Severity:
        Type:
        Automation Candidate:

        Rules:

        - avoid duplicate tests
        - generate detailed validations
        - include edge cases
        - include API validations
        - include integration validations
        - include negative validations
        - include traceability mapping
        - include realistic expected results

        Retrieved SRS Context:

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

        log_step("Invoking LLM for QA test generation...")

        response = llm.invoke(prompt)

        # ---------------------------------
        # Parse Tests
        # ---------------------------------

        tests = [
            tc.strip()
            for tc in response.content.split("\n\n")
            if tc.strip()
        ]

        log_success(
            f"Generated {len(tests)} QA tests"
        )

        log_agent_end(agent, start)

        return {

            # Main Output
            "test_cases": tests,

            # Traceability
            "test_generation_context": context,

            # Debugging
            "test_generation_query": retrieval_query
        }

    except Exception as e:

        log_error(agent, e)

        raise e
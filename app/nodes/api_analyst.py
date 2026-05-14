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


def api_analyst(state: QAState):

    agent = "API Analyst"

    start = time.time()

    try:

        log_agent_start(agent)

        # ---------------------------------
        # Retrieve API Context
        # ---------------------------------

        log_step("Retrieving API context...")

        retrieval_query = """
        API endpoints request response validation
        status codes authentication headers tokens
        integrations payloads error handling
        rate limiting retries schema validation
        """

        context = hybrid_search(
            query=retrieval_query,
            filter_metadata={
                "section_type": "api"
            }
        )

        log_success(
            f"Retrieved API context "
            f"({len(context)} chars)"
        )

        # ---------------------------------
        # Build Prompt
        # ---------------------------------

        log_step("Building API analysis prompt...")

        prompt = f"""
        You are a senior API QA engineer.

        Analyze the retrieved API requirements carefully.

        Focus on:

        - API contracts
        - request validations
        - response validations
        - status code handling
        - authentication
        - authorization
        - token handling
        - headers validation
        - payload validation
        - schema validation
        - integration dependencies
        - timeout handling
        - retry handling
        - error handling
        - rate limiting
        - idempotency
        - concurrency
        - API security
        - data consistency
        - backward compatibility

        Generate:

        - API validation scenarios
        - positive API tests
        - negative API tests
        - boundary tests
        - integration risks
        - contract validation issues
        - missing API requirements
        - API abuse scenarios

        For each issue include:

        - API Area
        - Risk/Validation
        - Expected Behavior
        - Failure Scenario
        - Suggested QA Coverage

        Return structured sections:

        ## API Endpoints
        ## Request Validations
        ## Response Validations
        ## Status Code Coverage
        ## Authentication Risks
        ## Integration Risks
        ## Contract Issues
        ## Error Handling Gaps
        ## API Security Risks
        ## Missing API Requirements

        Retrieved SRS Context:

        {context}

        Requirement Analysis:

        {state.get('requirement_analysis', '')}
        """

        # ---------------------------------
        # Invoke LLM
        # ---------------------------------

        log_step("Invoking LLM for API analysis...")

        response = llm.invoke(prompt)

        log_success(
            f"API analysis generated "
            f"({len(response.content)} chars)"
        )

        log_agent_end(agent, start)

        return {

            # Main output
            "api_analysis": response.content,

            # Traceability
            "api_context": context,

            # Debugging
            "api_retrieval_query": retrieval_query
        }

    except Exception as e:

        log_error(agent, e)

        raise e
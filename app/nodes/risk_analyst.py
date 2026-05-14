from app.llm import llm
from app.state import QAState

from app.rag.hybrid_retriever import hybrid_search

from app.utils.logger import (
    log_step,
    log_success,
    log_error,
    Timer
)


def risk_analyst(state: QAState):

    try:

        with Timer("Risk Analysis"):

            # ---------------------------------
            # Retrieve Risk Context
            # ---------------------------------

            log_step("Retrieving Risk Context")

            context = hybrid_search(
                query="""
                business risks validation failures
                concurrency regression edge cases
                APIs integrations transactions
                authentication authorization
                performance scalability
                """,
                filter_metadata={
                    "section_type": "functional"
                }
            )

            log_success(
                f"Retrieved context size: "
                f"{len(context)} chars"
            )

            # ---------------------------------
            # Build Prompt
            # ---------------------------------

            log_step("Building Risk Analysis Prompt")

            prompt = f"""
            You are a senior QA risk analyst.

            Analyze the retrieved SRS requirements
            and identify risks.

            Focus on:

            - business risks
            - regression risks
            - production failures
            - validation failures
            - API failures
            - integration risks
            - concurrency issues
            - data integrity risks
            - transaction failures
            - authentication risks
            - authorization risks
            - performance bottlenecks
            - scalability concerns
            - edge cases
            - usability failures

            For each risk include:

            - Risk Title
            - Description
            - Severity
            - Probability
            - Impact
            - Suggested QA Coverage

            Return structured sections:

            ## Critical Risks
            ## High Risks
            ## Medium Risks
            ## Low Risks
            ## Regression Hotspots
            ## Integration Risks
            ## Security Risks

            Retrieved SRS Context:

            {context}

            Requirement Analysis:

            {state.get('requirement_analysis', '')}
            """

            log_success(
                f"Prompt size: "
                f"{len(prompt)} chars"
            )

            # ---------------------------------
            # Invoke LLM
            # ---------------------------------

            log_step("Invoking LLM")

            response = llm.invoke(prompt)

            log_success(
                f"Risk analysis generated "
                f"({len(response.content)} chars)"
            )

            # ---------------------------------
            # Return Result
            # ---------------------------------

            return {
                "risk_analysis": response.content
            }

    except Exception as e:

        log_error(
            "Risk Analysis",
            e
        )

        return {
            "risk_analysis": (
                f"ERROR: {str(e)}"
            )
        }
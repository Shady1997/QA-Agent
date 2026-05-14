from app.llm import llm
from app.state import QAState

from app.rag.hybrid_retriever import hybrid_search

from app.utils.logger import (
    log_step,
    log_success,
    log_error,
    Timer
)


def requirement_analyst(state: QAState):

    try:

        with Timer("Requirement Analysis"):

            # ---------------------------------
            # Retrieve Requirement Context
            # ---------------------------------

            log_step("Retrieving Requirement Context")

            context = hybrid_search(
                query="""
                functional requirements validations
                business rules edge cases risks
                authentication APIs workflows
                integrations authorization
                concurrency data consistency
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

            log_step("Building Requirement Analysis Prompt")

            prompt = f"""
            You are a senior QA requirement analyst.

            Analyze the retrieved SRS requirements carefully.

            Your goals:

            1. Extract functional requirements
            2. Identify missing requirements
            3. Detect ambiguities
            4. Detect conflicting requirements
            5. Identify validation rules
            6. Detect edge cases
            7. Identify business risks
            8. Identify integration risks
            9. Identify API dependencies
            10. Detect security-sensitive areas

            Focus on:

            - workflows
            - validations
            - authentication
            - authorization
            - APIs
            - integrations
            - error handling
            - boundary conditions
            - concurrency risks
            - data consistency

            Return structured sections:

            ## Functional Requirements
            ## Missing Requirements
            ## Ambiguities
            ## Risks
            ## Edge Cases
            ## Validation Rules
            ## API Dependencies
            ## Security Concerns

            Retrieved SRS Context:

            {context}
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
                f"Requirement analysis generated "
                f"({len(response.content)} chars)"
            )

            # ---------------------------------
            # Return Result
            # ---------------------------------

            return {
                "requirement_analysis": response.content
            }

    except Exception as e:

        log_error(
            "Requirement Analysis",
            e
        )

        return {
            "requirement_analysis": (
                f"ERROR: {str(e)}"
            )
        }
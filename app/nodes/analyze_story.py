import time

from app.llm import llm
from app.state import QAState

from app.rag.hybrid_retriever import hybrid_search

from app.utils.logger import (
    log_step,
    log_success,
    log_agent_start,
    log_agent_end,
    log_error,
    Timer
)


def analyze_story(state: QAState):

    agent = "Story Analyst"

    try:

        with Timer(agent):

            log_agent_start(agent)

            # ---------------------------------
            # Load Story
            # ---------------------------------

            log_step("Loading Jira Story")

            story = state.get("story", "")

            if not story:

                raise ValueError(
                    "No Jira story provided in state"
                )

            log_success(
                f"Story size: "
                f"{len(story)} chars"
            )

            # ---------------------------------
            # Build Retrieval Query
            # ---------------------------------

            log_step("Building Retrieval Query")

            retrieval_query = f"""
            {story}

            functional requirements
            validations
            workflows
            APIs
            authentication
            integrations
            edge cases
            """

            log_success(
                f"Retrieval query size: "
                f"{len(retrieval_query)} chars"
            )

            # ---------------------------------
            # Retrieve Context
            # ---------------------------------

            log_step("Retrieving SRS Context")

            context = hybrid_search(
                query=retrieval_query
            )

            log_success(
                f"Retrieved context size: "
                f"{len(context)} chars"
            )

            # ---------------------------------
            # Build Prompt
            # ---------------------------------

            log_step("Building Analysis Prompt")

            prompt = f"""
            You are a senior QA requirement analyst.

            Analyze this Jira story carefully.

            Your goals:

            1. Extract functional requirements
            2. Detect missing requirements
            3. Detect ambiguities
            4. Identify business risks
            5. Identify edge cases
            6. Detect validation rules
            7. Identify API dependencies
            8. Detect security-sensitive areas
            9. Identify integration points
            10. Detect negative scenarios

            Focus on:

            - workflows
            - validations
            - APIs
            - authentication
            - authorization
            - integrations
            - error handling
            - concurrency
            - data consistency
            - usability

            Return structured sections:

            ## Functional Requirements
            ## Missing Requirements
            ## Ambiguities
            ## Risks
            ## Edge Cases
            ## Validation Rules
            ## API Dependencies
            ## Security Concerns
            ## Integration Points
            ## Negative Scenarios

            Retrieved SRS Context:

            {context}

            Jira Story:

            {story}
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
                f"Analysis generated "
                f"({len(response.content)} chars)"
            )

            # ---------------------------------
            # Complete
            # ---------------------------------

            log_agent_end(
                agent,
                time.time()
            )

            return {

                # Main Analysis
                "analysis": response.content,

                # Traceability
                "story_context": context,

                # Debug Info
                "retrieval_query": retrieval_query
            }

    except Exception as e:

        log_error(agent, e)

        return {
            "analysis": f"ERROR: {str(e)}"
        }
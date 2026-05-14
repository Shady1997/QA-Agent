from app.llm import llm
from app.state import QAState

from app.rag.hybrid_retriever import hybrid_search

from app.utils.logger import (
    log_step,
    log_success,
    log_error,
    Timer
)


def security_analyst(state: QAState):

    try:

        with Timer("Security Analysis"):

            # ---------------------------------
            # Retrieve Security Context
            # ---------------------------------

            log_step("Retrieving Security Context")

            context = hybrid_search(
                query="""
                authentication authorization JWT session
                OWASP password brute force tokens
                rate limiting encryption APIs
                """,
                filter_metadata={
                    "section_type": "security"
                }
            )

            log_success(
                f"Retrieved context size: "
                f"{len(context)} chars"
            )

            # ---------------------------------
            # Build Prompt
            # ---------------------------------

            log_step("Building Security Analysis Prompt")

            prompt = f"""
            You are a senior security QA engineer.

            Analyze the retrieved SRS requirements
            for security risks and vulnerabilities.

            Focus on:

            - authentication risks
            - authorization risks
            - broken access control
            - session vulnerabilities
            - JWT/token vulnerabilities
            - OWASP Top 10 risks
            - insecure APIs
            - password policy weaknesses
            - brute force protection
            - rate limiting gaps
            - privilege escalation risks
            - sensitive data exposure
            - insecure direct object references
            - SQL injection risks
            - XSS risks
            - CSRF risks
            - encryption weaknesses
            - logging/auditing gaps
            - account takeover risks

            Generate:

            - security risks
            - abuse scenarios
            - attack vectors
            - penetration test ideas
            - security validation scenarios
            - API security concerns

            For each issue include:

            - Vulnerability
            - Severity
            - Attack Scenario
            - Business Impact
            - Suggested QA Validation

            Return structured sections:

            ## Critical Vulnerabilities
            ## High Risks
            ## Medium Risks
            ## Low Risks
            ## OWASP Risks
            ## API Security Risks
            ## Authentication Risks
            ## Authorization Risks
            ## Abuse Scenarios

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
                f"Security analysis generated "
                f"({len(response.content)} chars)"
            )

            # ---------------------------------
            # Return Result
            # ---------------------------------

            return {
                "security_analysis": response.content
            }

    except Exception as e:

        log_error(
            "Security Analysis",
            e
        )

        return {
            "security_analysis": (
                f"ERROR: {str(e)}"
            )
        }
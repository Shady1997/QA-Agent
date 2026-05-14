import os
import re

from app.state import QAState
from app.jira.client import jira

from app.utils.logger import (
    log_step,
    log_success,
    log_error,
    Timer
)


PROJECT = os.getenv("JIRA_PROJECT")


# ---------------------------------------------------
# CLEAN SUMMARY
# ---------------------------------------------------

def clean_summary(text: str):

    first_line = text.split("\n")[0]

    first_line = re.sub(r"\s+", " ", first_line)

    first_line = first_line.replace("Title:", "")

    return first_line.strip()[:100]


# ---------------------------------------------------
# DETECT PRIORITY
# ---------------------------------------------------

def detect_priority(testcase: str):

    text = testcase.lower()

    if any(word in text for word in [
        "security",
        "payment",
        "authentication",
        "critical",
        "data loss"
    ]):
        return "Highest"

    if any(word in text for word in [
        "integration",
        "api",
        "regression"
    ]):
        return "High"

    return "Medium"


# ---------------------------------------------------
# PUBLISH JIRA
# ---------------------------------------------------

def publish_jira(state: QAState):

    try:

        with Timer("Jira Publishing"):

            log_step("Publishing Test Cases To Jira")

            test_cases = state.get(
                "test_cases",
                []
            )

            log_success(
                f"Received {len(test_cases)} "
                f"test cases"
            )

            created = []

            for index, testcase in enumerate(test_cases):

                try:

                    summary = clean_summary(testcase)

                    priority = detect_priority(testcase)

                    log_step(
                        f"Creating Jira Issue "
                        f"{index + 1}/{len(test_cases)}"
                    )

                    print(f"Summary: {summary}")

                    print(f"Priority: {priority}")

                    issue = jira.create_issue(
                        fields={
                            "project": {
                                "key": PROJECT
                            },
                            "summary": summary,
                            "description": testcase,
                            "issuetype": {
                                "name": "Task"
                            },
                            "priority": {
                                "name": priority
                            },
                            "labels": [
                                "AI_QA",
                                "Generated",
                                "AutomationCandidate"
                            ]
                        }
                    )

                    created.append(issue.key)

                    log_success(
                        f"Created Jira issue: "
                        f"{issue.key}"
                    )

                except Exception as e:

                    log_error(
                        f"Jira Issue {index + 1}",
                        e
                    )

            log_success(
                f"Total Jira issues created: "
                f"{len(created)}"
            )

            return {
                "jira_keys": created
            }

    except Exception as e:

        log_error(
            "Jira Publishing",
            e
        )

        return {
            "jira_keys": []
        }
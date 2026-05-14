import sys
import time

from app.converters.convert_to_md import process_resources
from app.rag.ingest import ingest_documents
from app.graph import graph

from app.utils.logger import (
    log_step,
    log_error
)


def main():

    start = time.time()

    print("=" * 60)
    print("AI QA AGENT STARTED")
    print("=" * 60)

    # ---------------------------------
    # CLI Arguments
    # ---------------------------------

    args = sys.argv[1:]

    force_rebuild = "--rebuild" in args

    selected_agents = [
        arg for arg in args
        if not arg.startswith("--")
    ]

    # ---------------------------------
    # STEP 1 — Convert Resources
    # ---------------------------------

    log_step("STEP 1 — Converting Resources")

    process_resources()

    # ---------------------------------
    # STEP 2 — Vector Database
    # ---------------------------------

    log_step("STEP 2 — Preparing Vector Database")

    ingest_documents(
        force_rebuild=force_rebuild
    )

    # ---------------------------------
    # STEP 3 — Workflow
    # ---------------------------------

    log_step("STEP 3 — Running QA Workflow")

    print(
        f"\nSelected Agents: "
        f"{selected_agents if selected_agents else 'ALL'}"
    )

    result = graph.invoke({
        "selected_agents": selected_agents
    })

    # ---------------------------------
    # STEP 4 — Final Summary
    # ---------------------------------

    log_step("QA WORKFLOW COMPLETED")

    jira_keys = result.get("jira_keys", [])

    print(f"\nCreated Jira Tickets: {len(jira_keys)}")

    for key in jira_keys:
        print(f"- {key}")

    elapsed = round(time.time() - start, 2)

    print(f"\nExecution Time: {elapsed} sec")

    print("\nDONE")


if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nExecution interrupted by user.")

    except Exception as e:

        log_error("MAIN", e)
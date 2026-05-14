from app.utils.logger import log_agent_skip


def should_run_agent(
    state,
    agent_name: str,
    next_node: str,
    skip_node: str
):

    selected = state.get("selected_agents", [])

    # Run all
    if not selected:
        return next_node

    if agent_name in selected:
        return next_node

    log_agent_skip(agent_name)

    return skip_node
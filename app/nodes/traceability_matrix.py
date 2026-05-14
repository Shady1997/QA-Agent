from app.state import QAState


def traceability_matrix(state: QAState):

    matrix = []

    scenarios = state.get("scenarios", [])
    tests = state.get("test_cases", [])

    for scenario in scenarios:

        linked_tests = []

        scenario_id = scenario.split("\n")[0]

        for test in tests:

            if scenario_id in test:

                linked_tests.append(test)

        matrix.append({
            "scenario": scenario,
            "tests": linked_tests
        })

    return {
        "traceability": matrix
    }
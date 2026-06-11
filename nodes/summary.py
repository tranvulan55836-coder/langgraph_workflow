def summary_node(state):

    final_answer = f"""
    最终报告

    PLAN:
    {state.get("plan", "")}

    ANALYSIS:
    {state.get("analysis", "")}
    """

    return {
        "final_answer": final_answer
    }
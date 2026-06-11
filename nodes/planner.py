def planner_node(state):
    query = state["query"]

    plan = f"""
    用户问题：
    {query}

    执行步骤：
    1. 搜索信息
    2. 分析结果
    3. 输出总结
    """

    return {
        "plan": plan
    }
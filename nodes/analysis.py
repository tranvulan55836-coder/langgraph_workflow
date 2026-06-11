def analysis_node(state):
    search_result = state["search_result"]

    analysis = f"""
    分析结果：

    1. OpenAI技术领先
    2. 市场竞争加剧
    3. 商业化能力增强

    原始信息：
    {search_result}
    """

    return {
        "analysis": analysis
    }
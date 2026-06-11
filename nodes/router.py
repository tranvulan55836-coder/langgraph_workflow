def router_node(state):
    query = state["query"]

    if "新闻" in query or "分析" in query:
        return {
            "route": "search"
        }

    return {
        "route": "summary"
    }
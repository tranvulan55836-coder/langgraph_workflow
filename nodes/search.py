from tools.search_tool import fake_search


def search_node(state):
    query = state["query"]

    result = fake_search(query)

    return {
        "search_result": result
    }
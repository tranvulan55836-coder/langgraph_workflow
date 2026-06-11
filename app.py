from graph import graph


query = """
帮我分析OpenAI最近新闻
"""

result = graph.invoke({
    "query": query
})

print("\n========== FINAL ANSWER ==========\n")

print(result["final_answer"])
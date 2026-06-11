from typing import TypedDict

from langgraph.graph import StateGraph, END

from nodes.planner import planner_node
from nodes.router import router_node
from nodes.search import search_node
from nodes.analysis import analysis_node
from nodes.summary import summary_node


class WorkflowState(TypedDict):
    query: str
    plan: str
    route: str
    search_result: str
    analysis: str
    final_answer: str


workflow = StateGraph(WorkflowState)

# 添加节点
workflow.add_node("planner", planner_node)
workflow.add_node("router", router_node)
workflow.add_node("search", search_node)
workflow.add_node("analysis", analysis_node)
workflow.add_node("summary", summary_node)

# 设置入口
workflow.set_entry_point("planner")

# 添加边
workflow.add_edge("planner", "router")

# 条件边
workflow.add_conditional_edges(
    "router",
    lambda state: state["route"],
    {
        "search": "search",
        "summary": "summary"
    }
)

workflow.add_edge("search", "analysis")
workflow.add_edge("analysis", "summary")

workflow.add_edge("summary", END)

graph = workflow.compile()
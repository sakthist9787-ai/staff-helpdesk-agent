"""Step 2: a LangGraph agent that lets a local model choose the tool."""

from langchain_core.messages import SystemMessage
from langchain_ollama import ChatOllama
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from tools import create_ticket, find_contact, search_handbook

TOOLS = [search_handbook, create_ticket, find_contact]

RULES = SystemMessage(
    "You are a school staff help desk. "
    "Policy questions: use search_handbook with one word, such as sick, pickup, "
    "arrival or playground. "
    "If something is broken, down or not working (projector, wifi, printer), "
    "use create_ticket. Use find_contact only when asked who or how to contact. "
     "Who to contact: use find_contact. team='it' for the IT department "
    "(computers, projectors, wifi), team='nurse' for health, "
    "team='office' for anything else. "
     "Only use a tool for school policies, broken equipment or contacts. "
    "For any other topic, do not call a tool. Reply: I cannot help with that."
)

model = ChatOllama(model="llama3.2", temperature=0).bind_tools(TOOLS)


def assistant(state: MessagesState):
    return {"messages": [model.invoke([RULES] + state["messages"])]}


graph = StateGraph(MessagesState)
graph.add_node("assistant", assistant)
graph.add_node("tools", ToolNode(TOOLS))
graph.add_edge(START, "assistant")
graph.add_conditional_edges("assistant", tools_condition)  # tool call or finish
graph.add_edge("tools", END)
app = graph.compile()

if __name__ == "__main__":
    question = input("How can I help? ")
    result = app.invoke({"messages": [("user", question)]})
    for message in result["messages"]:
        message.pretty_print()

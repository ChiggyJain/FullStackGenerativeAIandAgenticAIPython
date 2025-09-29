
from typing_extensions import TypedDict
from typing import Optional, Literal
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()

### llm model
llmModel = init_chat_model(
    model="gpt-4.1-mini",
    model_provider="openai"
)

### defined state-data
class State(TypedDict):
    user_query:str
    llm_output:Optional[str]
    is_good:Optional[bool]

### defined node as function like
def chatbotNode(state:State):
    print(f"We are inside chatbot-node and given-state: {state}")
    llmResponse = llmModel.invoke(state.get("user_query"))
    print(f"LLM-Response printed in chatbot-node: {llmResponse.content}")
    state["llm_output"] = llmResponse.content
    return state

def evaluateNode(state:State) -> Literal["chatbotGeminiNode", "endNode"]:
    print(f"We are inside evaluate-node and given-state: {state}")
    if True:
        return "endNode"
    else:
        return "chatbotGeminiNode"

def chatbotGeminiNode(state:State):
    print(f"We are inside chatbot-gemini-node and given-state: {state}")
    llmResponse = llmModel.invoke(state.get("user_query"))
    print(f"LLM-Response printed in chatbot-node: {llmResponse.content}")
    state["llm_output"] = llmResponse.content
    return state

def endNode(state:State):
    print(f"We are inside end-node")
    return state

### graph builder is initialized
graph_builder = StateGraph(State)

### adding node-name and node-code to graph-builder
graph_builder.add_node("chatbotNode", chatbotNode)
graph_builder.add_node("chatbotGeminiNode", chatbotGeminiNode)
#graph_builder.add_node("evaluateNode", evaluateNode)
graph_builder.add_node("endNode", endNode)

### adding edges to graph-builder via created nodes
graph_builder.add_edge(START, "chatbotNode")
graph_builder.add_conditional_edges(
    "chatbotNode",
    evaluateNode,
    {"chatbotGeminiNode":"chatbotGeminiNode", "endNode":"endNode"}
)
graph_builder.add_edge("chatbotGeminiNode", "endNode")
graph_builder.add_edge("endNode", END)

### compile the builded-graph
compiledGraph = graph_builder.compile()

### invoke the compiled-graph
### and here state-data is not persistent and checkpointing is not implemented
### when we rerun same-application with different state-data then data is not persistent
final_updated_state_from_invoked_graph = compiledGraph.invoke(State({"user_query":"Addition of two numbers: 11, 12"}))
print(f"Final updated state from invoked graph: {final_updated_state_from_invoked_graph}")







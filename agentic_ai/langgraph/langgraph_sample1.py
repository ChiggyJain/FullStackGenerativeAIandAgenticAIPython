
from typing import Annotated
from unicodedata import name
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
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
    messages: Annotated[list, add_messages]

### defined node as function like
def chatbotNode(state:State):
    print(f"We are inside chatbot-node and given-state: {state}")
    llmResponse = llmModel.invoke(state.get("messages"))
    print(f"LLM-Response printed in chatbot-node: {llmResponse.content}")
    return {
        "messages" : [f"Hi, This llm-response-messages {llmResponse.content} is from the chatbot-node"]
    }
def sampleNode(state:State):
    print(f"We are inside sample-node and given-state: {state}")
    return {
        "messages" : ["Hi, This messages is from the sampleNode-node"]
    }

### graph builder is initialized
graph_builder = StateGraph(State)

### adding node-name and node-code to graph-builder
graph_builder.add_node("chatbotNode", chatbotNode)
graph_builder.add_node("sampleNode", sampleNode)

### adding edges to graph-builder via created nodes
### (START) -> chatbotNode -> sampleNode -> END
graph_builder.add_edge(START, "chatbotNode")
graph_builder.add_edge("chatbotNode", "sampleNode")
graph_builder.add_edge("sampleNode", END)

### compile the builded-graph
compiledGraph = graph_builder.compile()

### invoke the compiled-graph
### and here state-data is not persistent and checkpointing is not implemented
### when we rerun same-application with different state-data then data is not persistent
final_updated_state_from_invoked_graph = compiledGraph.invoke(State({"messages":["Hey There!"]}))
print(f"Final updated state from invoked graph: {final_updated_state_from_invoked_graph}")







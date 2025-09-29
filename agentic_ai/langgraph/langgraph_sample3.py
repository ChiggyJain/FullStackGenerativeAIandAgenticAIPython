
from typing import Annotated
from typing_extensions import TypedDict
from typing import Optional
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.mongodb import MongoDBSaver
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
        "messages" : [f"Hi, This llm-response-messages: {llmResponse.content} from the chatbot-node"]
    }
def endNode(state:State):
    print(f"We are inside end-node")
    return state

### graph builder is initialized
graph_builder = StateGraph(State)

### adding node-name and node-code to graph-builder
graph_builder.add_node("chatbotNode", chatbotNode)
graph_builder.add_node("endNode", endNode)

### adding edges to graph-builder via created nodes
graph_builder.add_edge(START, "chatbotNode")
graph_builder.add_edge("chatbotNode", "endNode")

### compile the builded-graph with checkpointer memory
def compiledGraphWithCheckPointer(mongodbConnAsCheckPointer):
    compiledGraph = graph_builder.compile(checkpointer=mongodbConnAsCheckPointer)
    return compiledGraph

MONGO_DB_URI = "mongodb://admin:admin@localhost:27017"
with MongoDBSaver.from_conn_string(MONGO_DB_URI) as checkpointer:
    compiledGraph = compiledGraphWithCheckPointer(checkpointer)
    ### below given config, context-window data will be stored into given thread-id details
    ### We can give any name to thread-id as per our choice
    config = {
        "configurable": {
            "thread_id": "Test1"
            #"thread_id": "Test2"
        }
    }
    ### invoke the compiled-graph-with-checkpointer-concept
    for chunk in compiledGraph.stream(
        State({"messages":["Hey, What is my name?"]}),
        config,
        stream_mode="values"
    ):
        chunk["messages"][-1].pretty_print()


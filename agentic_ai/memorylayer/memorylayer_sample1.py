
import json
from mem0 import Memory
from openai import  OpenAI
from dotenv import load_dotenv
import os
load_dotenv()

### this script is not solved
### memory is not adding to qdrant-db via mem0 concept

### openai client
client = OpenAI()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

### config details for mem0
config = {

    ### version is related to memO config
    "version" : "v1.1",

    ### text-embedding model provider
    "embedder" : {
        "provider" : "openai",
        "config" : {
            "model" : "text-embedding-3-small",
            "api_key" : OPENAI_API_KEY
        }
    },

    ### llm-model provider
    "llm" :{
        "provider" : "openai",
        "config" : {
            "model" : "gpt-4.1",
            "api_key" : OPENAI_API_KEY
        }
    },

    ### storing messages history into qdrant vector db
    "vector_store": {
        "provider" : "qdrant",
        "config" : {
            "url" : "http://localhost:6333",
            "port" : "6333"
        },
        "collection_name": "memorylayer_sample1"
    },

    ### storing messages history into graph db
    "graph_store": {
        "provider" : "neo4j",
        "config" : {
            "url" : "neo4j+s://d534abb1.databases.neo4j.io",
            "username" : "neo4j",
            "password" : "7RMA1tqRKpooEy3PAQnf8UVgiTCByssKMaz1lVbLkr4"
        }
    }

}

### memory client initialize from given config details
memoryClient = Memory.from_config(config)

while True:

    ### taking user input query
    userQuery = input("Ask anything:")
    ### searching relevant memory-history-data via given user input query from vector db as qdrant
    searched_memory = memoryClient.search(user_id="Test1", query=userQuery)
    print(f"Searched-Memory-Response: {searched_memory}")
    memories = [f"ID: {eachMem.get('id')}\nMemory: {eachMem.get('memory')}" for eachMem in searched_memory if isinstance(eachMem, dict)]
    ### passing founded relevant memory-history-data to the system prompt
    SYSTEM_PROMPT = f"""
        Here is the context about the user information:
        {json.dumps(memories)}
    """
    ### llm model api calling
    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role":"user",
                "content" : userQuery
            }
        ]
    )
    llmResponse = response.choices[0].message.content
    print(f"LLM-Response: {llmResponse}")
    ### storing llm response into qdrant vector db via mem0 as memory-history concept
    stored_memory_rsp = memoryClient.add(
        user_id="Test1",
        messages=[
            {
                "role":"user",
                "content" : userQuery
            },
            {
                "role":"assistant",
                "content" : llmResponse
            }
        ]
    )
    print(f"Memory have been saved response: {stored_memory_rsp}")










from dotenv import load_dotenv
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI
load_dotenv()

while True:
    ### vector embedding model
    embedding_model = OpenAIEmbeddings(
        model="text-embedding-3-large"
    )
    vector_db = QdrantVectorStore.from_existing_collection(
        embedding=embedding_model,
        url="http://localhost:6333",
        collection_name="learning_rag"
    )
    ### taking user input query
    userInputQuery = input("Ask anything: ")
    ### similarity chunks found from vector db
    search_results = vector_db.similarity_search(query=userInputQuery)
    ### preparing context content window
    context_window = "\n\n\n".join([f"Page Content: {result.page_content}\n Page Number: {result.metadata['page_label']}\nFile Location:{result.metadata['source']}" for result in search_results])
    ### print(context_window)
    ### LLM system prompts
    SYSTEM_PROMPTS_STR = f"""
        You are a helpful AI assistant who answer user query based on the available
        context retrieved from a PDF file along with page_contents and page number.
        
        Context: {context_window}
    """
    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role":"system", "content":context_window},
            {"role": "user", "content": userInputQuery}
        ]
    )
    rawOutput = response.choices[0].message.content
    print(f"LLM Response: {rawOutput}")












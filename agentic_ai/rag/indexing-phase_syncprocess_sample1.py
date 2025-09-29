
from dotenv import load_dotenv
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
load_dotenv()

### file-path-url
filePath = Path(__file__).parent/"NodeJsStudyMaterial.pdf"

### load this file in python program
loader = PyPDFLoader(file_path=filePath)
docs = loader.load()
print("Document is loaded")

### split the docs into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=400
)
chunks = text_splitter.split_documents(documents=docs)
print("Document is splitted into chunks")

### vector embedding model
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

### storing embedding into vector db
vector_stored = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

print("Indexing phase of document is done")







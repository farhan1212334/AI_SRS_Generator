from langchain_community.document_loaders import TextLoader
try:
  from langchain_text_splitters import RecursiveCharacterTextSplitter
except ImportError:
    RecursiveCharacterTextSplitter = None
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings

# Load text files
files = [
    "data/IEEE_SRS.txt",
    "data/UML_Guide.txt",
    "data/Software_Engineering.txt"
]

documents = []

for file in files:
    loader = TextLoader(file, encoding="utf-8")
    documents.extend(loader.load())

# Split documents into chunks
texts = []
if RecursiveCharacterTextSplitter is not None:
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = text_splitter.split_documents(documents)
    texts = [chunk.page_content for chunk in chunks]
else:
    for doc in documents:
        text = getattr(doc, "page_content", str(doc))
        start = 0
        while start < len(text):
            end = min(start + 1000, len(text))
            texts.append(text[start:end])
            if end == len(text):
                break
            start += 800
    print("langchain.text_splitter import failed; using fallback text splitter.")

# Create embeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Store in ChromaDB
vectorstore = Chroma.from_texts(
    texts,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

print("Vector database created successfully.")
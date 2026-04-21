import langchain
from langchain_community.document_loaders import(
    PyPDFLoader,
    PDFMinerLoader,
    PyMuPDFLoader,
    UnstructuredPDFLoader,
)
print("PYPDFLoader initialized")
try:
    loader = PyPDFLoader("D:\\RAG\\Langchain_Practice\\Documents\\PDF\\GeM-Bidding-9141933.pdf")
    documents = loader.load()
    print(documents)
except Exception as e:
    print(f"Error loading PDF with PyPDFLoader: {e}")

import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from pinecone import Pinecone
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from uuid import uuid4

pc = Pinecone()
    
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

pinecone_index = pc.Index(name=os.environ.get("PINECONE_INDEX"))
    
vector_store = PineconeVectorStore(index=pinecone_index, embedding=embeddings)

def prepare_index_document(file_path):
    loader = PyPDFLoader(file_path, mode='single')
    documents = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    texts = text_splitter.split_text(documents[0].page_content)
    
    documents = [Document(page_content=chunk, metadata=documents[0].metadata) for chunk in texts]
    
    uuids = [str(uuid4()) for _ in range(len(documents))]
    
    vector_store.add_documents(documents=documents, ids=uuids)
    
    return True 
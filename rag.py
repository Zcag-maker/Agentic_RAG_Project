import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / '.env')

def load_documents(include_extension=True):
    docs = []
    for path in sorted((ROOT / 'crew_data').rglob('*')):
        if not path.is_file() or (not include_extension and 'extension' in path.parts):
            continue
        source = path.relative_to(ROOT).as_posix()
        if path.suffix.lower() in ('.txt', '.md'):
            docs.append(Document(page_content=path.read_text(encoding='utf-8'), metadata={'source': source}))
        elif path.suffix.lower() == '.pdf':
            for i, page in enumerate(PdfReader(path).pages):
                text = page.extract_text() or ''
                if text.strip():
                    docs.append(Document(page_content=text, metadata={'source': f'{source}#page={i+1}'}))
    if not docs:
        raise ValueError('No readable documents found in crew_data')
    return docs

def get_embeddings():
    return HuggingFaceEmbeddings(model_name=os.getenv('EMBEDDING_MODEL', 'sentence-transformers/all-MiniLM-L6-v2'), encode_kwargs={'normalize_embeddings': True})

def build_index(include_extension=True, chunk_size=400, overlap=60, embeddings=None):
    if not 0 <= overlap < chunk_size:
        raise ValueError('Overlap must be smaller than chunk size')
    chunks = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=overlap).split_documents(load_documents(include_extension))
    for i, chunk in enumerate(chunks):
        chunk.metadata['chunk'] = i
    return FAISS.from_documents(chunks, embeddings or get_embeddings()), chunks

def retrieve(store, query, k=4):
    return [{'source': d.metadata['source'], 'chunk': d.metadata['chunk'], 'text': d.page_content, 'distance': float(s)} for d,s in store.similarity_search_with_score(query, k=k)]

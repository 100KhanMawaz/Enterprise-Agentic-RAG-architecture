from app.services.ingestion import load_file,chunk_documents
from pathlib import Path

docs = load_file(Path("/workspaces/Enterprise-Agentic-RAG-architecture/data/sample_kb/company_it_handbook.md"))

print(len(docs[0].page_content))

chunked_docs = chunk_documents(docs)

print(f" number of chunks : {len(chunked_docs)}")
print(f" lengths of chunks : {len(chunked_docs[0].page_content)}")
from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2] #BASE_DIR = Path(__file__).resolve() will give us complete path of current file .parents[0] will give us parent directory of this file which is core and .parents[1] will give us parent of parent directory which is app and .parents[2] will give us parent of parent of parent directory which is Enterprise-Agentic-RAG-architecture 

print("Path is : ", BASE_DIR)

class Settings(BaseSettings):
    app_name: str = "Enterprise IT support Agentic RAG copilot"
    openai_api_key: str = ""
    tavily_api_key: str = ""
    groq_api_key: str = ""
    pinecone_api_key: str = ""
    pinecone_index_name: str = "fde-it-support-rag"
    pinecone_namespace: str = "company-it-kb"
    openai_model: str = "gpt-4o-mini"
    embedding_model: str = "text-embedding-3-small"
    top_k: int = 4
    max_retries: int = 1
    admin_api_key: str = "we-will-change-it"
    audit_db_path: str = str(BASE_DIR / "data" / "audit.db") # will be on cloud in production
    upload_dir: str = str(BASE_DIR / "uploads") # will be on cloud in production
    sample_kb_dir: str = str(BASE_DIR / "data" / "sample_kb")

    model_config = SettingsConfigDict(env_file=str(BASE_DIR / ".env"),extra="ignore") # whatever things we kept empty above it will get it from this env_files

@lru_cache  # @lru_cache is a decorator that caches result of a function so that it does not need execute the function repeatedly . LRU = Least Recently Used 
def get_settings() -> Settings:
    return Settings()
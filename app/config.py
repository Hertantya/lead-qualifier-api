"""App configuration, read from environment variables. Never hardcode secrets here."""
import os

from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.environ.get("OPENAI_BASE_URL") or None
OPENAI_MODEL = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
OPENAI_EMBEDDING_MODEL = os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
EMBEDDING_DIM = int(os.environ.get("EMBEDDING_DIM") or 1536)  # must match the embedding model
DATABASE_URL = os.environ.get(
    "DATABASE_URL", "postgresql://vault:vault@localhost:5432/leadqualifier"
)

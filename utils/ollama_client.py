# utils/ollama_client.py
import requests

OLLAMA_BASE = "http://localhost:11434"
DEFAULT_OLLAMA_MODEL = "gemma3:latest"


def check_ollama_running() -> bool:
    """Returns True if OLLAMA server is running."""
    try:
        response = requests.get(f"{OLLAMA_BASE}/api/tags", timeout=3)
        return response.status_code == 200
    except Exception:
        return False


def list_models() -> list:
    """Returns list of locally available OLLAMA model names."""
    try:
        response = requests.get(f"{OLLAMA_BASE}/api/tags", timeout=5)
        data = response.json()
        return [m["name"] for m in data.get("models", [])]
    except Exception:
        return []


def check_model_available(model_name: str = DEFAULT_OLLAMA_MODEL) -> bool:
    """Check if a specific model is available."""
    models = list_models()
    return any(model_name in m for m in models)

# rag/embedder.py
"""
Handles document embedding and ChromaDB operations.
All operations are fully offline after initial model download.
"""

import os

import chromadb
from sentence_transformers import SentenceTransformer

REMOTE_MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
LOCAL_MODEL_DIR = os.path.join(os.path.dirname(__file__), "model", "paraphrase-multilingual-MiniLM-L12-v2")
CHROMA_PATH = os.path.join(os.path.dirname(__file__), "..", "chroma_store")
KB_PATH = os.path.join(os.path.dirname(__file__), "knowledge_base")
COLLECTION_NAME = "anuradhapura_kb"

_model = None
_collection = None


def get_model():
    global _model
    if _model is None:
        print("[RAG] Loading embedding model...")
        try:
            if os.path.isdir(LOCAL_MODEL_DIR):
                _model = SentenceTransformer(LOCAL_MODEL_DIR, local_files_only=True)
            else:
                _model = SentenceTransformer(REMOTE_MODEL_NAME, local_files_only=True)
            print("[RAG] Model loaded.")
        except Exception as e:
            msg = str(e)
            if (
                "Unrecognized processing class" in msg
                or "Cannot send a request, as the client has been closed" in msg
                or "getaddrinfo failed" in msg
                or "No such file or directory" in msg
                or "Unable to find model" in msg
                or "Could not locate" in msg
            ):
                raise RuntimeError(
                    "Embedding model is not available offline. Run 'python setup.py' with internet connection first, "
                    "then run the app again."
                ) from e
            raise
    return _model


def prepare_local_model():
    """Download and save the embedding model locally for offline use."""
    if os.path.isdir(LOCAL_MODEL_DIR):
        print(f"[RAG] Local model already exists at {LOCAL_MODEL_DIR}")
        return LOCAL_MODEL_DIR

    print("[RAG] Downloading embedding model for offline use...")
    model = SentenceTransformer(REMOTE_MODEL_NAME)
    os.makedirs(LOCAL_MODEL_DIR, exist_ok=True)
    model.save(LOCAL_MODEL_DIR)
    print(f"[RAG] Embedding model saved locally at {LOCAL_MODEL_DIR}")
    return LOCAL_MODEL_DIR


def get_collection():
    global _collection
    if _collection is None:
        client = chromadb.PersistentClient(path=CHROMA_PATH)
        _collection = client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"},
        )
    return _collection


def embed_knowledge_base():
    """
    Reads all .txt files from the knowledge base folder,
    embeds them, and stores in ChromaDB. Safe to call multiple times
    (skips already-indexed documents).
    """
    model = get_model()
    collection = get_collection()
    existing_ids = set(collection.get().get("ids", []))

    txt_files = [f for f in os.listdir(KB_PATH) if f.endswith(".txt")]
    added = 0

    for fname in txt_files:
        doc_id = fname.replace(".txt", "")

        fpath = os.path.join(KB_PATH, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            text = f.read()

        # Split into chunks of around 500 characters with overlap.
        chunks = chunk_text(text, chunk_size=500, overlap=50)
        for i, chunk in enumerate(chunks):
            chunk_id = f"{doc_id}_chunk_{i}"
            if chunk_id in existing_ids:
                continue
            embedding = model.encode(chunk).tolist()
            collection.add(
                documents=[chunk],
                embeddings=[embedding],
                ids=[chunk_id],
                metadatas=[{"source": fname, "chunk": i}],
            )
            added += 1

    print(f"[RAG] Knowledge base indexed. {added} new chunks added.")
    return added


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list:
    """Split text into overlapping chunks."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


def retrieve(query: str, n_results: int = 4) -> list:
    """
    Embed the query and retrieve top-n relevant passages.
    Returns a list of text dicts.
    """
    try:
        model = get_model()
    except RuntimeError as e:
        print(f"[RAG] WARNING: {e}")
        return []

    collection = get_collection()

    query_embedding = model.encode(query).tolist()
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        include=["documents", "metadatas", "distances"],
    )

    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    retrieved = []
    for doc, meta, dist in zip(docs, metas, distances):
        retrieved.append(
            {
                "text": doc,
                "source": meta.get("source", "unknown"),
                "relevance_score": round(1 - dist, 3),
            }
        )

    return retrieved

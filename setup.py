# setup.py
"""
One-time setup script. Run this before launching the Streamlit app.
This downloads models and initializes the knowledge base.
"""

print("=" * 60)
print("SINHALA HISTORY SCORER - ONE-TIME SETUP")
print("=" * 60)

print("\n[1/3] Downloading multilingual embedding model...")
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
print("      Embedding model ready.")

print("\n[2/3] Building OWL ontology...")
from ontology.builder import build_ontology

build_ontology()
print("      Ontology built and saved.")

print("\n[3/3] Embedding knowledge base into ChromaDB...")
from rag.embedder import embed_knowledge_base

embed_knowledge_base()
print("      Knowledge base indexed.")

print("\n" + "=" * 60)
print("SETUP COMPLETE. You can now run: python -m streamlit run app.py")
print("Make sure OLLAMA is running: ollama serve")
print("Make sure gemma4:e4b is pulled: ollama pull gemma4:e4b")
print("=" * 60)

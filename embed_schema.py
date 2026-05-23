import chromadb
from sentence_transformers import SentenceTransformer
from schema_descriptions import schema_docs

# Initialize ChromaDB - persists to disk
client = chromadb.PersistentClient(path="vector_store")

# Delete collection if exists (clean start)
try:
    client.delete_collection("schema")
except:
    pass

# Create collection
collection = client.create_collection("schema")

# Load embedding model (runs locally, no API needed)
print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")
print("Model loaded!")

# Embed and store each schema document
print("\nEmbedding schema documents...")
for doc in schema_docs:
    embedding = model.encode(doc["text"]).tolist()
    collection.add(
        ids=[doc["id"]],
        embeddings=[embedding],
        documents=[doc["text"]]
    )
    print(f"✅ Embedded: {doc['id']}")

print(f"\n🎉 Done! {len(schema_docs)} documents embedded into ChromaDB")

# Quick test
print("\n--- Testing retrieval ---")
test_query = "which category makes the most revenue?"
test_embedding = model.encode(test_query).tolist()
results = collection.query(
    query_embeddings=[test_embedding],
    n_results=2
)
print(f"Query: '{test_query}'")
print(f"Top match: {results['ids'][0][0]}")
print(f"Second match: {results['ids'][0][1]}")
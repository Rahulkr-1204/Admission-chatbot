
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["niaa_admission"]
collection = db["knowledge_chunks"]

print("Total documents:", collection.count_documents({}))

for doc in collection.find({}, {"text": 1, "embedding": 1, "source_file": 1}).limit(5):
    print("\nSource:", doc.get("source_file"))
    print("Text:", doc.get("text", "")[:150])
    embedding = doc.get("embedding")
    print("Embedding exists:", embedding is not None)
    if embedding:
        print("Embedding dimensions:", len(embedding))

client.close()

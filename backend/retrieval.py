
import os
from dotenv import load_dotenv
from pymongo import MongoClient
from embeddings import embed_text

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)
db = client["niaa_admission"]
knowledge_collection = db["knowledge_chunks"]

INDEX_NAME = "niaa_vector_index"


def retrieve_context(question, limit=3):
    # Convert the user's question into an embedding
    query_vector = embed_text(
        question,
        task_type="RETRIEVAL_QUERY"
    )

    # Search for semantically similar chunks
    pipeline = [
        {
            "$vectorSearch": {
                "index": INDEX_NAME,
                "path": "embedding",
                "queryVector": query_vector,
                "numCandidates": 20,
                "limit": limit
            }
        },
        {
            "$project": {
                "_id": 0,
                "text": 1,
                "source_file": 1,
                "chunk_index": 1,
                "score": {
                    "$meta": "vectorSearchScore"
                }
            }
        }
    ]

    results = list(knowledge_collection.aggregate(pipeline))

    return results

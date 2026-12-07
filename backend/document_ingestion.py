
from pathlib import Path
from datetime import datetime, timezone

from pymongo import MongoClient
from dotenv import load_dotenv
import os

from document_reader import read_document
from chunker import chunk_text
from embeddings import embed_text


# Load environment variables
load_dotenv()

# Connect to MongoDB
MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)
db = client["niaa_admission"]

# Collection for storing document chunks
knowledge_collection = db["knowledge_chunks"]

# Knowledge base folder
knowledge_folder = Path("knowledge_base")

SUPPORTED_FILES = {".pdf", ".docx", ".txt"}


def ingest_document(file_path):
    file_path = Path(file_path)

    print(f"\nProcessing: {file_path.name}")

    # Step 1: Extract text
    text = read_document(file_path)

    if not text.strip():
        print("No text found. Skipping file.")
        return

    # Step 2: Split text into chunks
    chunks = chunk_text(text)

    print(f"Chunks created: {len(chunks)}")

    # Remove previously stored chunks for this file
    knowledge_collection.delete_many({
        "source_file": file_path.name
    })

    # Step 3: Generate embedding for each chunk
    documents = []

    for index, chunk in enumerate(chunks):
        print(f"Generating embedding {index + 1}/{len(chunks)}")

        vector = embed_text(
            chunk,
            task_type="RETRIEVAL_DOCUMENT"
        )

        document = {
            "source_file": file_path.name,
            "chunk_index": index,
            "text": chunk,
            "embedding": vector,
            "ingested_at": datetime.now(timezone.utc)
        }

        documents.append(document)

    # Step 4: Store all chunks in MongoDB
    if documents:
        knowledge_collection.insert_many(documents)

    print(f"Successfully stored {len(documents)} chunks!")


def ingest_all_documents():
    files = [
        file_path
        for file_path in knowledge_folder.iterdir()
        if file_path.is_file()
        and file_path.suffix.lower() in SUPPORTED_FILES
    ]

    if not files:
        print("No supported documents found.")
        return

    print(f"Found {len(files)} documents.")

    for file_path in files:
        try:
            ingest_document(file_path)
        except Exception as error:
            print(f"Failed to process {file_path.name}: {error}")


if __name__ == "__main__":
    ingest_all_documents()
    client.close()

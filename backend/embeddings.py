
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

# Read Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def embed_text(text, task_type="RETRIEVAL_DOCUMENT"):
    """
    Convert text into a numerical embedding vector.

    task_type:
        RETRIEVAL_DOCUMENT -> for document chunks
        RETRIEVAL_QUERY  -> for user questions
    """

    if not text or not text.strip():
        raise ValueError("Text cannot be empty")

    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=768
        )
    )

    # Extract the vector from the API response
    embedding = response.embeddings[0].values

    return embedding

from embeddings import embed_text

text = "Students can apply for undergraduate admission by meeting the eligibility criteria."

try:
    vector = embed_text(text)

    print("Embedding generated successfully!")
    print("Vector dimensions:", len(vector))
    print("First 5 values:", vector[:5])

except Exception as error:
    print("Embedding failed!")
    print("Error:", error)
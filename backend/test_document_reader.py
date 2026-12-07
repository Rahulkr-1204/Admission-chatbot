
from pathlib import Path
from document_reader import read_document

# Location of our sample documents
knowledge_folder = Path("knowledge_base")

files = [
    "sample.txt",
    "sample.docx",
    "sample.pdf"
]

for filename in files:
    file_path = knowledge_folder / filename

    print("\n" + "=" * 50)
    print(f"Testing: {filename}")
    print("=" * 50)

    try:
        extracted_text = read_document(file_path)

        if extracted_text:
            print("SUCCESS: Text extracted!")
            print(extracted_text[:500])
        else:
            print("WARNING: No text found in document.")

    except Exception as error:
        print(f"FAILED: {error}")


from chunker import chunk_text

# Sample long text
text = """
Admission to undergraduate programs requires students to meet
the eligibility criteria specified for each course. Students
must submit the required documents during the admission process.

The university offers multiple undergraduate programs.
Students should review course details before applying.

The admission office can help students with questions
about applications, fees, eligibility, and course selection.
""" * 20

# Split the text into chunks
chunks = chunk_text(text, chunk_size=300, overlap=50)

# Display results
print("Total characters:", len(text))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\n--- Chunk {i} ---")
    print(chunk)
    print("Chunk length:", len(chunk))

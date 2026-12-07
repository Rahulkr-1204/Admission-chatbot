
from retrieval import retrieve_context

question = "What are the tuition fees?"

results = retrieve_context(question)

print("\nQuestion:", question)
print("-" * 50)

if not results:
    print("No relevant documents found.")
else:
    for i, result in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("Source:", result.get("source_file"))
        print("Score:", result.get("score"))
        print("Content:", result.get("text"))


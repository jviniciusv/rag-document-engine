from src.ingestion.loader import load_pdf

file_path = "data/documents/brothers_karamazov.pdf"

documents = load_pdf(file_path)

print("PDF loaded successfully!")

print(f"\nTotal pages processed: {len(documents)}")

for document in documents[:2]:

    print("\n-------------")
    print("Source:", document["metadata"]["source"])
    print("Page:", document["metadata"]["page"])

    print("\nContent:")
    print(document["content"][:500])
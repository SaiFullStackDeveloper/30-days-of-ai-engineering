
def chunk_text(text, chunk_size=1000, overlap = 100):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)

        start = end - overlap  # Move the start index back by the overlap amount for the next chunk
    return chunks


# Testing purpose
from pdf_loader import extract_text_from_pdf
result = extract_text_from_pdf("../Documents/Machine-Learning-For-Absolute-Beginners.pdf")

for page in result:
    chunks = chunk_text(page['text'])

    print("Page : ", page['page'])
    print("Number of chunks : ", len(chunks))

    for i, chunk in enumerate(chunks):
        print(f"Chunk {i + 1} : ")  # Print the first 100 characters of each chunk
        print(chunk[:2000])
        break
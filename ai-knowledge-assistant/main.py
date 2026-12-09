from ingestion.pdf_loader import extract_text_from_pdf
import os

pdf_path = "Documents/Machine-Learning-For-Absolute-Beginners.pdf"

empty_pages = []  # List to store empty pages
if os.path.exists(pdf_path):
    pages = extract_text_from_pdf(pdf_path) 

    for page in pages:
        if not page['text'].strip():  # Check if the extracted text is empty (after stripping whitespace)
            print(f"Empty page detected at page number: {page['page']}")
            empty_pages.append(page['page']) 

        if page['text'].strip():  # Check if the extracted text is not empty
            print(f"\nPage : {page['page']}")
            print(page['text'][:500])  # Print the first 500 characters of the extracted text for each page

    if empty_pages:
        print(f"\nTotal empty pages detected: {len(empty_pages)}")
        print(f"Empty page numbers: {empty_pages}")
else :
    print("The specified PDF file does not exist.")
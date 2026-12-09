import fitz  # PyMuPDF library for working with PDF files

def extract_text_from_pdf(pdf_path):
    print(f"Extracting text from PDF: {pdf_path}")

    document = fitz.open(pdf_path)  # Open the PDF file
    pages = []

    for page_number, page in enumerate(document):
        text = page.get_text()  # Extract text from the current page
        pages.append({
            "page" : page_number + 1,
            "text" : text
       })  # Append the extracted text to the list
    document.close()  # Close the PDF file
    return pages
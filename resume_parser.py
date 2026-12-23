import fitz


def extract_resume_text(pdf_file):
    """
    Extract text from an uploaded PDF resume.
    """

    try:
        document = fitz.open(
            stream=pdf_file.read(),
            filetype="pdf"
        )

        extracted_text = ""

        for page in document:
            extracted_text += page.get_text()

        document.close()

        if not extracted_text.strip():
            return "No readable text found in this PDF."

        return extracted_text

    except Exception as error:
        return f"PDF extraction failed: {error}"

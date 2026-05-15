import pdfplumber
import fitz  # fallback

def extract_text(file):
    text = ""

    # Try pdfplumber
    try:
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += (page.extract_text() or "") + "\n"

        if text.strip():
            return text

    except:
        pass

    # Fallback → PyMuPDF
    try:
        pdf = fitz.open(stream=file.read(), filetype="pdf")
        for page in pdf:
            text += page.get_text()

        return text

    except Exception as e:
        return f"Error extracting text: {str(e)}"
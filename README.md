# pdf-docx

A small Streamlit application for converting documents between PDF and DOCX formats.

This project provides a simple web UI to upload documents, perform conversions, and download results. It is intended as a lightweight utility and not a full-featured production converter — complex layouts and advanced formatting may not be preserved perfectly.

**Table of contents**
- **Overview**
- **Features**
- **Supported conversions**
- **Installation**
- **Usage**
- **Limitations**
- **Development**
- **Contributing**
- **License & Contact**

**Overview**
- **Project:** `pdf-docx`
- **Type:** Streamlit web app
- **Purpose:** Convert files between PDF and DOCX formats with a minimal UI.

**Features**
- Simple drag-and-drop or file picker upload in the browser.
- Convert PDF → DOCX and DOCX → PDF (where implemented by the app).
- Download converted files directly from the browser.

**Supported conversions**
- PDF to DOCX (best-effort; text and simple layouts preserved in many cases).
- DOCX to PDF (basic documents supported).

If you need conversions for more complex documents (tables, multi-column layouts, forms, scanned images), expect differences in the converted output.

**Installation**
1. Clone the repository or download the project files.
2. Create and activate a Python virtual environment (recommended):

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1; # PowerShell
```

3. Install dependencies:

```
pip install -r requirements.txt
```

Requirements are listed in `requirements.txt`. This project uses `streamlit` and other conversion libraries as declared there.

**Usage**
1. Start the Streamlit app from the project root (where `app.py` lives):

```
streamlit run app.py
```

2. In your browser open the URL shown in the terminal (usually `http://localhost:8501`).
3. Use the provided UI to upload a file, select the desired conversion, and download the converted file.

**Limitations & Notes**
- The app is a utility and is not guaranteed to preserve advanced layout, fonts, or embedded objects.
- Performance depends on file size and available memory; very large files may fail or take time to process.
- OCR (scanned PDFs) is not guaranteed unless explicitly implemented in the project.

**Development**
- The app entry point is `app.py`.
- To iterate on the UI, modify `app.py`, then refresh the browser. Streamlit auto-reloads on save by default.
- Use a virtual environment to avoid dependency conflicts.

**Contributing**
- Contributions and improvements are welcome. Please open issues or pull requests on the repository.
- Suggested improvements: better layout handling, support for images/tables, adding OCR for scanned PDFs, tests, and CI.

**License & Contact**
- License: Not specified in this repository. Add a `LICENSE` file if you want to apply an open-source license (e.g., MIT).
- Maintainer: See repository owner for contact details.

---

If you'd like, I can also:
- Add example screenshots to the README.
- Add a `requirements.txt` review and pin versions.
- Add a recommended `LICENSE` (MIT) and a contribution guide.

Let me know which of those you'd like next.

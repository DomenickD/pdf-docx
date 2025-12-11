import streamlit as st
from pdf2docx import Converter
import os
import zipfile
import tempfile
from io import BytesIO


def convert_pdf_to_docx(uploaded_file):
    """
    Converts a single uploaded PDF file to DOCX format.
    Returns the binary content of the DOCX file.
    """
    # Create a temporary file for the input PDF
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_pdf:
        tmp_pdf.write(uploaded_file.getvalue())
        tmp_pdf_path = tmp_pdf.name

    # Create a path for the output DOCX
    tmp_docx_path = tmp_pdf_path.replace(".pdf", ".docx")

    try:
        # Perform the conversion
        cv = Converter(tmp_pdf_path)
        cv.convert(tmp_docx_path)
        cv.close()

        # Read the generated DOCX file into memory
        with open(tmp_docx_path, "rb") as f:
            docx_data = f.read()

        return docx_data, os.path.basename(tmp_docx_path)

    except Exception as e:
        st.error(f"Error converting {uploaded_file.name}: {e}")
        return None, None
    finally:
        # Cleanup temporary files
        if os.path.exists(tmp_pdf_path):
            os.remove(tmp_pdf_path)
        if os.path.exists(tmp_docx_path):
            os.remove(tmp_docx_path)


def main():
    st.set_page_config(page_title="PDF to DOCX Converter", layout="centered")

    st.title("PDF to DOCX Batch Converter")
    st.markdown("Upload one or multiple PDFs to convert them to Word documents.")

    # File Uploader
    uploaded_files = st.file_uploader(
        "Upload PDF files", type="pdf", accept_multiple_files=True
    )

    if uploaded_files:
        if st.button(f"Convert {len(uploaded_files)} File(s)"):

            # Container for the results
            converted_files = []

            # Progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()

            for i, pdf_file in enumerate(uploaded_files):
                status_text.text(f"Converting {pdf_file.name}...")

                docx_data, file_name = convert_pdf_to_docx(pdf_file)

                if docx_data:
                    converted_files.append((file_name, docx_data))

                # Update progress
                progress_bar.progress((i + 1) / len(uploaded_files))

            status_text.text("Conversion complete!")

            # Logic for handling downloads
            if converted_files:
                # If single file, offer direct download
                if len(converted_files) == 1:
                    name, data = converted_files[0]
                    st.download_button(
                        label=f"Download {name}",
                        data=data,
                        file_name=name,
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    )

                # If multiple files, create a ZIP archive
                else:
                    zip_buffer = BytesIO()
                    with zipfile.ZipFile(zip_buffer, "w") as zf:
                        for name, data in converted_files:
                            zf.writestr(name, data)

                    st.download_button(
                        label="Download All as ZIP",
                        data=zip_buffer.getvalue(),
                        file_name="converted_docs.zip",
                        mime="application/zip",
                    )


if __name__ == "__main__":
    main()

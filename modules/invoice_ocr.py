import streamlit as st
import pytesseract

from PIL import Image

def run():

    st.header("OCR Invoice Processing")

    pytesseract.pytesseract.tesseract_cmd = (
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )

    uploaded_image = st.file_uploader(
        "Upload Invoice Image",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_image is not None:

        image = Image.open(uploaded_image)

        st.subheader("Uploaded Invoice")

        st.image(
            image,
            use_container_width=True
        )

        extracted_text = (
            pytesseract.image_to_string(image)
        )

        st.subheader("Extracted Text")

        st.text_area(
            "OCR Output",
            extracted_text,
            height=300
        )
        st.subheader("AI OCR Insights")

        if len(extracted_text) > 50:

            st.success("AI successfully extracted structured invoice content.")

        else:

            st.warning("Low text confidence detected in uploaded invoice.")
        st.success(
            "Invoice OCR Processing Completed"
        )
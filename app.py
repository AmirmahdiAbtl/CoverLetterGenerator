import streamlit as st
from services.llm import generate_cover_letter
from services.latex import generate_latex_document, create_pdf_from_latex
st.set_page_config(
    page_title="Cover Letter Generator",
    page_icon=":memo:",
    layout="centered",
)
st.title("Cover Letter Generator")
st.write("Generate personalized cover letters using AI.")

try:
    with open("cover_letter_template.txt", "r") as file:
        cover_letter_template = file.read()
        with st.expander("Click here to view or modify the cover letter template"):
            cover_letter_template_input = st.text_area("Or modify the cover letter template:", value=cover_letter_template, height=400)
            if st.button("Save Template", type="primary", use_container_width=True):
                with open("cover_letter_template.txt", "w") as file:
                    file.write(cover_letter_template_input)
                st.success("Template saved!")
        job_description = st.text_area("Enter the job description or URL:", height=200)
except FileNotFoundError:
    cover_letter_template_input = st.text_area("There is no cover letter template available. Please enter your own:", value="", height=400)
    if st.button("Save Template", type="primary", use_container_width=True):
        with open("cover_letter_template.txt", "w") as file:
            file.write(cover_letter_template_input)
        st.success("Template saved!")
        st.rerun()


# Initialize session state
if 'generated_cover_letter' not in st.session_state:
    st.session_state.generated_cover_letter = ""
if 'cover_letter_generated' not in st.session_state:
    st.session_state.cover_letter_generated = False

if cover_letter_template_input:
    if st.button("Generate Cover Letter" , type="primary", use_container_width=True):
        if not job_description.strip():
            st.error("Please enter a job description or URL.")
        else:
            with st.spinner("Generating cover letter..."):
                try:
                    cover_letter = generate_cover_letter(job_description, cover_letter_template_input)
                    st.session_state.generated_cover_letter = cover_letter
                    st.session_state.cover_letter_generated = True
                    try:
                        generate_latex_document(cover_letter, output_filename="cover_letter")
                        st.success("PDF generated successfully! Check your project directory for 'cover_letter.pdf'.")
                    except Exception as e:
                        st.error(f"Error generating PDF: {e}")
                except Exception as e:
                    st.error(f"Error generating cover letter: {e}")

    # Display the generated cover letter if it exists
    if st.session_state.cover_letter_generated and st.session_state.generated_cover_letter:
        st.subheader("Generated Cover Letter (LaTeX Format)")
        final_cover = st.text_area(
            "Here is your generated cover letter in LaTeX format (you can edit it):", 
            value=st.session_state.generated_cover_letter, 
            height=400,
            key="cover_letter_editor"
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Generate PDF from Edited Version", type="secondary", use_container_width=True):
                try:
                    # Use generate_latex_document to properly wrap the content
                    generate_latex_document(final_cover, output_filename="cover_letter")
                    st.success("PDF generated successfully! Check your project directory for 'cover_letter.pdf'.")
                except Exception as e:
                    st.error(f"Error generating PDF: {e}")
        
        with col2:
            if st.button("Reset Cover Letter", type="secondary", use_container_width=True):
                st.session_state.cover_letter_generated = False
                st.session_state.generated_cover_letter = ""
                st.rerun()
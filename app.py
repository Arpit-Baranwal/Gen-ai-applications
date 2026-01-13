
import base64
import os
import io
import streamlit as st
import pdf2image
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GENAI_API_KEY"))


def get_gemini_response(input,pdf_content,prompt):
    model=genai.GenerativeModel('gemini-2.5-pro')
    conter_parts = [input,prompt]
    for page in pdf_content:
        conter_parts.append(page)
    response=model.generate_content(conter_parts)
    return response.text


def input_pdf_setup(uploaded_file):
    if uploaded_file is not None:
        #read the file
        pdf_byte = uploaded_file.read()
        #convert pdf to image
        images = pdf2image.convert_from_bytes(pdf_byte)
        pdf_parts = []
        
        for i,img in enumerate(images):
            #convert it into bytes
            img_byte_arr = io.BytesIO()
            img.save(img_byte_arr, format='JPEG')
            img_byte_arr = img_byte_arr.getvalue()
            
            pdf_parts.append(
                {
                    "mime_type": "image/jpeg",
                    "data": base64.b64encode(img_byte_arr).decode()
                }
            )
            print(f"Processed page {i+1} of lenght {len(images)}")
        print(f"Total pages processed: {len(pdf_parts)}")
        return pdf_parts
    else:
        raise FileNotFoundError("No file uploaded")
    
    
    ## Streamlit App
    
st.set_page_config(page_title="ATS Resume Expert")
st.header("Application Tracking System")
input_text = st.text_area("Job Description: ", key="input")
uploaded_file = st.file_uploader("Upload your Resume(PDF)...", type=["pdf"])
    
if uploaded_file is not None:
    st.write("Resume uploaded successfully!")
    
submit1 = st.button("Tell me About this Resume")

submit2 = st.button("How well does this resume fit the job description?")

submit3 = st.button("Suggest improvements to make this resume better suited for the job description.")

input_promt1 = """
 You are an experienced Technical Human Resource Manager in the field of any one of the domain data science, ml engineer, ai engineer,your task is to review the provided resume against the job description. 
  Please share your professional evaluation on whether the candidate's profile aligns with the role. 
 Highlight the strengths and weaknesses of the applicant in relation to the specified job requirements.
"""
input_promt2 ="""
You are an skilled ATS (Applicant Tracking System) scanner with a deep understanding of any one of the domain data science,ai engineer, ml engineer along with ATS functionality, 
your task is to evaluate the resume against the provided job description. give me the percentage of match if the resume matches
the job description. First the output should come as percentage and then keywords missing and last final thoughts.
"""

if submit1:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_text,pdf_content,input_promt1)
        st.subheader("The response is")
        st.write(response)
    else:
        st.error("Please upload a resume PDF file.")
        
    
    
        
        
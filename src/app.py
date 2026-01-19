import streamlit as st
import PyPDF2 as p
from sklearn.feature_extraction.text import TfidfVectorizer
import speech_recognition as sr

r=sr.Recognizer()

st.title("🎤 PDF Question and Answer Bot...")

file = st.file_uploader("Upload a PDF File...",type=["pdf"])

def split_text(text,chunk_size = 300):
    words = text.split()
    chunks = []
    for i in range(0,len(words),chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    return chunks


def Ask_Question(question):
    q = vector.transform([question])
    scores = (q * tfid.T).toarray()[0]
    best_idx = scores.argmax()
    return chunks[best_idx]

if file is not None:
    pdf_read = p.PdfReader(file)
    extract_data = "" 
    for page in pdf_read.pages:
        extract_data += page.extract_text() + '\n'

    st.success("Data Extracted Successfully...")
    st.text_area('Extracted Data from PDF...',extract_data,height=300)

    chunks = split_text(extract_data)
    vector = TfidfVectorizer(stop_words='english')
    tfid = vector.fit_transform(chunks)
    
    if st.button("🎤 Ask your Question..."):
        with st.spinner("Listening..."):
            try:
                with sr.Microphone() as so:
                    r.adjust_for_ambient_noise(so)

                    ado = r.listen(so,timeout=5)
                    text = r.recognize_google(ado)

                    st.text_area("Your Question:",text)
                    st.text_area("Answer:",Ask_Question(text),height=300)
            except sr.WaitTimeoutError:
                st.error("No Speech...")
            except sr.UnknownValueError:
                st.error("could not understand...")
            except sr.RequestError:
                st.error("api request fail...")


# to run code
# streamlit run app.py --theme.base dark
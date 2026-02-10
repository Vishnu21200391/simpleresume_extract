import streamlit as st
import pdfplumber
import re


# ---------------- PDF Reader ----------------
class PDFReader:
    def __init__(self, file):
        self.file = file

    def extract_text(self):
        text = ""
        with pdfplumber.open(self.file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text


# ---------------- Resume Extractor ----------------
class ResumeExtractor:
    def __init__(self, text):
        self.text = text

    def extract_name(self):
        lines = self.text.split("\n")
        return lines[0].strip() if lines else "Not Found"

    def extract_email(self):
        match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", self.text)
        return match.group() if match else "Not Found"

    def extract_phone(self):
        match = re.search(r"\b\d{10}\b", self.text)
        return match.group() if match else "Not Found"

    def extract_skills(self):
        skills_db = [
            "Python", "Java", "C", "C++", "SQL",
            "HTML", "CSS", "JavaScript",
            "Testing", "Selenium", "Machine Learning"
        ]
        return [skill for skill in skills_db if skill.lower() in self.text.lower()]


# ---------------- Resume Parser ----------------
class ResumeParser:
    def __init__(self, pdf_file):
        self.pdf_file = pdf_file

    def parse(self):
        reader = PDFReader(self.pdf_file)
        text = reader.extract_text()

        extractor = ResumeExtractor(text)

        return {
            "Name": extractor.extract_name(),
            "Email": extractor.extract_email(),
            "Phone": extractor.extract_phone(),
            "Skills": extractor.extract_skills(),
            "Raw Text": text
        }


# ---------------- Streamlit UI ----------------
def main():
    st.set_page_config(page_title="Resume Parser", page_icon="📄", layout="centered")

    st.title("📄 Resume Parser using Streamlit")
    st.write("Upload a resume (PDF) and extract key information")

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if uploaded_file:
        if st.button("🔍 Parse Resume"):
            parser = ResumeParser(uploaded_file)
            data = parser.parse()

            st.subheader("📌 Extracted Information")
            st.write(f"**Name:** {data['Name']}")
            st.write(f"**Email:** {data['Email']}")
            st.write(f"**Phone:** {data['Phone']}")
            st.write(f"**Skills:** {', '.join(data['Skills']) if data['Skills'] else 'Not Found'}")

            with st.expander("📜 View Full Resume Text"):
                st.text(data["Raw Text"])


if __name__ == "__main__":
    main()

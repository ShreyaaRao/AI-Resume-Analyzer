from flask import Flask, render_template, request
import PyPDF2
from groq import Groq

app = Flask(__name__)

# Paste your GROQ API key here
client = Groq(api_key="")

# Knowledge base for RAG
job_skills = """
Software Engineer Skills:
Java
Python
SQL
HTML
CSS
JavaScript
Spring Boot
REST API
Git
AWS
Machine Learning
"""

def extract_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


def analyze_resume(text):

    prompt = f"""
You are an AI Resume Analyzer.

Compare the resume with the following job skills:

{job_skills}

Resume:
{text}

Provide:
1. Resume Score out of 100
2. Skills Found
3. Missing Skills
4. Suggestions to improve the resume
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["resume"]

    text = extract_text(file)

    result = analyze_resume(text)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
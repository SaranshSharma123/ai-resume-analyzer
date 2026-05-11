from flask import Flask, request, render_template
import os
import pdfplumber
from openai import OpenAI
from dotenv import load_dotenv

app = Flask(__name__)

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
def extract_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text()
    return text

def analyze_resume(text):
    prompt = f"""
    Analyze this resume and provide:
    1. ATS score
    2. Missing skills
    3. Resume improvements
    4. Interview questions

    Resume:
    {text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_resume():
    file = request.files['resume']

    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        text = extract_text(filepath)
        analysis = analyze_resume(text)

        return {
            "message": "Resume analyzed successfully",
            "filename": file.filename,
            "analysis": analysis
        }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
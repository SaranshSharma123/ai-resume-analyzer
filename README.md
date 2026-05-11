# AI Resume Analyzer

A Flask web app that analyzes resumes using OpenAI's GPT model. Upload a PDF resume to get ATS score, missing skills, improvements, and interview questions.

## Features

- PDF text extraction using pdfplumber
- AI analysis with OpenAI GPT-4o-mini
- Web interface for easy upload
- REST API endpoint for uploads

## Setup

1. Clone or download the project.
2. Create virtual environment: `python3 -m venv venv`
3. Activate: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Set OpenAI API key in `.env`: `OPENAI_API_KEY=your_key_here`
6. Run: `python app.py`

## Deployment to Azure App Service

1. **Create Azure App Service**:
   - Go to Azure Portal
   - Create a new App Service (Linux, Python runtime)
   - Choose Python 3.8+ as runtime stack

2. **Configure App Settings**:
   - In App Service > Configuration > Application settings
   - Add: `OPENAI_API_KEY` with your API key value
   - Add: `FLASK_ENV` = `production`
   - Add: `SCM_DO_BUILD_DURING_DEPLOYMENT` = `true` (for requirements.txt)

3. **Deploy Code**:
   - Use Azure CLI: `az webapp up --name <app-name> --resource-group <rg> --runtime PYTHON:3.8 --location <location>`
   - Or deploy via GitHub Actions, VS Code, or FTP

4. **Post-Deployment**:
   - The app will be available at `https://<app-name>.azurewebsites.net`
   - Upload endpoint: `POST /upload` with `resume` file
   - Home page: `/` for web interface

## API Usage

- `GET /`: Web upload interface
- `POST /upload`: Upload PDF resume
  - Form data: `resume` (file)
  - Returns JSON with analysis

## Requirements

- Python 3.8+
- OpenAI API key
- Internet connection for OpenAI API
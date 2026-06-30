# AI Resume & ATS Analyzer

An AI-powered resume screening and ATS-style analysis tool built with Python and Streamlit.
The application allows users to upload a resume, paste a job description, and receive an instant compatibility report including match score, missing skills, ATS issues, improvement suggestions, and interview questions.

## Features

* Resume upload support for PDF, DOCX, and TXT files
* Automatic resume text extraction
* Job description comparison
* ATS-style match score
* Matched skills detection
* Missing skills detection
* Resume improvement suggestions
* ATS issue identification
* Suggested interview questions
* Fast local analysis without paid API dependency
* Streamlit-based web interface

## Tech Stack

* Python
* Streamlit
* PDF/DOCX text parsing
* Rule-based NLP
* ATS scoring logic
* Modular project structure

## Project Purpose

This project demonstrates a practical AI-assisted HR technology workflow.
It was designed as a portfolio project to show skills in document processing, natural language analysis, resume screening logic, and interactive web application development.

## How It Works

1. The user uploads a resume.
2. The application extracts text from the resume.
3. The user pastes a job description.
4. The analyzer detects relevant job skills and compares them against the resume.
5. The system generates an ATS-style report.

## Example Output

* ATS Match Score: 70%
* Recommendation Level: Medium Match
* Matched Skills: Python, Machine Learning, PyTorch, TensorFlow, Docker, FastAPI
* Missing Skills: LangChain, RAG, Redis, AWS
* Suggestions: Add stronger evidence for missing job-relevant skills
* Interview Questions: Generated based on matched technical areas

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/ai-resume-ats-analyzer.git
cd ai-resume-ats-analyzer

python -m venv .venv
```

### Windows

```bash
.\.venv\Scripts\activate
```

### macOS / Linux

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m streamlit run app/ui.py
```

Then open:

```text
http://localhost:8501
```

## Project Structure

```text
ai-resume-ats-analyzer/
│
├── app/
│   ├── analyzer.py
│   ├── parser.py
│   └── ui.py
│
├── uploads/
├── requirements.txt
├── README.md
└── .gitignore
```

## Current Version

This is Version 1 of the project.

Version 1 focuses on:

* Resume parsing
* Job description comparison
* ATS-style keyword scoring
* Fast local execution
* Simple Streamlit interface

## Planned Improvements

Version 2 will expand the system into a more advanced AI resume intelligence platform with:

* Semantic similarity matching
* Dynamic skill extraction
* Multi-dimensional ATS scoring
* Resume section analysis
* Recruiter-style feedback
* PDF report export
* Cover letter generation
* Interview preparation
* Docker support
* Unit tests

## Author

Edin Bula
AI/ML & Backend Engineer
Prishtina, Kosovo

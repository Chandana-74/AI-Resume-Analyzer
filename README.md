# 🤖 AI Resume Analyzer

An intelligent resume analysis application built with Python and Streamlit that extracts information from PDF resumes, identifies skills, evaluates resume content, and provides suggestions for improvement.

## 🌟 Overview

AI Resume Analyzer helps job seekers understand how well their resumes present their skills and qualifications.

Users can upload a PDF resume and receive automated analysis, including skill identification, resume scoring, missing section detection, and improvement recommendations.

## ✨ Features

- **📄 PDF Resume Upload:** Upload resumes in PDF format.
- **📝 Text Extraction:** Extract textual content from uploaded resumes using PyPDF2.
- **🎯 Skill Detection:** Identify relevant technical and professional skills.
- **📊 Resume Scoring:** Generate a score based on predefined evaluation criteria.
- **🗂️ Skill Categorization:** Organize detected skills into relevant categories.
- **🔍 Missing Section Detection:** Identify potentially missing resume sections.
- **💡 Recommendations:** Provide suggestions to improve resume content and presentation.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| PyPDF2 | PDF text extraction |
| Regular Expressions / Keyword Matching | Text and skill analysis |

## 🏗️ Application Workflow

```text
       User
         |
         v
   Upload PDF Resume
         |
         v
   Streamlit Interface
         |
         v
   PDF Text Extraction
         |
         v
   Resume Analysis
         |
    +----+----------+
    |               |
    v               v
Skill Detection  Section Detection
    |               |
    +-------+-------+
            |
            v
      Resume Scoring
            |
            v
    Recommendations
            |
            v
      Display Results
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Chandana-74/AI-Resume-Analyzer.git
```

### 2. Navigate to the Project

```bash
cd AI-Resume-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**Mac/Linux:** 
```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install streamlit PyPDF2
```

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

*Note: If your main Python file has a different name, replace `app.py` with the correct filename.*

## 📸 Application Screenshots

Add screenshots of your application here.

Suggested screenshots:
- Resume upload interface
- Resume analysis results
- Skill detection and categorization
- Resume score and recommendations

## 🔮 Future Enhancements

- Integrate NLP models for deeper resume understanding.
- Implement machine-learning-based resume evaluation.
- Add job-description matching.
- Introduce ATS compatibility analysis.
- Support additional document formats.
- Provide personalized recommendations based on job roles.

## 🎯 Learning Outcomes

Through this project, I explored:

- Python application development.
- PDF text extraction and processing.
- Text analysis and keyword matching.
- Streamlit-based application development.
- Automated evaluation and recommendation systems.

## 👩‍💻 Author

**Chandana**

B.Tech – Computer Science and Engineering

GitHub: [Chandana-74](https://github.com/Chandana-74)

### 📜 License

This project is developed for educational and portfolio purposes.

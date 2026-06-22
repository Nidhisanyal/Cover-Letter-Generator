# 📝 AI Cover Letter Generator

An AI-powered web application that automatically generates professional, personalized cover letters based on candidate profiles and job descriptions using Generative AI, Prompt Engineering, and Natural Language Processing (NLP).

## 🎯 Features

- **User Profile Input:** Capture name, education, skills, experience, projects, and achievements.
- **Job Description Analysis:** Extract key requirements and matching skills from job descriptions.
- **AI-Powered Generation:** Use OpenAI, Google Gemini, or a built-in fallback generator to create tailored cover letters.
- **Multiple Writing Styles:** Choose from Professional, Enthusiastic, Concise, Creative, or Formal tones.
- **Export Options:** Download generated cover letters as PDF, DOCX, or plain text.
- **Streamlit Interface:** Simple, interactive, and responsive web UI.

## 🏗️ Project Structure

```
AI-Cover-Letter-Generator/
├── data/                           # Folder for sample data and uploads
├── prompts/
│   └── cover_letter_prompt.txt     # LLM prompt template
├── src/                            # Core application modules
│   ├── __init__.py
│   ├── profile_parser.py           # Candidate profile parsing & validation
│   ├── job_analyzer.py             # Job description analysis & keyword extraction
│   ├── prompt_builder.py           # Prompt template construction
│   ├── llm_generator.py            # LLM integration & fallback generation
│   └── pdf_export.py               # PDF, DOCX, and text export utilities
├── app.py                          # Streamlit web application
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
└── reports/                        # Project reports and documentation
```

## 🚀 Getting Started

### 1. Clone or Create the Project Folder

```bash
cd AI-Cover-Letter-Generator
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys (Optional)

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
```

Alternatively, you can enter the API key directly in the Streamlit sidebar. The app also works without any API key using the built-in fallback generator.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

## 📋 Usage

1. **Enter your profile details** in the candidate profile section.
2. **Paste the job description** and specify the role/company.
3. **Select an AI provider** (OpenAI, Gemini, or Fallback) and writing style.
4. **Click "Generate Cover Letter"** to create your personalized letter.
5. **Download** the result as PDF, DOCX, or text.

## 🧠 How It Works

1. **Profile Parsing:** Validates and structures candidate input into a `CandidateProfile` object.
2. **Job Analysis:** Extracts key skills, requirements, and role context from the job description.
3. **Prompt Engineering:** Fills a structured prompt template with profile and job data.
4. **LLM Generation:** Sends the prompt to the selected LLM to generate a polished cover letter.
5. **Export:** Converts the final text into downloadable PDF, DOCX, or plain text formats.

## 🛠️ Technologies Used

- Python
- Streamlit
- OpenAI API / Google Gemini API
- LangChain (OpenAI and Google GenAI integrations)
- python-docx
- ReportLab
- spaCy (optional NLP enrichment)
- Prompt Engineering

## 📌 Example

**Input:**
- Name: Nidhi Sanyal
- Role: Data Science Intern
- Skills: Python, Machine Learning, SQL, Power BI

**Output:** A professional cover letter tailored to the Data Science Intern role, highlighting relevant skills, projects, and enthusiasm for the position.

## 📄 License

This project is intended for educational and personal career-development use.

## 🤝 Acknowledgements

Built to demonstrate practical applications of Generative AI, LLM integration, NLP, and prompt engineering in career-tech and recruitment support.

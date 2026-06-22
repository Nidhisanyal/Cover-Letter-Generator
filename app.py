"""Streamlit web application for AI Cover Letter Generator."""

import os
import sys

import streamlit as st

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from profile_parser import ProfileParser, CandidateProfile
from job_analyzer import JobAnalyzer
from prompt_builder import PromptBuilder
from llm_generator import CoverLetterGenerator
from pdf_export import ExportManager


# Page configuration
st.set_page_config(
    page_title="AI Cover Letter Generator",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown(
    """
    <style>
    .main-title { font-size: 2.5rem; font-weight: 700; color: #2c3e50; }
    .sub-title { font-size: 1.1rem; color: #7f8c8d; margin-bottom: 1.5rem; }
    .section-header { font-size: 1.2rem; font-weight: 600; color: #34495e; margin-top: 1rem; }
    .result-box { background-color: #f8f9fa; padding: 1.5rem; border-radius: 8px; border-left: 4px solid #2980b9; }
    </style>
    """,
    unsafe_allow_html=True,
)


def initialize_session():
    """Initialize session state variables."""
    if "cover_letter" not in st.session_state:
        st.session_state.cover_letter = ""
    if "generation_metadata" not in st.session_state:
        st.session_state.generation_metadata = {}
    if "profile" not in st.session_state:
        st.session_state.profile = {}
    if "job_analysis" not in st.session_state:
        st.session_state.job_analysis = {}


def render_sidebar():
    """Render the application sidebar."""
    with st.sidebar:
        st.markdown("## ⚙️ Settings")

        provider = st.selectbox(
            "AI Provider",
            options=["OpenAI", "Gemini", "Fallback (No API)"],
            index=0,
            help="Choose the LLM provider. Fallback works without an API key.",
        )

        api_key = ""
        if provider == "OpenAI":
            api_key = st.text_input(
                "OpenAI API Key",
                type="password",
                value=os.getenv("OPENAI_API_KEY", ""),
                help="Enter your OpenAI API key or set OPENAI_API_KEY env variable.",
            )
        elif provider == "Gemini":
            api_key = st.text_input(
                "Google API Key",
                type="password",
                value=os.getenv("GOOGLE_API_KEY", ""),
                help="Enter your Google API key or set GOOGLE_API_KEY env variable.",
            )

        model = st.text_input(
            "Model (optional)",
            value="",
            help="E.g., gpt-4o, gemini-1.5-flash. Leave blank for default.",
        )

        writing_style = st.selectbox(
            "Writing Style",
            options=CoverLetterGenerator.STYLES,
            index=0,
        )

        st.markdown("---")
        st.markdown("### About")
        st.markdown(
            "This tool uses Generative AI and Prompt Engineering to create personalized "
            "cover letters based on your profile and job descriptions."
        )

        return provider, api_key, model, writing_style


def render_profile_form():
    """Render the candidate profile input form."""
    st.markdown('<p class="section-header">👤 Candidate Profile</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Full Name *", placeholder="e.g., Nidhi Sanyal")
        email = st.text_input("Email", placeholder="e.g., nidhi.sanyal@email.com")
        phone = st.text_input("Phone", placeholder="e.g., +91 98765 43210")
        education = st.text_area(
            "Education",
            placeholder="e.g., B.Tech in Computer Science, XYZ University (2022-2026)",
            height=80,
        )

    with col2:
        skills = st.text_area(
            "Skills *",
            placeholder="e.g., Python, Machine Learning, SQL, Power BI",
            height=100,
        )
        experience = st.text_area(
            "Work Experience",
            placeholder="Describe internships, part-time jobs, or relevant roles...",
            height=100,
        )

    projects = st.text_area(
        "Projects",
        placeholder="List key projects (one per line or comma-separated)...",
        height=100,
    )
    achievements = st.text_area(
        "Achievements / Certifications",
        placeholder="e.g., Google Data Analytics Certificate, Dean's List...",
        height=80,
    )
    additional_info = st.text_area(
        "Additional Information",
        placeholder="Anything else you'd like to mention in the cover letter...",
        height=80,
    )

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "education": education,
        "skills": skills,
        "experience": experience,
        "projects": projects,
        "achievements": achievements,
        "additional_info": additional_info,
    }


def render_job_form():
    """Render the job description input form."""
    st.markdown('<p class="section-header">💼 Job Details</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        role = st.text_input("Job Role *", placeholder="e.g., Data Science Intern")
    with col2:
        company = st.text_input("Company Name", placeholder="e.g., Tech Solutions Inc.")

    job_description = st.text_area(
        "Job Description *",
        placeholder="Paste the full job description here...",
        height=220,
    )

    return {"role": role, "company": company, "job_description": job_description}


def generate_cover_letter(profile_data, job_data, provider, api_key, model, writing_style):
    """Generate cover letter from inputs."""
    try:
        # Parse profile
        profile = ProfileParser.parse(**profile_data)
        st.session_state.profile = profile.to_dict()

        # Analyze job description
        analyzer = JobAnalyzer()
        job_analysis = analyzer.analyze(
            job_data["job_description"],
            role=job_data["role"],
            company=job_data["company"],
        )
        st.session_state.job_analysis = job_analysis

        # Initialize generator
        provider_key = provider.lower().replace(" ", "_").replace("(", "").replace(")", "")
        if provider_key == "fallback_no_api":
            provider_key = "fallback"
        generator = CoverLetterGenerator(
            provider=provider_key,
            api_key=api_key if api_key else None,
            model=model if model else None,
        )

        # Generate
        result = generator.generate(
            profile=profile.to_dict(),
            job_analysis=job_analysis,
            writing_style=writing_style,
        )

        st.session_state.cover_letter = result["cover_letter"]
        st.session_state.generation_metadata = result

        return True
    except Exception as e:
        st.error(f"Error generating cover letter: {e}")
        return False


def render_results():
    """Render the generated cover letter and export options."""
    if not st.session_state.cover_letter:
        return

    st.markdown("---")
    st.markdown('<p class="section-header">✨ Generated Cover Letter</p>', unsafe_allow_html=True)

    # Metadata
    metadata = st.session_state.generation_metadata
    provider = metadata.get("provider", "unknown")
    model = metadata.get("model", "n/a")
    st.caption(f"Generated using: {provider} | Model: {model}")

    # Display cover letter
    st.markdown(
        f'<div class="result-box">{st.session_state.cover_letter.replace(chr(10), "<br>")}</div>',
        unsafe_allow_html=True,
    )

    # Export buttons
    st.markdown("### 📥 Download Options")
    col1, col2, col3 = st.columns(3)

    manager = ExportManager()
    name = st.session_state.profile.get("name", "Candidate")
    role = st.session_state.job_analysis.get("role", "Cover_Letter")

    with col1:
        pdf_bytes = manager.to_pdf_bytes(st.session_state.cover_letter, name, role)
        st.download_button(
            label="Download PDF",
            data=pdf_bytes,
            file_name=manager.get_filename(name, role, "pdf"),
            mime="application/pdf",
            use_container_width=True,
        )

    with col2:
        docx_bytes = manager.to_docx_bytes(st.session_state.cover_letter, name, role)
        st.download_button(
            label="Download DOCX",
            data=docx_bytes,
            file_name=manager.get_filename(name, role, "docx"),
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True,
        )

    with col3:
        st.download_button(
            label="Copy as Text",
            data=st.session_state.cover_letter,
            file_name=manager.get_filename(name, role, "txt"),
            mime="text/plain",
            use_container_width=True,
        )


def main():
    """Main application entry point."""
    initialize_session()

    st.markdown('<p class="main-title">📝 AI Cover Letter Generator</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-title">Generate personalized, professional cover letters using Generative AI and Prompt Engineering.</p>',
        unsafe_allow_html=True,
    )

    provider, api_key, model, writing_style = render_sidebar()

    # Main form
    with st.form("cover_letter_form"):
        profile_data = render_profile_form()
        job_data = render_job_form()

        submitted = st.form_submit_button(
            "✨ Generate Cover Letter",
            use_container_width=True,
            type="primary",
        )

    if submitted:
        # Validate required fields
        if not profile_data["name"].strip():
            st.warning("Please enter your full name.")
            return
        if not profile_data["skills"].strip():
            st.warning("Please enter at least one skill.")
            return
        if not job_data["role"].strip():
            st.warning("Please enter the job role.")
            return
        if not job_data["job_description"].strip():
            st.warning("Please enter the job description.")
            return

        with st.spinner("Analyzing job description and generating your cover letter..."):
            success = generate_cover_letter(
                profile_data, job_data, provider, api_key, model, writing_style
            )

        if success:
            st.success("Cover letter generated successfully!")

    render_results()


if __name__ == "__main__":
    main()

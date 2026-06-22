"""Job description analysis and keyword extraction."""

import re
from typing import Optional


class JobAnalyzer:
    """Analyze job descriptions and extract key requirements."""

    # Common technical and soft skills to look for
    COMMON_SKILLS = {
        # Programming & Data
        "python", "java", "c++", "c#", "javascript", "typescript", "sql", "nosql",
        "html", "css", "react", "angular", "vue", "node.js", "django", "flask",
        "machine learning", "deep learning", "data science", "data analysis",
        "power bi", "tableau", "excel", "pandas", "numpy", "scikit-learn",
        "tensorflow", "pytorch", "keras", "opencv", "nlp", "computer vision",
        "statistics", "mathematics", "algorithms", "big data", "hadoop", "spark",
        "aws", "azure", "gcp", "docker", "kubernetes", "git", "linux",
        # Soft skills & roles
        "communication", "leadership", "teamwork", "problem solving",
        "critical thinking", "project management", "agile", "scrum",
        "intern", "analyst", "engineer", "developer", "scientist", "manager",
        "consultant", "designer", "researcher", "coordinator", "specialist",
    }

    def __init__(self):
        self.skills_found = []
        self.requirements = []

    def analyze(self, job_description: str, role: str = "", company: str = "") -> dict:
        """Analyze a job description and return structured insights."""
        if not job_description or not job_description.strip():
            return {
                "key_requirements": "",
                "skills_found": [],
                "role": role,
                "company": company,
                "summary": "",
            }

        text = job_description.lower()
        self.skills_found = self._extract_skills(text)
        self.requirements = self._extract_requirements(job_description)

        summary = self._generate_summary(role, company)
        key_requirements_text = "\n".join(f"- {req}" for req in self.requirements[:10])

        return {
            "key_requirements": key_requirements_text,
            "skills_found": self.skills_found,
            "role": role,
            "company": company,
            "summary": summary,
        }

    def _extract_skills(self, text: str) -> list[str]:
        """Extract matching skills from the job description."""
        found = []
        # Sort by length descending to match multi-word phrases first
        for skill in sorted(self.COMMON_SKILLS, key=len, reverse=True):
            if skill in text and skill not in found:
                found.append(skill)
        return found

    def _extract_requirements(self, text: str) -> list[str]:
        """Extract requirement-like sentences from the job description."""
        sentences = re.split(r'(?<=[.!?])\s+', text)
        requirements = []
        keywords = [
            "required", "requirement", "must have", "should have", "need to",
            "experience with", "proficiency in", "familiar with", "knowledge of",
            "skilled in", "expertise in", "ability to", "responsible for",
        ]
        for sentence in sentences:
            lower = sentence.lower()
            if any(kw in lower for kw in keywords) and len(sentence) > 20:
                requirements.append(sentence.strip())
        # If no requirements found, take first few meaningful sentences
        if not requirements:
            requirements = [s.strip() for s in sentences if len(s.strip()) > 30][:5]
        return requirements

    def _generate_summary(self, role: str, company: str) -> str:
        """Generate a brief summary of the job analysis."""
        company_text = f" at {company}" if company else ""
        return f"Role: {role}{company_text}. Key skills required: {', '.join(self.skills_found[:8])}."

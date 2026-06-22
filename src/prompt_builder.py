"""Prompt building and template management."""

import os
from string import Template
from typing import Optional


class PromptBuilder:
    """Build prompts for the LLM using templates."""

    DEFAULT_PROMPT_PATH = os.path.join(
        os.path.dirname(os.path.dirname(__file__)), "prompts", "cover_letter_prompt.txt"
    )

    def __init__(self, prompt_path: Optional[str] = None):
        self.prompt_path = prompt_path or self.DEFAULT_PROMPT_PATH
        self.template = self._load_template()

    def _load_template(self) -> Template:
        """Load the prompt template from file."""
        if not os.path.exists(self.prompt_path):
            raise FileNotFoundError(f"Prompt template not found: {self.prompt_path}")
        with open(self.prompt_path, "r", encoding="utf-8") as f:
            return Template(f.read())

    def build(
        self,
        profile: dict,
        job_analysis: dict,
        writing_style: str = "Professional",
    ) -> str:
        """Build a complete prompt from profile and job analysis."""
        substitutions = {
            "name": profile.get("name", ""),
            "email": profile.get("email", ""),
            "phone": profile.get("phone", ""),
            "education": profile.get("education", ""),
            "skills": profile.get("skills", ""),
            "experience": profile.get("experience", ""),
            "projects": profile.get("projects", ""),
            "achievements": profile.get("achievements", ""),
            "additional_info": profile.get("additional_info", ""),
            "role": job_analysis.get("role", ""),
            "company": job_analysis.get("company", ""),
            "job_description": job_analysis.get("summary", ""),
            "key_requirements": job_analysis.get("key_requirements", ""),
            "writing_style": writing_style,
        }
        return self.template.safe_substitute(substitutions)

    def build_fallback_prompt(
        self,
        profile: dict,
        job_analysis: dict,
        writing_style: str = "Professional",
    ) -> str:
        """Build a simplified prompt for fallback/demo generation."""
        return (
            f"Write a {writing_style.lower()} cover letter for {profile.get('name', 'the candidate')} "
            f"applying for the {job_analysis.get('role', 'position')} role"
            f"{' at ' + job_analysis.get('company', '') if job_analysis.get('company') else ''}.\n\n"
            f"Skills: {profile.get('skills', '')}\n"
            f"Experience: {profile.get('experience', '')}\n"
            f"Projects: {profile.get('projects', '')}\n"
            f"Education: {profile.get('education', '')}\n"
            f"Job requirements: {job_analysis.get('key_requirements', '')}\n"
        )

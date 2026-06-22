"""LLM-based cover letter generation with fallback support."""

import os
import re
from typing import Optional

from prompt_builder import PromptBuilder


class CoverLetterGenerator:
    """Generate cover letters using OpenAI, Gemini, or a fallback template."""

    STYLES = ["Professional", "Enthusiastic", "Concise", "Creative", "Formal"]

    def __init__(
        self,
        provider: str = "openai",
        api_key: Optional[str] = None,
        model: Optional[str] = None,
    ):
        self.provider = provider.lower()
        self.api_key = api_key or self._get_api_key(provider)
        self.model = model or self._default_model(provider)
        self.prompt_builder = PromptBuilder()

    def _get_api_key(self, provider: str) -> Optional[str]:
        """Get API key from environment variables."""
        env_map = {
            "openai": "OPENAI_API_KEY",
            "gemini": "GOOGLE_API_KEY",
        }
        return os.getenv(env_map.get(provider, ""), None)

    def _default_model(self, provider: str) -> str:
        """Return default model for each provider."""
        defaults = {
            "openai": "gpt-3.5-turbo",
            "gemini": "gemini-pro",
        }
        return defaults.get(provider, "gpt-3.5-turbo")

    def generate(
        self,
        profile: dict,
        job_analysis: dict,
        writing_style: str = "Professional",
    ) -> dict:
        """Generate a cover letter and return result with metadata."""
        prompt = self.prompt_builder.build(profile, job_analysis, writing_style)

        if not self.api_key or self.provider not in ("openai", "gemini"):
            cover_letter = self._fallback_generate(prompt, profile, job_analysis, writing_style)
            return {
                "cover_letter": cover_letter,
                "provider": "fallback (template-based, no API key)",
                "model": "n/a",
                "prompt_used": prompt,
            }

        try:
            if self.provider == "openai":
                cover_letter = self._generate_openai(prompt)
            elif self.provider == "gemini":
                cover_letter = self._generate_gemini(prompt)
            else:
                cover_letter = self._fallback_generate(prompt, profile, job_analysis, writing_style)

            return {
                "cover_letter": cover_letter,
                "provider": self.provider,
                "model": self.model,
                "prompt_used": prompt,
            }
        except Exception as e:
            # Fallback on any API error
            cover_letter = self._fallback_generate(prompt, profile, job_analysis, writing_style)
            return {
                "cover_letter": cover_letter,
                "provider": f"fallback (API error: {e})",
                "model": "n/a",
                "prompt_used": prompt,
            }

    def _generate_openai(self, prompt: str) -> str:
        """Generate cover letter using OpenAI API."""
        try:
            from langchain_openai import ChatOpenAI
            from langchain_core.messages import HumanMessage, SystemMessage

            llm = ChatOpenAI(
                model=self.model,
                api_key=self.api_key,
                temperature=0.7,
            )
            messages = [
                SystemMessage(content="You are an expert cover letter writer."),
                HumanMessage(content=prompt),
            ]
            response = llm.invoke(messages)
            return response.content.strip()
        except ImportError:
            # Fallback to direct OpenAI client if LangChain is unavailable
            import openai
            client = openai.OpenAI(api_key=self.api_key)
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert cover letter writer."},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.7,
            )
            return response.choices[0].message.content.strip()

    def _generate_gemini(self, prompt: str) -> str:
        """Generate cover letter using Google Gemini API."""
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
            from langchain_core.messages import HumanMessage, SystemMessage

            llm = ChatGoogleGenerativeAI(
                model=self.model,
                google_api_key=self.api_key,
                temperature=0.7,
            )
            messages = [
                SystemMessage(content="You are an expert cover letter writer."),
                HumanMessage(content=prompt),
            ]
            response = llm.invoke(messages)
            return response.content.strip()
        except ImportError:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel(self.model)
            response = model.generate_content(prompt)
            return response.text.strip()

    def _fallback_generate(
        self,
        prompt: str,
        profile: dict,
        job_analysis: dict,
        writing_style: str,
    ) -> str:
        """Generate a cover letter without API calls using templates."""
        name = profile.get("name", "Candidate")
        role = job_analysis.get("role", "the position")
        company = job_analysis.get("company", "your organization")
        skills = profile.get("skills", "")
        experience = profile.get("experience", "")
        projects = profile.get("projects", "")
        education = profile.get("education", "")
        achievements = profile.get("achievements", "")

        # Split skills into a list for natural sentence building
        skill_list = [s.strip() for s in skills.replace(",", "\n").split("\n") if s.strip()]
        skills_sentence = ", ".join(skill_list) if skill_list else skills

        # Mention projects naturally
        project_items = [p.strip() for p in projects.replace(",", "\n").split("\n") if p.strip()]
        projects_mention = ""
        if project_items:
            if len(project_items) == 1:
                projects_mention = f"I have worked on a project involving {project_items[0]}."
            else:
                projects_mention = (
                    "I have worked on projects such as "
                    + ", ".join(project_items[:-1])
                    + f", and {project_items[-1]}."
                )

        # Build opening based on style
        style_openings = {
            "Professional": "I am writing to express my strong interest in",
            "Enthusiastic": "I am excited to apply for",
            "Concise": "I am applying for",
            "Creative": "I am eager to bring my skills to",
            "Formal": "I wish to formally express my interest in",
        }
        opening = style_openings.get(writing_style, style_openings["Professional"])

        paragraphs = [
            f"Dear Hiring Manager,\n\n{opening} the {role} position at {company}. "
            f"I am confident that my background and skills make me a strong candidate for this opportunity.",
        ]

        if education:
            paragraphs.append(
                f"I hold a background in {education}, which has provided me with a solid foundation "
                f"for this role. My technical skills include {skills_sentence}."
            )
        else:
            paragraphs.append(f"My technical skills include {skills_sentence}.")

        if experience:
            paragraphs.append(
                f"Through my experience, I have developed expertise in {experience}. "
                f"I am passionate about applying my knowledge to solve real-world problems and contribute meaningfully to a team."
            )

        if projects_mention:
            paragraphs.append(
                f"{projects_mention} These experiences have strengthened my problem-solving abilities "
                f"and prepared me to take on the challenges associated with this role."
            )

        if achievements:
            paragraphs.append(
                f"Notable achievements include {achievements}. I am eager to bring the same dedication and results to {company}."
            )

        paragraphs.append(
            f"I am excited about the opportunity to contribute to {company} and grow professionally. "
            f"Thank you for considering my application. I look forward to discussing how my skills and experience align with your needs.\n\n"
            f"Sincerely,\n\n{name}"
        )

        return "\n\n".join(paragraphs)

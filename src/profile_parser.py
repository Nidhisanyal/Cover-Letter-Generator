"""Profile parsing and validation module."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class CandidateProfile:
    """Data class representing a candidate's profile."""

    name: str
    email: str = ""
    phone: str = ""
    education: str = ""
    skills: str = ""
    experience: str = ""
    projects: str = ""
    achievements: str = ""
    additional_info: str = ""

    def to_dict(self) -> dict:
        """Convert profile to dictionary."""
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "education": self.education,
            "skills": self.skills,
            "experience": self.experience,
            "projects": self.projects,
            "achievements": self.achievements,
            "additional_info": self.additional_info,
        }


class ProfileParser:
    """Parse and validate candidate profile inputs."""

    @staticmethod
    def parse(
        name: str,
        email: Optional[str] = None,
        phone: Optional[str] = None,
        education: Optional[str] = None,
        skills: Optional[str] = None,
        experience: Optional[str] = None,
        projects: Optional[str] = None,
        achievements: Optional[str] = None,
        additional_info: Optional[str] = None,
    ) -> CandidateProfile:
        """Parse raw inputs into a validated CandidateProfile."""
        if not name or not name.strip():
            raise ValueError("Candidate name is required.")

        return CandidateProfile(
            name=name.strip(),
            email=(email or "").strip(),
            phone=(phone or "").strip(),
            education=(education or "").strip(),
            skills=(skills or "").strip(),
            experience=(experience or "").strip(),
            projects=(projects or "").strip(),
            achievements=(achievements or "").strip(),
            additional_info=(additional_info or "").strip(),
        )

    @staticmethod
    def extract_skill_list(skills_text: str) -> list[str]:
        """Extract a list of skills from comma/newline separated text."""
        if not skills_text:
            return []
        # Split by comma, newline, or semicolon
        skills = [s.strip() for s in skills_text.replace("\n", ",").split(",")]
        return [s for s in skills if s]

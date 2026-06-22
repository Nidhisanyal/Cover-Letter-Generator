"""Command-line demo for the AI Cover Letter Generator.

Run without any API key to test the fallback generator:
    python demo.py

Set OPENAI_API_KEY or GOOGLE_API_KEY to test LLM generation:
    export OPENAI_API_KEY=your_key
    python demo.py openai
"""

import json
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from profile_parser import ProfileParser
from job_analyzer import JobAnalyzer
from llm_generator import CoverLetterGenerator


def load_sample_input():
    """Load sample candidate and job data from JSON."""
    with open("data/sample_input.json", "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    provider = sys.argv[1] if len(sys.argv) > 1 else "fallback"
    data = load_sample_input()

    candidate = data["candidate"]
    job_info = data["job"]

    profile = ProfileParser.parse(**candidate)
    analyzer = JobAnalyzer()
    job_analysis = analyzer.analyze(
        job_info["description"],
        role=job_info["role"],
        company=job_info["company"],
    )

    generator = CoverLetterGenerator(provider=provider)
    result = generator.generate(
        profile=profile.to_dict(),
        job_analysis=job_analysis,
        writing_style="Professional",
    )

    print("=" * 60)
    print(f"COVER LETTER — Provider: {result['provider']} | Model: {result['model']}")
    print("=" * 60)
    print(result["cover_letter"])
    print("=" * 60)


if __name__ == "__main__":
    main()

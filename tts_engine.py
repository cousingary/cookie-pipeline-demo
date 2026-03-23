"""
Thai text-to-speech voiceover rendering via Google Cloud TTS.
Voice: th-TH-Chirp3-HD-Kore

Only runs when TTS_ENABLED=true in .env.

Full implementation in private repo.
"""

from pathlib import Path


def render_voiceover(ssml: str, output_path: Path) -> Path:
    """
    Render SSML to MP3 using Google Cloud TTS.
    Returns path to the rendered audio file.
    """
    ...

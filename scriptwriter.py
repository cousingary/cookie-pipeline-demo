"""
AI script generation for property listings.
Produces bilingual Thai/English SSML voiceover scripts and platform captions.

Full implementation in private repo.
"""


def write_thai_script(details: dict) -> str:
    """
    Generate a Thai SSML voiceover script from property details.
    Uses Claude for scripting with Thai prosody markup.
    Returns SSML string.
    """
    ...


def write_platform_captions(details: dict, plain_script: str) -> dict:
    """
    Generate platform-specific captions from the plain script and property details.
    Returns dict with keys: tiktok, reels, shorts, facebook.
    Each value includes caption text and hashtag set.
    """
    ...


def ssml_to_plain(ssml: str) -> str:
    """Strip SSML markup and return plain text."""
    ...

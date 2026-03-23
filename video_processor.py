"""
FFmpeg-based vertical video assembly for short-form platforms (9:16).
Combines property photos with captions, branding, and optional voiceover.

Full implementation in private repo.
"""

from pathlib import Path


def build_video(
    photos: list[dict],
    captions: dict,
    voiceover_path: Path | None,
    output_path: Path,
    platform: str = "tiktok",
) -> Path:
    """
    Assemble a vertical video from selected photos.

    - Ken Burns motion on each photo
    - Animated caption overlay
    - Logo/watermark burn-in
    - Voiceover audio track (if provided), else music bed
    - Output: 1080x1920, H.264, AAC

    Returns path to rendered video file.
    """
    ...

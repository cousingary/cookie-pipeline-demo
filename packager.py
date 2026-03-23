"""
Output package builder.
Bundles the completed video, watermarked photos, script, captions,
and metadata into a structured ready/ directory.

Full implementation in private repo.
"""

from pathlib import Path


def build_package(
    listing_name: str,
    selected_photos: list[dict],
    all_photos_watermarked: list[Path],
    details: dict,
    ssml_script: str,
    plain_script: str,
    captions: dict,
    platform_shots: dict,
    voiceover_path: Path | None,
    ready_dir: Path,
) -> Path:
    """
    Write all pipeline outputs to ready/<listing_name>/:
        video.mp4
        thumbnail.jpg
        voiceover.mp3       (if TTS was rendered)
        script.ssml
        script.txt
        captions.json       (per-platform)
        metadata.json       (title, price, location, features)
        photos/             (watermarked, numbered)

    Returns path to the completed output directory.
    """
    ...

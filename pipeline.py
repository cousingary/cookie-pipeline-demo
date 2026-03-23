"""
Main pipeline: process a single listing folder.
Called by the watcher when a new folder appears in inbox/.

Full implementation in private repo.
"""

from pathlib import Path


def process_listing(listing_dir: Path, ready_dir: Path) -> Path:
    """
    Full pipeline for one listing folder.

    Steps:
        1. extract_property_details()     — AI vision: title, price, location, features
        2. select_best_photos()           — pick best 7 photos with motion cues
        3. write_thai_script()            — Thai SSML voiceover script
        4. write_platform_captions()      — TikTok, Reels, Shorts, Facebook captions
        5. process_listing_photos()       — clean photos for video (no watermark)
        6. process_all_photos_watermarked() — all photos with logo for social/web
        7. render_voiceover()             — Google Cloud TTS (if TTS_ENABLED)
        8. build_package()                — bundle everything into ready/ output

    Returns:
        Path to the completed output package in ready_dir.
    """
    ...

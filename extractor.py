"""
Property detail extraction using AI vision.
Analyzes listing photos to identify title, price, location, and features.

Full implementation in private repo.
"""

from pathlib import Path


def extract_property_details(listing_dir: Path) -> dict:
    """
    Send listing photos to AI vision model.
    Returns structured property details: title, price, location, features, all_photos.
    """
    ...


def select_best_photos(listing_dir: Path, details: dict, count: int = 7) -> list[dict]:
    """
    Score and rank photos for video suitability.
    Returns top `count` photos with motion cue annotations.
    """
    ...


def suggest_platform_shot_orders(selected_photos: list[dict]) -> dict:
    """
    Returns per-platform recommended shot sequences
    (TikTok, Reels, Shorts, Facebook each have different pacing preferences).
    """
    ...

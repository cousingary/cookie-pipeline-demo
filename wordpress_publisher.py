"""
WordPress REST API publisher.
Posts the listing as a property post with photos, video embed, and metadata.

Full implementation in private repo.
"""

from pathlib import Path


def publish_listing(package_dir: Path, metadata: dict) -> str:
    """
    Create a WordPress post via REST API.
    Uploads photos to media library, embeds video, sets custom fields.
    Returns the published post URL.
    """
    ...

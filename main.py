"""
Entry point for manual pipeline runs.
For automated trigger-based runs, use webhook_server.py instead.

Full implementation in private repo.
"""

import logging
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")


def main():
    """
    Scan the Google Drive inbox for unprocessed listing folders,
    run the full pipeline on each, then move to processed/.

    Usage:
        python3 main.py                     # process all pending listings
        python3 main.py path/to/listing/    # process one specific folder
    """
    ...


if __name__ == "__main__":
    main()

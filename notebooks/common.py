"""Helper file operations common to each file"""
from pathlib import Path


def stream_lines(path: str):
    """Coroutine to get each line from a file as a stream"""
    with Path(path).open("r", encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")

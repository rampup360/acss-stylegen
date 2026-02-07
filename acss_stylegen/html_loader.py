from pathlib import Path
import requests

def load_from_url(url: str) -> str:
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    return r.text

def load_from_file(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")

"""Check profile README structure and link syntax without contacting remote sites."""
import re
from pathlib import Path
from urllib.parse import urlsplit

text = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8")
for heading in ("## About me", "## Technical focus", "## Selected repositories", "## Career interests"):
    assert heading in text, f"Missing profile section: {heading}"
assert len(re.findall(r"^# ", text, re.M)) == 1, "Expected one top-level heading"
assert not any(line.rstrip() != line for line in text.splitlines()), "Trailing whitespace"
for link in re.findall(r"\]\(([^)]+)\)", text):
    parsed = urlsplit(link)
    assert parsed.scheme == "https" and parsed.netloc, f"Expected HTTPS link: {link}"
for project in ("student-performance-analytics", "battery-test-bench-simulator", "ajayalle-portfolio", "map-bookstore-frontend"):
    assert f"https://github.com/ajayalle/{project}" in text, f"Missing project link: {project}"
print("Profile README structure and link syntax checks passed. No third-party dependencies.")

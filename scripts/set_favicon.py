from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
ICON_PATTERN = re.compile(
    r'<link[^>]*rel=["\'][^"\']*icon[^"\']*["\'][^>]*>\s*',
    re.IGNORECASE,
)

def favicon_path(page: Path) -> str:
    depth = len(page.relative_to(ROOT).parent.parts)
    return "../" * depth + "favicon.png"

def main() -> None:
    favicon = ROOT / "favicon.png"
    if not favicon.is_file():
        raise FileNotFoundError(f"Favicon not found: {favicon}")

    updated = 0
    for page in sorted(ROOT.rglob("*.html")):
        if ".git" in page.parts:
            continue
        source = page.read_text(encoding="utf-8")
        link = f'<link rel="icon" type="image/png" href="{favicon_path(page)}">\n'
        cleaned = ICON_PATTERN.sub("", source)
        match = re.search(r"</head\s*>", cleaned, re.IGNORECASE)
        if match is None:
            continue
        result = cleaned[:match.start()] + link + cleaned[match.start():]
        if result != source:
            page.write_text(result, encoding="utf-8")
            updated += 1
    print(f"Updated favicon links in {updated} HTML files.")

if __name__ == "__main__":
    main()

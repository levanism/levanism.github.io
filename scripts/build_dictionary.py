from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent

SOURCE = ROOT / "lang" / "dictionary.txt"
OUTPUT = ROOT / "lang" / "dictionary" / "index.html"


def load_dictionary():
    entries = []

    with SOURCE.open("r", encoding="utf-8-sig") as file:
        for line_number, line in enumerate(file, 1):
            line = line.strip()

            if not line:
                continue

            # Separate translation and pronunciation.
            translation_part, separator, pronunciation_part = (
                line.partition("^")
            )

            parts = translation_part.strip().split(maxsplit=2)

            if len(parts) != 3:
                raise ValueError(
                    f"Invalid dictionary entry at line {line_number}: {line}"
                )

            pos, word, translation = parts

            pronunciation = (
                pronunciation_part.strip() if separator else ""
            )

            if separator and not pronunciation:
                raise ValueError(
                    f"Missing pronunciation at line {line_number}: {line}"
                )

            entries.append({
                "pos": pos,
                "word": word,
                "translation": translation,
                "pronunciation": pronunciation
            })

    return entries


def generate_html(entries):
    rows = []

    for entry in entries:
        pos = escape(entry["pos"])
        word = escape(entry["word"])
        translation = escape(entry["translation"])
        pronunciation = escape(entry["pronunciation"])

        rows.append(f"""
                <tr>
                    <td><span class="pos">{pos}</span></td>
                    <td class="word">{word}</td>
                    <td>{translation}</td>
                    <td class="pronunciation">{pronunciation}</td>
                </tr>
        """)

    dictionary_rows = "\n".join(rows)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <meta name="description" content="Dictionary">

    <link rel="icon" type="image/png" href="../../favicon.png">

    <title>Dictionary</title>

    <style>
        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            background: #f5f6f8;
            color: #202938;
            font-family: Arial, sans-serif;
            line-height: 1.6;
        }}

        header {{
            background: #10243b;
            color: white;
            padding: 28px 20px;
        }}

        header h1 {{
            max-width: 900px;
            margin: 0 auto;
            font-size: 28px;
            font-weight: 600;
        }}

        main {{
            max-width: 900px;
            margin: 40px auto;
            padding: 0 20px;
        }}

        .table-wrapper {{
            overflow-x: auto;
            background: white;
            border-radius: 8px;
        }}

        .dictionary {{
            width: 100%;
            border-collapse: collapse;
            background: white;
        }}

        .dictionary th,
        .dictionary td {{
            padding: 13px 16px;
            text-align: left;
            border-bottom: 1px solid #e8ebef;
        }}

        .dictionary th {{
            background: #edf1f5;
            font-weight: 600;
            white-space: nowrap;
        }}

        .dictionary tr:last-child td {{
            border-bottom: none;
        }}

        .pos {{
            display: inline-block;
            padding: 3px 9px;
            border-radius: 4px;
            background: #e9eef5;
            color: #304966;
            font-size: 12px;
        }}

        .word {{
            font-weight: 600;
        }}

        .pronunciation {{
            color: #66758a;
            font-family: serif;
            white-space: nowrap;
        }}

        @media (max-width: 600px) {{
            .dictionary th,
            .dictionary td {{
                padding: 10px;
            }}
        }}
    </style>
</head>

<body>
    <header>
        <h1>Dictionary</h1>
    </header>

    <main>
        <div class="table-wrapper">
            <table class="dictionary">
                <thead>
                    <tr>
                        <th>Part of Speech</th>
                        <th>Word</th>
                        <th>English Translation</th>
                        <th>Pronunciation</th>
                    </tr>
                </thead>

                <tbody>
                    {dictionary_rows}
                </tbody>
            </table>
        </div>
    </main>
</body>
</html>
"""


def sort_dictionary_file():
    original = SOURCE.read_text(encoding="utf-8-sig")
    lines = original.splitlines()
    lines.sort(key=lambda line: line.strip().split(maxsplit=2)[1].casefold())
    sorted_content = "\n".join(lines)

    if original.endswith("\n"):
        sorted_content += "\n"

    SOURCE.write_text(sorted_content, encoding="utf-8")


def main():
    if not SOURCE.exists():
        raise FileNotFoundError(
            f"Dictionary source not found: {SOURCE}"
        )

    sort_dictionary_file()
    entries = load_dictionary()

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    html = generate_html(entries)

    OUTPUT.write_text(html, encoding="utf-8")

    print(f"Generated: {OUTPUT}")
    print(f"Total entries: {len(entries)}")


if __name__ == "__main__":
    main()

"""Check chapter numbering, reading order, and exercises in both print editions."""
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

book = Path("exports/modernClassicalMechanics")
sources = [p.read_text() for folder in ("chapters", "problems")
           for p in sorted(Path(folder).glob("*.md"))]
points = re.findall(r"^```\{exercise\} (\d+) points$", "\n".join(sources), re.M)
solutions = sum(text.count("```{solution} ") for text in sources)


def check_order(path, headings):
    # Word stores numbers in separate runs. PDF extraction inserts spaces.
    compact = "".join(headings.split())
    expected = ["Preface", "How to use a chapter"]
    for number, source in enumerate(sources, 1):
        title = re.search(r"^# (.+)$", source, re.M)[1]
        if title.startswith("Problem Set "):
            expected.append(title)
        else:
            expected.append(f"{number}{title}")
    expected.append("Resources")
    for heading in expected:
        _, found, compact = compact.partition("".join(heading.split()))
        if not found:
            raise SystemExit(f"{path} has a missing or out-of-order heading: {heading}")
    front = headings.split("Introduction to Classical Mechanics", 1)[0]
    back = headings.split("Problem Set 1", 1)[-1]
    if re.search(r"^\s*\d+\.\d+", front + "\n" + back, re.M):
        raise SystemExit(f"{path} has chapter numbering outside the main text")


def check(path, text):
    text = " ".join(text.split())
    if re.findall(r"Exercise \d+ \((\d+) points\)", text) != points:
        raise SystemExit(f"{path} has missing or incorrect homework point values")
    if len(re.findall(r"Solution to Exercise \d+", text)) != solutions:
        raise SystemExit(f"{path} has missing or unresolved practice solutions")
    print(f"{path} contains {len(points)} graded exercises and {solutions} numbered solutions.")


pdf = book.with_suffix(".pdf")
layout = subprocess.check_output(["pdftotext", "-layout", pdf, "-"], text=True)
contents = re.search(r"Contents\s+Preface\b.*?^Resources\s+\d+.*?\f", layout, re.M | re.S)
if not contents:
    raise SystemExit(f"{pdf} is missing the table of contents")
check_order(pdf, contents[0])
check(pdf, subprocess.check_output(["pdftotext", pdf, "-"], text=True))
if sys.argv[1:] != ["pdf"]:
    docx = book.with_suffix(".docx")
    with ZipFile(docx) as archive:
        document = ET.fromstring(archive.read("word/document.xml"))
    headings = ["".join(p.itertext()) for p in document.iterfind(".//{*}p")
                if (style := p.find("./{*}pPr/{*}pStyle")) is not None
                and any(value in ("Heading1", "Heading2") for value in style.attrib.values())]
    check_order(docx, "\n".join(headings))
    check(docx, "".join(document.itertext()))

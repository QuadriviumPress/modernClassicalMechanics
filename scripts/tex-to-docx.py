#!/usr/bin/env python3
import argparse
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "node_modules/@quadriviumpress/myst-tools"))
from tex_to_docx import main, flatten

BOOK = "modernClassicalMechanics"


def word_source(master):
    """Use MyST's printed exercise numbers in place of Pandoc's [ex:...] text."""
    body = flatten(master)
    # Keep the preface and problem sets outside the numbered chapters in Word.
    body = body.replace(r"\chapter{Preface}", r"\chapter*{Preface}")
    front, first, rest = body.partition(r"\chapter{")
    chapters, boundary, back = rest.partition(r"\part{Problem sets}")
    if not first or not boundary:
        raise ValueError("Expected numbered chapters followed by problem sets")
    body = (front.replace(r"\section{", r"\section*{") + first + chapters + boundary
            + back.replace(r"\chapter{", r"\chapter*{").replace(r"\section{", r"\section*{"))
    body = re.sub(r"^\\(subsection|subsubsection)\{", r"\\\1*{", body, flags=re.M)
    numbers = {
        label: number for number, label in re.findall(
            r"\\@currentlabel\{([^}]+)\}\\makeatother\\label\{(ex:[^}]+)\}", body
        )
    }
    return re.sub(
        r"\\ref\{(ex:[^}]+)\}",
        lambda match: rf"\hyperref[{match[1]}]{{{numbers[match[1]]}}}",
        body,
    ) + "\n\\end{document}\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--tex-dir", type=Path, default=Path(f"exports/{BOOK}_pdf_tex"))
    parser.add_argument("--master", default=f"{BOOK}.tex")
    args, _ = parser.parse_known_args()
    master = args.tex_dir / args.master
    if not master.exists() or {"-h", "--help"}.intersection(sys.argv):
        raise SystemExit(main(BOOK, notebook=True))
    with NamedTemporaryFile(mode="w", suffix=".tex", encoding="utf-8") as source:
        source.write(word_source(master))
        source.flush()
        sys.argv.extend(["--master", source.name])
        raise SystemExit(main(BOOK, notebook=True))

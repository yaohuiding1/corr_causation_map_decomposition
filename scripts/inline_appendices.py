"""Generate the equation-number lookup from the canonical inline appendices."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
APPENDICES = "ABCDE"


def generate_appendix_label_map():
    """Keep numbered main-text appendix links aligned with the inline sources."""
    output = ROOT / "build"
    output.mkdir(exist_ok=True)
    label_map = ["% Generated from appendices/inline_appendix_*.tex.\n"]

    for letter in APPENDICES:
        source = (ROOT / "appendices" / f"inline_appendix_{letter}.tex").read_text()
        if rf"\section*{{Appendix {letter}:" not in source:
            raise ValueError(f"Missing Appendix {letter} heading")
        if rf"\renewcommand{{\theequation}}{{{letter}-\arabic{{equation}}}}" not in source:
            raise ValueError(f"Missing Appendix {letter} equation numbering")
        labels = re.findall(r"\\label\{(" + letter + r"-eq:[^}]+)\}", source)
        if not labels or len(labels) != len(set(labels)):
            raise ValueError(f"Missing or duplicate Appendix {letter} equation labels")
        for number, label in enumerate(labels, 1):
            label_map.append(
                rf"\expandafter\def\csname AppendixLabel{letter}{number}\endcsname{{{label}}}" + "\n"
            )

    (output / "appendix_label_map.tex").write_text("".join(label_map))


if __name__ == "__main__":
    generate_appendix_label_map()

"""Build the manuscript with its canonical inline appendices."""
from pathlib import Path
import os
import platform
import shutil
import subprocess
import tempfile

from inline_appendices import generate_appendix_label_map

ROOT = Path(__file__).resolve().parents[1]
MAIN = "corr_causation_map_decomposition-v2"


def run(command, cwd):
    print("Running: " + " ".join(command), flush=True)
    result = subprocess.run(command, cwd=cwd, env=ENV, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode:
        print(result.stdout)
        raise SystemExit(result.returncode)


def latex(name, cwd, outdir="build"):
    run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
         "-outdir=" + str(outdir), name + ".tex"], cwd)


ENV = os.environ.copy()
ENV.setdefault("TEXMFVAR", str(Path(tempfile.gettempdir()) / "codex-texmfvar"))


def prepare_biber(tool_dir):
    """Work around a TeX Live macOS universal Biber extraction failure."""
    biber = shutil.which("biber")
    if biber is None:
        raise SystemExit("Biber is required to build the APA 7 references.")
    probe = subprocess.run([biber, "--version"], capture_output=True, text=True)
    if probe.returncode == 0:
        return
    if "binary with lipo failed" not in probe.stdout + probe.stderr:
        raise SystemExit("Biber failed: " + probe.stdout + probe.stderr)
    lipo = shutil.which("lipo")
    if lipo is None:
        raise SystemExit("Biber failed and lipo is unavailable: " + probe.stderr)
    thin_biber = Path(tool_dir) / "biber"
    subprocess.run([lipo, biber, "-thin", platform.machine(),
                    "-output", str(thin_biber)], check=True)
    ENV["PATH"] = str(tool_dir) + os.pathsep + ENV.get("PATH", "")


def main():
    (ROOT / "build").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="manuscript-tools-") as tool_dir:
        prepare_biber(tool_dir)
        generate_appendix_label_map()
        with tempfile.TemporaryDirectory(prefix="manuscript-final-") as final_build:
            latex(MAIN, ROOT, final_build)
            source = Path(final_build)
            destination = ROOT / "build"
            for suffix in (".aux", ".bbl", ".blg", ".log", ".out", ".pdf"):
                artifact = source / (MAIN + suffix)
                if artifact.exists():
                    shutil.copy2(artifact, destination / artifact.name)

    print("Built build/" + MAIN + ".pdf", flush=True)


if __name__ == "__main__":
    main()

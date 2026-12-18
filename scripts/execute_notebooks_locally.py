#!/usr/bin/env python3
"""
Execute workshop Colab notebooks locally in-place so live OBIS + ERDDAP outputs,
interactive Folium maps, and 300-DPI figures are saved inside the .ipynb file
for instant Quarto rendering on GitHub Pages (with `eval: false` in _quarto.yml).

Usage (from the repository root):
    python scripts/execute_notebooks_locally.py
"""

import argparse
from pathlib import Path
import nbformat
from nbclient import NotebookClient


def execute_notebook_inplace(nb_path: Path, timeout: int = 600) -> None:
    print(f"Executing {nb_path} ...")
    with nb_path.open("r", encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)

    client = NotebookClient(
        nb,
        timeout=timeout,
        kernel_name="python3",
        resources={"metadata": {"path": str(nb_path.parent)}},
    )
    client.execute()

    # Strip any vendor-specific datawrangler MIME outputs if present
    for cell in nb.cells:
        if cell.get("cell_type") == "code":
            for out in cell.get("outputs", []):
                data = out.get("data", {})
                if "application/vnd.microsoft.datawrangler.viewer.v0+json" in data:
                    del data["application/vnd.microsoft.datawrangler.viewer.v0+json"]

    with nb_path.open("w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"Finished & saved outputs in {nb_path} ({nb_path.stat().st_size:,} bytes)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Pre-execute workshop Colab .ipynb files locally.")
    parser.add_argument(
        "--include-ode",
        action="store_true",
        help="Also re-execute tutorial/ode-obis-edna-distribution.ipynb (already pre-rendered by default).",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    targets = [repo_root / "tutorial" / "pacific-cod-obis-sst-python.ipynb"]
    if args.include_ode:
        targets.append(repo_root / "tutorial" / "ode-obis-edna-distribution.ipynb")

    for nb_file in targets:
        if not nb_file.exists():
            raise FileNotFoundError(f"Notebook not found: {nb_file}")
        execute_notebook_inplace(nb_file)

    print("\nAll requested notebooks executed! Commit the updated .ipynb file(s) in GitHub Desktop and Push.")


if __name__ == "__main__":
    main()

"""Read-only repository checks. Python 3.10+, standard library only."""
from __future__ import annotations

import argparse
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import unquote

SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache",
             "node_modules", "dist", "build"}
LINK_PATTERN = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
NUMBERED_DIR = re.compile(r"^\d{2}[-_].+")


@dataclass(frozen=True)
class Finding:
    severity: str
    rule: str
    path: str
    message: str


def iter_files(root: Path):
    """Yield files except those under common generated directories."""
    for path in root.rglob("*"):
        if path.is_file() and not any(
            part in SKIP_DIRS for part in path.relative_to(root).parts
        ):
            yield path


def check_module_readmes(root: Path) -> list[Finding]:
    findings = []
    for folder in root.iterdir():
        if folder.is_dir() and NUMBERED_DIR.match(folder.name):
            if not (folder / "README.md").is_file():
                findings.append(Finding(
                    "WARN", "module-readme", folder.name,
                    "Numbered learning folder is missing README.md.",
                ))
    return findings


def check_markdown_links(root: Path, markdown_files: list[Path]) -> list[Finding]:
    findings = []
    root = root.resolve()
    for markdown_file in markdown_files:
        try:
            content = markdown_file.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        for raw_target in LINK_PATTERN.findall(content):
            target = raw_target.strip()
            if (not target or target.startswith(("#", "http://", "https://",
                                                  "mailto:", "tel:"))):
                continue
            target = target.split("#", 1)[0].split("?", 1)[0]
            if not target:
                continue
            resolved = (markdown_file.parent / unquote(target)).resolve()
            try:
                resolved.relative_to(root)
            except ValueError:
                continue
            if not resolved.exists():
                findings.append(Finding(
                    "WARN", "local-link",
                    markdown_file.relative_to(root).as_posix(),
                    f"Local link target does not exist: {raw_target}",
                ))
    return findings


def build_report(root: Path) -> dict:
    root = root.resolve()
    files = list(iter_files(root))
    markdown = [p for p in files if p.suffix.lower() == ".md"]
    python = [p for p in files if p.suffix.lower() == ".py"]
    tests = [p for p in python if p.name.startswith("test_")
             or p.parent.name == "tests"]
    modules = [p for p in root.iterdir()
               if p.is_dir() and NUMBERED_DIR.match(p.name)]

    findings = check_module_readmes(root)
    findings.extend(check_markdown_links(root, markdown))
    findings.sort(key=lambda item: (item.severity, item.path, item.rule))
    return {
        "root": str(root),
        "inventory": {
            "python_files": len(python), "markdown_files": len(markdown),
            "test_files": len(tests), "numbered_learning_folders": len(modules),
        },
        "findings": [asdict(item) for item in findings],
        "summary": {
            "errors": sum(x.severity == "ERROR" for x in findings),
            "warnings": sum(x.severity == "WARN" for x in findings),
            "informational": sum(x.severity == "INFO" for x in findings),
        },
    }


def render_markdown(report: dict) -> str:
    inv, summary = report["inventory"], report["summary"]
    lines = [
        "# Repository Intelligence Report", "",
        f"**Root:** {report['root']}", "", "## Inventory", "",
        f"- Python files: {inv['python_files']}",
        f"- Markdown files: {inv['markdown_files']}",
        f"- Test files: {inv['test_files']}",
        f"- Numbered learning folders: {inv['numbered_learning_folders']}",
        "", "## Findings", "",
    ]
    if report["findings"]:
        for item in report["findings"]:
            lines.append(
                f"- **[{item['severity']}] {item['rule']}** "
                f"{item['path']} — {item['message']}"
            )
    else:
        lines.append("No findings from the checks implemented in this version.")
    lines.extend([
        "", "## Summary", "", f"- Errors: {summary['errors']}",
        f"- Warnings: {summary['warnings']}",
        f"- Informational: {summary['informational']}", "",
        "> Advisory only. Review findings manually; this does not prove code is correct or secure.",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", help="Repository root")
    parser.add_argument("--output", default="repository-intelligence-report.md")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    if not root.is_dir():
        parser.error(f"Not a directory: {root}")
    report = build_report(root)
    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_markdown(report), encoding="utf-8")
    print("Repository Intelligence Report")
    print(f"Root: {root}")
    print(f"Python files: {report['inventory']['python_files']}")
    print(f"Markdown files: {report['inventory']['markdown_files']}")
    print(f"Test files: {report['inventory']['test_files']}")
    print(f"Warnings: {report['summary']['warnings']}")
    print(f"Report: {output}")
    print("Read-only scan complete. Review findings before making changes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

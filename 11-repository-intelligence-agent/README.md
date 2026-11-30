# 11 — Repository Intelligence Agent

![Repository intelligence workflow](assets/repository-intelligence-flow.svg)

Build a local, read-only assistant that inspects a repository and creates a quality report.

## What this first version checks
- Numbered learning folders missing README.md.
- Broken relative file/folder links in Markdown.
- Counts Python files, Markdown files, test files, and numbered modules.
- Writes a human-readable report.

## Safety boundary
This is deterministic Python, not yet an LLM agent. It does not connect to GitHub, Dots, or a model; does not upload files; does not execute repository code; and does not edit, commit, push, merge, or delete anything. It only reads the selected folder and writes the report path you specify.

## Run it

Python 3.10+; standard library only.

Windows PowerShell:
```powershell
python 11-repository-intelligence-agent\repo_inspector.py . --output $env:TEMP\repo-report.md
python -m unittest discover -s 11-repository-intelligence-agent\tests -v
```

Linux / WSL2:
```bash
python 11-repository-intelligence-agent/repo_inspector.py . --output /tmp/repo-report.md
python -m unittest discover -s 11-repository-intelligence-agent/tests -v
```

## Example report

Exact counts depend on your checkout.

```text
Repository Intelligence Report
Python files: 42
Markdown files: 31
Test files: 8
Warnings: 2
Report: /tmp/repo-report.md
Read-only scan complete. Review findings before making changes.
```

The report lists each finding with its rule, source path, and explanation. The scanner checks local Markdown targets; it does not validate remote URLs or every GitHub-specific anchor format.

## Code walkthrough
- iter_files walks the repository while skipping common generated folders.
- check_module_readmes checks numbered learning folders for README.md.
- check_markdown_links validates relative Markdown link targets.
- build_report combines findings and file inventory.
- render_markdown creates the report.
- main handles command-line arguments and output.

## Learner exercise
1. Run the scanner against your local checkout.
2. Open the report and manually verify each warning.
3. Fix one issue yourself.
4. Run it again and compare the reports.
5. Add a unit test before adding a new scanner rule.

## Future roadmap

| Stage | Capability | Safety |
|---|---|---|
| 1 | Local deterministic checks (this version) | Read-only |
| 2 | LLM explains and prioritizes findings | Preserve evidence and paths |
| 3 | LLM proposes a patch | Never auto-apply |
| 4 | Create feature-branch changes | Review diff and tests |
| 5 | Open a pull request | Human approval and least privilege |

## Interview questions

**Why begin with deterministic checks?** They provide repeatable evidence and a baseline that can be tested before adding probabilistic model output.

**How do you reduce false positives?** Use narrow rules, tests, exclusions where justified, and human verification of evidence.

**Why read-only first?** A scanner should prove it can identify issues before it is allowed to change the system.

**How would you add GitHub integration?** Use least privilege, a feature branch, inspectable diffs, CI tests, auditability, and explicit approval before merge.

## Completion checklist
- [ ] Run the scanner locally.
- [ ] Understand the findings and evidence.
- [ ] Run all unit tests.
- [ ] Review the report manually.
- [ ] Explain why this is a deterministic foundation, not yet an autonomous LLM agent.

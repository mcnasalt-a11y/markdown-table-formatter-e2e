# Markdown Table Formatter (E2E Test Skill)

A deterministic utility that converts pasted CSV text into a clean Markdown
table. It decides column alignment and escapes pipes; it refuses to execute
code, make network calls, or handle any input other than plain CSV text.

This is a Vibestreet end-to-end test skill created to exercise the full
creator submission pipeline: repo ownership verification, pack validation,
and the security scan pipeline (semgrep, trivy, gitleaks, clamav, yara).

Usage: `cat input.csv | python3 formatter.py`

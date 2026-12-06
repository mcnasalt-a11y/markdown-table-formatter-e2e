# Workflow: Convert CSV to Markdown

Input: raw CSV text pasted by the agent.
Steps: run formatter.py with the CSV on stdin; read the Markdown table from stdout.
Output: a GitHub-flavored Markdown table with escaped pipes.

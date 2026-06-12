# tech-writing-tools

A collection of automation tools for technical writing workflows. Built to eliminate repetitive tasks and let writers focus on writing.

These tools were born from real documentation work — managing DITA XML content, coordinating with engineering teams, and handling intake requests across Slack and work item trackers. Each one started as a manual process that took too long.

## Tools

### [Slack Intake Processor](./slack-intake-processor/)

An AI agent that monitors a Slack channel for documentation requests on a daily schedule. It validates completeness, asks follow-up questions when info is missing, creates work items, routes to the right writer, and sends a daily summary.

**Impact:** Eliminated 30-60 minutes of daily manual triage. Requests are acknowledged in minutes instead of hours.

### [Doc Request Skill](./doc-request-skill/)

A Claude Code slash command that lets anyone submit documentation requests through natural language. It classifies complexity (typo fix vs. new feature), only asks for what's actually needed, and creates the work item + Slack post in one step.

**Impact:** Reduced request submission from a 15-field form to a single sentence. Incomplete requests are caught immediately instead of discovered days later.

### [P4 Changelist Automation](./p4-changelist-automation/)

A shell script that automates Perforce changelist creation for documentation workflows. Opens files, creates a properly-formatted changelist, and moves everything into it — one command instead of 5-10 manual steps.

**Impact:** Changelist creation went from 5-10 minutes of error-prone typing to a single command.

### [Resume PDF Generator](./resume-pdf-generator/)

A Python script that generates a clean, single-page resume PDF from structured data. No LaTeX, no Word — version-controlled and reproducible.

## Philosophy

1. **Automate the boring parts.** Writers should write, not copy-paste between Slack and Jira.
2. **Adapt to the user.** A typo report doesn't need the same form as a new feature request.
3. **Never block.** A partial request in the system is better than a complete request that never gets filed.
4. **Dedup before everything.** The worst automation outcome is duplicate work items.

## Tech Stack

- **Shell scripts** for version control automation (Perforce)
- **Python** (ReportLab) for PDF generation
- **YAML + AI prompts** for agent-based automation (Claude Code / MCP)
- **Slack + work item tracker integrations** via MCP (Model Context Protocol)

## Setup

Each tool has its own README with setup instructions. Most require:

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) for the AI-powered tools
- Python 3.9+ for the PDF generator
- Perforce CLI (`p4`) for the changelist tool
- MCP integrations for Slack and your work item tracker

## License

MIT

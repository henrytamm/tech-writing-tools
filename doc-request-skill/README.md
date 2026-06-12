# Doc Request Skill

An AI-powered slash command that lets anyone on your team submit documentation requests through natural language. It adapts to request complexity — a typo fix needs two fields, a new feature needs the full form.

## The Problem

Documentation intake forms are either:
- **Too rigid** — 15 required fields for a simple typo report, so people skip the form entirely and DM writers
- **Too loose** — free-text Slack messages that lack critical details, creating days of back-and-forth

## The Solution

A `/request-doc` command (AI coding tool skill) that:
1. Accepts whatever the stakeholder types — from "fix the typo on the auth page" to a full feature brief
2. **Classifies complexity automatically** (Small / Medium / Large / Limits)
3. **Only asks for what's missing** based on that complexity (max 3 questions)
4. **Routes to the right writer** based on product area
5. **Creates the work item and posts to Slack** in a consistent format

## How It Works

```
User types: /request-doc The batch export API now supports CSV format, shipping in v2.4

AI classifies: Medium (new functionality, moderate detail, no PRD)
AI asks:       "Which product area — API Platform, SDK, or something else?"
User replies:  "API Platform"

AI shows draft:
  === DOC REQUEST DRAFT ===
  Type: Feature Update
  Subject: v2.4 : API Platform : Guide, Release Notes : Batch Export CSV Support
  Description: The batch export API now supports CSV format, shipping in v2.4
  Writer: Jane Smith (from routing table)

User confirms -> work item created, Slack post made, writer notified
```

## Complexity Classification

| LOE | What it is | Required fields | Example |
|-----|-----------|-----------------|---------|
| **Small** | Fix to existing docs | Subject + description | "Rate limit says 100/min, should be 200/min" |
| **Medium** | New/changed feature, moderate info | + release + area | "Added CSV export in v2.4" |
| **Large** | New feature with full context | + doc types + contacts + PRD | Full feature brief with links |
| **Limits** | Config/limits page update | What + SKU + area + priority | "Increase max connections from 10 to 50" |

## Setup

### As a AI coding tool Skill

```bash
# Copy to your AI coding tool commands directory
cp request-doc.md ~/.ai-tools/commands/request-doc.md

# Use it
# In AI coding tool, type: /request-doc [your request]
```

### Customization

Edit `request-doc.md` and update:

1. **Routing table** (Step 4) — map your product areas to writers
2. **Validation rules** (Step 3) — adjust required fields per LOE
3. **Slack format** (Step 6) — match your team's intake channel conventions
4. **Work item fields** (Step 6) — match your tracker's schema

## Design Principles

- **Zero excuses not to file.** A partial request in the system beats a perfect request that never gets submitted.
- **Never ask more than 3 questions.** If info is missing beyond that, use smart defaults and let the writer follow up.
- **Always confirm before creating.** Show the draft, get a "yes."
- **Dry run mode.** Add `--preview` to see what would happen without creating anything.

# Doc Request Skill

An AI-powered slash command that lets anyone on your team submit documentation requests through natural language. It adapts to request complexity — a typo fix needs two fields, a new feature needs the full form.

## The Problem

Documentation intake forms are either:
- **Too rigid** — 15 required fields for a simple typo report, so people skip the form entirely and DM writers
- **Too loose** — free-text messages that lack critical details, creating days of back-and-forth

## The Solution

A `/request-doc` command (AI coding tool skill) that:
1. Accepts whatever the stakeholder types — from "fix the typo on the auth page" to a full feature brief
2. **Classifies complexity automatically** (Small / Medium / Large / Limits)
3. **Only asks for what's missing** based on that complexity (max 3 questions)
4. **Routes to the right writer** via a configurable allocation source
5. **Creates the work item and posts to your intake channel** in a consistent format
6. **Handles "on behalf of" requests** — file for someone else with proper attribution
7. **Supports dry-run mode** — preview what would be created without actually submitting

## How It Works

```
User types: /request-doc The batch export API now supports CSV format, shipping in v2.4

AI classifies: Medium (new functionality, moderate detail, no PRD)
AI asks:       "Which product area — API Platform, SDK, or something else?"
User replies:  "API Platform"

AI submits directly:
  → Posts formatted intake message to #docs-intake
  → Creates work item (Story) assigned to the right writer
  → Replies in thread with work item link
  → Confirms to user with all links
```

## Complexity Classification

| LOE | What it is | Required fields | Example |
|-----|-----------|-----------------|---------|
| **Limits** | Config/limits page update | What + product + area + priority | "Increase max connections from 10 to 50 for Enterprise SKU" |
| **Small** | Fix to existing docs | Subject + description | "Rate limit says 100/min, should be 200/min" |
| **Medium** | New/changed feature, 1-2 pages | + release + area | "Added CSV export in v2.4" |
| **Large** | Multi-page scope, 3+ topics | + doc types + contacts + resource | Full feature brief with multiple deliverables |

### LOE Decision Tree

```
Contains "limit" or "SKU" keywords?        → Limits
  |
Fixing existing content (typo, link, etc)?  → Small
  |
3+ pages OR "new connector/integration"?    → Large
  |
Everything else                             → Medium (safe default)
```

## Key Design Decisions

### No Confirmation Step
The skill submits immediately after gathering info. Why? Because every "Does this look right?" adds friction that discourages filing. The channel post is always visible — if something's wrong, it's trivial to edit.

### Max 3 Questions
If fields are missing beyond what 3 questions can resolve, use smart defaults and let the writer follow up. The goal is **zero excuses not to file**.

### Messaging First, Tracker Second
The intake channel post is the critical path. A post without a work item still gets picked up. A work item without a post is orphaned and invisible to the team.

### On Behalf Of
PMs and writers can file requests for other stakeholders. The skill detects patterns like "on behalf of @Name" and overrides requester attribution.

### Fuzzy Release Acceptance
"Next release", "ASAP", "already shipped", "Q3" — all valid. The skill never re-asks for a more specific version number.

## Setup

### As an AI Coding Tool Skill

```bash
# Copy to your AI tools commands directory
cp request-doc.md ~/.ai-tools/commands/request-doc.md

# Use it
# In your AI coding tool, type: /request-doc [your request]
```

### Customization

Edit `request-doc.md` and update:

1. **Writer allocation source** (Step 4) — point to your team's shared doc, canvas, or config file
2. **Intake channel** (Step 7a) — your team's channel name and ID
3. **Message formats** (Step 7a) — match your team's existing intake format
4. **Work item fields** (Step 7b) — match your tracker's schema (Jira, Linear, GUS, etc.)
5. **Limits owner** (Step 2) — hardcode your team's limits writer
6. **Notification webhook** (Step 7d) — optional, for DM notifications
7. **Fallback writer** (Step 4d) — who gets unrouted requests

### Required Integrations

The skill works with any combination of:
- **Messaging:** Slack, Teams, Discord (via MCP)
- **Work tracking:** Jira, Linear, GUS, Asana, GitHub Issues (via MCP)

Minimum: just messaging. The skill gracefully degrades — if the tracker is unavailable, it posts to the channel and tells the writer to create the work item manually.

## Error Handling Philosophy

- **Never block.** If one integration fails, use what's available.
- **Always try messaging first.** A visible post without a work item > an orphaned work item.
- **Store state on failure.** If the user isn't in the channel, save everything and let them "retry" after joining.
- **Degrade gracefully.** Auth expired? Post anyway with a note. Webhook down? Log it, don't block.

## Design Principles

- **Zero excuses not to file.** A partial request in the system beats a perfect request that never gets submitted.
- **Never ask more than 3 questions.** Missing beyond that? Smart defaults + writer follow-up.
- **No confirmation gates.** Draft and submit in one flow.
- **Dry run mode.** Add `--preview` to see what would happen without creating anything.
- **Accept fuzzy input.** "Next release" is valid. "ASAP" is valid. Don't demand precision the stakeholder doesn't have.

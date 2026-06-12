# Slack Intake Processor

An AI-powered agent that monitors a Slack channel for documentation requests, validates them for completeness, creates work items, and routes them to the right writer — automatically, on a daily schedule.

## The Problem

Documentation teams receive requests through Slack in an unstructured, inconsistent way:
- Requests get lost in channel noise
- Incomplete asks create back-and-forth that delays work by days
- Manual triage takes 30-60 minutes daily
- No single source of truth for what's been acknowledged vs. pending

## The Solution

This agent runs daily and:

1. **Scans** the intake channel for new requests (last 24 hours)
2. **Deduplicates** — skips anything already processed (checks for existing work item links and emoji markers)
3. **Validates** — checks if the request has enough detail to act on, asks follow-up questions if not
4. **Creates** — generates a work item in your tracker with all extracted fields
5. **Routes** — assigns to the correct writer based on product area mapping
6. **Reports** — sends a daily summary DM to the team lead

## Results

- Triage time: **30-60 min/day → 0 min/day** (fully automated)
- Average request-to-acknowledgment time: **hours → minutes**
- Incomplete requests caught before they enter the backlog

## Setup

### Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) or compatible AI agent runner
- Slack MCP integration (for reading/posting messages)
- Work item tracker MCP integration (Jira, Linear, GUS, etc.)

### Configuration

Edit `intake-processor.yaml` and customize:

1. **INTAKE_CHANNEL** — your Slack channel name
2. **TEAM_ROUTING** — map product areas to writer names
3. **allowedTools** — replace with your actual MCP tool names for Slack and your tracker
4. **LOOKBACK_HOURS** — how far back to scan (default: 24)

### Running

```bash
# One-time run
claude-code --agent intake-processor.yaml

# Scheduled (cron — runs daily at 9am)
0 9 * * * claude-code --agent intake-processor.yaml
```

## Customization

### Adding a New Product Area

Add an entry to the `TEAM_ROUTING` section:

```yaml
- area: "New Product"
  writer: "Writer Name"
```

### Changing Validation Rules

The `VALIDATE COMPLETENESS` section in the system prompt defines what fields are required per request type. Add or remove fields as needed for your team's workflow.

### Different Work Item Trackers

Replace the `tracker_*` tool names in `allowedTools` with your tracker's MCP tools. The agent prompt references generic "create work item" actions — update the prompt to match your tracker's field names.

## Architecture

```
Slack Channel (#doc-requests)
        │
        ▼
┌─────────────────────────┐
│   Intake Processor      │
│   (AI Agent - daily)    │
├─────────────────────────┤
│ 1. Read new messages    │
│ 2. Dedup (emoji + links)│
│ 3. Validate fields      │
│ 4. Route by area        │
│ 5. Create work item     │
│ 6. Reply in thread      │
│ 7. Send summary DM      │
└─────────────────────────┘
        │                │
        ▼                ▼
 Work Item Tracker    Slack Thread
 (Jira/Linear/etc)   (confirmation)
```

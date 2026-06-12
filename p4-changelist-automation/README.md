# P4 Changelist Automation

Automates the repetitive steps of creating Perforce changelists for documentation work:

1. Opens files for edit
2. Creates a changelist with a structured, team-consistent description
3. Moves all files into the new changelist

## Why

In a DITA XML documentation workflow, every change touches multiple files (topic XML, ditamap, reltable, parent topic). Manually running `p4 edit`, crafting a description, creating the changelist, and `p4 reopen`-ing each file takes 5-10 minutes of error-prone typing. This script does it in one command.

## Usage

```bash
# Interactive mode — prompts for everything
./create_changelist.sh

# Pre-configured via environment variables
DOC_BASE="/path/to/docs" \
WORK_ITEM="PROJ-1234" \
TITLE="Add rate limiting docs" \
RELEASE="2024.2" \
REVIEWER="jsmith" \
FILES="topics/rate_limiting.xml maps/api.ditamap" \
./create_changelist.sh

# Or use a .env file
cp .env.example .env
# Edit .env with your values
./create_changelist.sh
```

## Configuration

| Variable | Description | Required |
|----------|-------------|----------|
| `DOC_BASE` | Root path to your documentation content | Yes |
| `WORK_ITEM` | Ticket/work item ID | Yes |
| `TITLE` | Brief description of the change | Yes |
| `RELEASE` | Release number | Yes |
| `REVIEWER` | Reviewer username | Yes |
| `FILES` | Space-separated file paths (relative to DOC_BASE) | Yes |
| `CATEGORY` | Change type (default: "Doc Improvement") | No |
| `WORK_ITEM_URL` | Full URL to the work item (auto-generated if not set) | No |

## Adapting to Your Workflow

The changelist description format follows a pattern:
```
[RELEASE][WORK_ITEM][CATEGORY] Title

work-item-url
@rev reviewer@
```

Modify the `CL_DESC` variable in the script to match your team's conventions.

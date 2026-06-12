# Release Note Drafter

Two AI-powered AI-powered skills that automate the end-to-end release note workflow:

1. **`rn-drafter.md`** — Full scaffolding: creates the DITA XML topic, updates the ditamap, reltable, and parent topic, then creates a version control changelist. Takes a feature description and produces publish-ready files.

2. **`rn-short-desc.md`** — Content drafting: generates 3 options for the short description and Where/When/How body paragraphs, following strict style guidelines with examples.

## The Problem

Writing a single release note requires touching 4+ files across a structured DITA documentation system:
- Create a new topic XML file with correct metadata
- Add a topicref to the ditamap under the right section
- Add a relrow to the reltable for "See Also" links
- Update the parent summary table with a link to the new topic
- Create a version control changelist with all files

This takes 30-45 minutes of careful, repetitive work per release note. Multiply by 10+ release notes per cycle and it's an entire day of mechanical file editing.

## The Solution

### `/rn-drafter` — Full Automation (30 min → 2 min)

```
/rn-drafter Batch export now supports CSV format, shipping in v2.4 for the API section
```

The skill:
1. Asks for release timing to determine file paths
2. Collects any missing inputs (editions, dates, setup steps)
3. Syncs and opens files in version control
4. Creates the topic XML with correct metadata and content
5. Updates the ditamap, reltable, and parent topic
6. Creates a changelist/commit with all files

### `/rn-short-desc` — Content Drafting

```
/rn-short-desc We added rate limiting to the public API. 100 req/min for free tier, 1000 for enterprise.
```

The skill:
1. Reads any linked docs or specs for context
2. Drafts 3 short description options (concise → detailed)
3. Explains tradeoffs between each
4. Once chosen, drafts the Where/When/How body paragraphs

## Setup

```bash
# Copy skills to your AI-powered commands directory
cp rn-drafter.md ~/.ai-tools/commands/rn-drafter.md
cp rn-short-desc.md ~/.ai-tools/commands/rn-short-desc.md
```

Then customize the `Configuration` section in `rn-drafter.md`:
- Set your content root path
- Configure file path patterns for your DITA structure
- Map your section names to parent topic files
- Set your edition codes

## Adapting to Your Documentation System

These skills are designed for DITA XML documentation with Perforce or Git. To adapt:

### Different VCS
The drafter supports both Perforce and Git. Set `VCS_TOOL` in the config and the appropriate commands are used.

### Different File Structure
Update the path patterns in the Configuration section to match your ditamap layout, topic directory structure, and naming conventions.

### Different Content Model
If you don't use DITA, replace the XML template in Step 3 with your format (Markdown, reStructuredText, AsciiDoc, etc.). The workflow logic — collect inputs, create file, update index, create changelist — remains the same.

### Different Style Guidelines
The `rn-short-desc.md` skill encodes specific writing patterns (third person lead, imperative lead, em-dash asides). Replace the examples and rules with your team's style guide.

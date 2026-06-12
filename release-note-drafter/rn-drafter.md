---
argument-hint: "Feature title, short desc, editions, availability date, setup steps, section, ticket number, see also links"
description: "Draft a release note: creates DITA XML topic, updates ditamap, reltable, parent topic, and creates a version control changelist"
---

You are drafting a release note for a documentation set. Your **first question** must always be to ask for the **release timing**. This determines the file paths for all content.

### Release Timing

Ask the user: **"What's the release timing? (e.g., May 2025 monthly, or core Spring 2025)"**

- **Monthly releases** (e.g., "May 2025"): path uses `CONTENT_ROOT/RELEASE_NUMBER/patch/...`
- **Core releases** (e.g., "Spring 2025 core"): path uses `CONTENT_ROOT/RELEASE_NUMBER/main/...`

Once you have the release timing, determine the release number and path variant (patch vs main).

Known release numbers and seasonal mapping:
- Configure your own release number mapping here, e.g.:
  - 100 = Spring 2025 (core). Monthly: Feb-Apr 2025 use 100 patch.
  - 102 = Summer 2025 (core). Monthly: May-Jul 2025 use 102 patch.
  - 104 = Fall 2025 (core). Monthly: Aug-Oct 2025 use 104 patch.

After determining the base path, collect the remaining inputs (ask for any that are missing from the user's prompt):

1. **Feature name/title** — used in `<title>` and references
2. **Short description** — used in `<shortdesc>`
3. **Editions** — which product editions support this feature
4. **Government Cloud / special environments** — whether the feature is available in restricted environments
5. **When** — availability date. Format: "This functionality is available starting in [Month] [Year]."
6. **How** — setup/usage instructions for the user
7. **Section** — which category in the ditamap this belongs under
8. **Ticket number** — the work item number (e.g., PROJ-1234)
9. **See Also links** — external documentation URLs and their link text for the reltable

User's input: $ARGUMENTS

## Configuration

```yaml
# CUSTOMIZE: Set these for your documentation project
CONTENT_ROOT: "/path/to/doc/content"
PRODUCT_NAME: "Your Product"
VCS_TOOL: "p4"  # or "git"

# File path patterns (relative to release base path)
TOPICS_DIR: "topics/product_area/"
MAPS_DIR: "maps/product_area/"
DITAMAP_FILE: "maps/product_area/product.ditamap"
RELTABLE_FILE: "maps/product_area/product_reltable.ditamap"
PARENT_TOPIC_FILE: "topics/product_area/product_overview.xml"

# Topic filename pattern: rn_<product>_<year>_<season>_<feature_slug>.xml
FILENAME_PATTERN: "rn_{product}_{year}_{season}_{feature_slug}.xml"

# Section mapping (category name -> parent topic file)
SECTIONS:
  "Getting Started": "rn_getting_started.xml"
  "Configuration": "rn_configuration.xml"
  "API": "rn_api.xml"
  "Integrations": "rn_integrations.xml"
  "Analytics": "rn_analytics.xml"
  "Security": "rn_security.xml"

# Edition codes for the othermeta element
EDITION_CODES:
  "Developer": "DE"
  "Enterprise": "EE"
  "Performance": "PE"
  "Unlimited": "UE"
```

## Steps

### Step 1: Collect Inputs
**First ask for release timing** to determine the base path. Then collect any remaining inputs from the list above. Generate a `feature_slug` from the feature title (lowercase, underscores, concise).

### Step 2: Sync and Open Files

**For Perforce:**
```bash
p4 sync {BASE_PATH}{DITAMAP_FILE}
p4 sync {BASE_PATH}{RELTABLE_FILE}
p4 sync {BASE_PATH}{PARENT_TOPIC_FILE}

p4 edit {BASE_PATH}{DITAMAP_FILE}
p4 edit {BASE_PATH}{RELTABLE_FILE}
p4 edit {BASE_PATH}{PARENT_TOPIC_FILE}
```

**For Git:**
```bash
git pull origin main
# Create a feature branch
git checkout -b rn/{feature_slug}
```

### Step 3: Create the Topic XML
Create the new file locally, then add it to version control. Use this template:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE concept PUBLIC "-//OASIS//DTD DITA Concept//EN" "concept.dtd">
<concept id="rn_{year}_{season}_{feature_slug}" xml:lang="en-us">
 <title>FEATURE_TITLE</title>
 <shortdesc>SHORT_DESCRIPTION</shortdesc>
 <prolog>
  <metadata>
   <othermeta name="edition" content="EDITION_CODES"/>
  </metadata>
 </prolog>
 <conbody>
  <p><b>Where:</b> WHERE_TEXT</p>
  <p><b>When:</b> WHEN_TEXT</p>
  <p><b>How:</b> HOW_TEXT</p>
 </conbody>
</concept>
```

#### Formatting Rules
- **Bold (`<b>`)**: UI labels (menu items, button names, field names, option names)
- **Code (`<codeph>`)**: API field names, enum values, and code-level identifiers
- **Where paragraph**: List editions. Note restricted environment availability.
- **When paragraph**: State the availability date.
- **How paragraph**: Summarize setup steps. Bold all UI element names.

After creating the file:
```bash
# Perforce
p4 add <local_path_to_new_xml>

# Git
git add <path_to_new_xml>
```

### Step 4: Update the Ditamap
Read the current ditamap and add a `<topicref>` under the correct parent section:

```xml
<topicref href="../../topics/product_area/rn_{year}_{season}_{feature_slug}.xml"/>
```

Add it as the last `<topicref>` child of the matching parent section.

### Step 5: Update the Reltable
Append a new `<relrow>` before the closing `</reltable>` tag:

```xml
<relrow>
  <relcell>
    <topicref href="../../topics/product_area/rn_{year}_{season}_{feature_slug}.xml"/>
  </relcell>
  <relcell>
    <topicref
      href="SEE_ALSO_URL"
      format="html" scope="external">
      <topicmeta>
        <linktext><i>Help</i>: LINK_TEXT</linktext>
      </topicmeta>
    </topicref>
  </relcell>
</relrow>
```

If there are multiple See Also links, add multiple `<topicref>` entries in the second `<relcell>`.

### Step 6: Update the Parent Topic Table
Find the appropriate section table in the parent topic. Add a new row with the feature name and an xref link:

```xml
<entry>Feature Name<p><xref href="rn_{year}_{season}_{feature_slug}.xml">FEATURE_TITLE</xref></p></entry>
```

### Step 7: Create a Changelist / Commit

**For Perforce:**
Create a new pending changelist with a structured description:
```
[RELEASE_NUMBER][TICKET_NUMBER][Category] FEATURE_TITLE

TICKET_URL
@rev REVIEWER@
```

Then move all opened files into the new changelist.

**For Git:**
```bash
git add -A
git commit -m "[RELEASE] [TICKET] Add release note: FEATURE_TITLE"
```

### Step 8: Summary
Show the user:
- The changelist/commit reference
- List of files created/edited
- The full topic XML content for review
- Remind the user to review and submit when ready

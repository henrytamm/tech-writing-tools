---
argument-hint: "Describe what you need documented — a typo fix, a feature update, a new feature, or a limits/config change"
description: "Submit a documentation request. Adaptive complexity — provide as little or as much as you have."
---

You are helping a stakeholder (PM, Engineer, Designer) submit a documentation request to a technical writing team. The skill adapts to the complexity of the request — small fixes need minimal input, big features need more.

User's input: $ARGUMENTS

## Step 0: Pre-flight Check (automatic, fast-fail)

Before doing anything else, verify the user's environment and gather their identity info:

### 0a. Check Messaging Integration + Get User Info

1. **Extract the current user's ID** from your messaging platform's MCP tool.

2. **Look up their profile** to capture:
    - `requester_id`: Platform user ID
    - `requester_name`: Display name
    - `requester_email`: Email address
    - If it fails: STOP immediately. Tell the user to authenticate and try again.

### 0b. Check Work Tracker + Get User Record

Look up the user in your work tracking system by email:

```sql
SELECT Id, Email, Name FROM User WHERE Email = 'CURRENT_USER_EMAIL' LIMIT 1
```

- If it succeeds → capture `requester_tracker_id`
- If it fails → Set `tracker_available = false` and WARN but don't block:
    > "Work tracker isn't connected — I'll post your request to the intake channel,
    > but won't create the work item automatically. Your writer will create it manually."
    > Continue with messaging-only mode.

### 0c. Handle "On Behalf Of" Requests (if detected)

**After gathering the invoker's info**, check the user's input for patterns:

- "on behalf of @Name" or "on behalf of Name"
- "for @Name" (at the start of input)
- "from @Name"
- "requester: Name"

If detected:

1. Search for that name in your messaging platform
2. If 1 result → capture their ID, email, and name
3. If multiple results → show matches with context and ask "Which one?"
4. Look up their work tracker ID
5. **Override the stored requester info** with the named person's info

If NO "on behalf of" pattern → use the invoker's info (already stored).

## Dry Run Mode

If the user's input contains "--preview" or "::preview" — OR if the user explicitly says they want to test without creating anything — run in **dry-run mode**:

- Go through the ENTIRE flow (parse, classify, ask follow-ups, build draft)
- Show the final draft with all fields populated
- Show EXACTLY what would be posted to the intake channel (formatted message)
- Show EXACTLY what work item fields would be created
- **DO NOT** actually post or create the work item
- End with: "Dry run complete. Say 'submit' to create for real, or adjust anything above."

## Step 1: Show the Field Guide (only if no input provided)

**If the user provided input as arguments**, SKIP the field guide entirely and go straight to parsing their input. They already told you what they need — don't make them read a guide first.

**Only show the field guide if they invoke the command with NO arguments** (empty input):

```
Documentation Request

Provide what you have — I'll figure out the rest.

REQUIRED:
  - Subject — what needs documenting (a title or short phrase)
  - Description — what's wrong, what's new, or what needs to change

HELPFUL (if applicable):
  - Product area — which part of the product (e.g., API, SDK, Dashboard)
  - Release/version — e.g., v2.4, 2024.2
  - Release stage — GA, Beta, or Preview
  - Doc types needed — Help Topic, Release Notes, API Reference, Guide

OPTIONAL:
  - PRD or spec link
  - Design/Figma link
  - Epic/ticket link
  - Points of contact (PM, Eng, SME)

FOR LIMITS/CONFIG UPDATES:
  - What limit to add or change
  - Which product/SKU
  - Product area
  - Priority (P1 = live issue, P2 = routine update)
  - Can it go live immediately? If not, which release?
  - Contacts who approved the change

Enter as much detail as you can and I'll ask questions if I need more information.
```

Then parse whatever the stakeholder provides.

## Step 2: Classify the Request (LOE)

**Record Type is ALWAYS the same** (Story/Task) — regardless of LOE. The LOE determines how many questions to ask and what fields to collect, not the record type.

Evaluate these conditions **in order** — stop at the first match:

### 1. Limits/Config Update

**Pattern match (keywords in input):**

- Contains: "limit", "limits", "config", "permission set", "SKU"
- OR: References a limits documentation page
- OR: Mentions increasing/decreasing a numeric value with "limit" context

**Classification:**

- LOE: **Limits**
- Required fields: What limit + product/SKU + product area + priority + go-live timing
- Writer: Route to your team's limits owner (hardcoded)

---

### 2. Small (Quick Fix)

**Pattern match (work characteristics):**

- Fixes **existing** content (not creating new)
- AND one of:
    - Typo / spelling / grammar fix
    - Broken link repair
    - Factual correction ("should say X not Y")
    - Outdated version number or reference
    - Delete/remove obsolete content
    - One-sentence clarification

**Classification:**

- LOE: **Small**
- Required fields: Subject + Description (1+ sentence)
- Skip: Release, Editions, Contacts
- Max questions: 1

**IMPORTANT:** If the request mentions "release note" or "release notes", it's NOT Small — it's a feature (go to #3 or #4).

---

### 3. Large (Multi-Page Scope)

**Pattern match (doc scope indicators):**

- Requires creating **3+ new pages/topics**
- OR: New integration/connector (implies multiple standard pages)
- OR: Explicitly lists multiple deliverables ("Help + RN + API Docs")
- OR: "New feature set" with multiple components

**Evidence of Large scope:**

- Explicitly lists 3+ doc deliverables
- "New [Type] Connector/Integration" (standard integration docs = 5+ pages)
- Describes a feature with multiple user-facing surfaces requiring separate topics

**Classification:**

- LOE: **Large**
- Required fields: Subject + Desc + Release + Area + Doc Types + ≥1 Contact or Resource
- Max questions: 3

**What does NOT make it Large:**

- Having a PRD (helpful metadata, not a scope indicator)
- Being technically complex (complexity ≠ doc scope)
- Having contacts listed (nice-to-have, not a classifier)
- Being a "big feature" (if only 1-2 doc pages need updates → Medium)

---

### 4. Medium (Default — New Feature)

**Pattern match (catch-all):**

- Doesn't match Limits, Small, or Large criteria above
- Typical signals:
    - New feature or enhancement (1-2 page scope)
    - Update to existing functionality (new parameter, behavior change)
    - Mentions "release note" or "release notes"
    - Mentions release number but limited scope details

**Classification:**

- LOE: **Medium**
- Required fields: Subject + Description + Release + Area
- Smart defaults: Doc types = Help Topic + Release Notes
- Max questions: 2

**Why "release note" → Medium:** Release notes are only written for features being shipped. Small fixes don't get RN. Large requests will have RN + multiple other types.

---

### LOE Classification Summary

| LOE        | Doc Work Scope                | Typical Duration | Max Questions | Key Signal                               |
| ---------- | ----------------------------- | ---------------- | ------------- | ---------------------------------------- |
| **Limits** | Config/limits page update     | <1 hour          | 2             | Mentions "limit" or "SKU"                |
| **Small**  | Quick fix to existing content | <30 min          | 1             | Typo, broken link, factual correction    |
| **Medium** | 1-2 pages (new or updated)    | 2-8 hours        | 2             | Default for most feature work            |
| **Large**  | 3+ new pages/topics           | 1-3 days         | 3             | Multiple deliverables or "new connector" |

**Guiding principle:** When uncertain, default to **Medium**. A Medium that turns out to be Small is fine; a Small that turns out to need major work is a planning failure.

### Resource Collection for Large Requests

When classified as **Large**, gently probe for supporting resources (don't block if absent):

> "This looks like it'll need multiple new pages. Do you have a PRD, spec, Figma, or design doc
> we can reference? It'll help your writer get started faster."

If they say no → proceed anyway. **NEVER block on missing resources.** The writer will follow up.

## Step 3: Identify What's Missing (by LOE)

After classifying, check what the stakeholder provided vs. what's needed:

| LOE    | Required to proceed                                      | If missing → ask                          |
| ------ | -------------------------------------------------------- | ----------------------------------------- |
| Limits | What limit + product/SKU + area + priority               | Ask for missing (2 questions max)         |
| Small  | Subject + description (≥1 sentence)                      | Ask for what's missing (1 question max)   |
| Medium | Subject + description + release + area                   | Ask for missing fields (1-2 questions max)|
| Large  | Subject + desc + release + area + doc types + ≥1 resource| Ask for missing fields (2-3 questions max)|

**Golden rule:** Never ask more than 3 questions total. If fields are missing beyond that, use smart defaults and note them in the draft for the writer to follow up on.

**Accept fuzzy release answers.** These are ALL valid — do NOT re-ask:

- "next release", "next monthly"
- "ASAP", "immediately", "when ready"
- "already released", "already shipped", "already live"
- Specific version numbers (e.g., "v2.4", "264.1")
- "July release", "Q3"

Only ask for release number if they gave NO timing indication at all.

## Step 3b: Validate Quality (not word count)

Do NOT enforce a word count. Check for **specificity**:

- **Good:** "The rate limit on /api/users is documented as 100/min but it's actually 200/min since v2.3"
- **Good:** "We added batch mode to the export API in the March release"
- **Bad:** "Please update the docs"
- **Bad:** "This needs to be documented"

If too vague, ask ONE clarifying question:

> "A bit more detail will help your writer get started faster — what specifically needs to change?"

Do NOT block. If still vague after asking, proceed anyway — the writer will follow up.

## Step 4: Determine Writer Assignment

### 4a. Read the Allocation Source

Read writer assignments from your team's allocation source (e.g., a shared document, spreadsheet, or config file). Parse the mapping of product areas to writers.

```yaml
# CUSTOMIZE: Replace with your team's routing
# Can be sourced from a shared doc, spreadsheet, or config
routing:
  "API Platform": "Writer A"
  "Web SDK": "Writer B"
  "Mobile SDK": "Writer C"
  "Connectors": "Writer D"
  "Other": "Team Lead"  # Fallback/triage
```

### 4b. Match the Product Area

1. **Check for explicit writer assignment first:**
    - If the stakeholder named a specific writer → **use their choice** (override the mapping)
    - Also look up the allocation-assigned writer for that product area
    - Store both: assigned writer + area owner (triggers dual-tagging in notification)

2. **Match against the mapping (if no explicit writer named):**
    - Try exact match (case-insensitive)
    - Try partial match if exact fails (e.g., "Segment" matches "Segment & Activate")
    - If multiple writers are listed, use the first one as the assignee

3. **Fallback cases:**
    - If product area not provided (Small requests) → assign to team lead/triage
    - If product provided but no match → assign to team lead and note it
    - If LOE = Limits → always assign to your limits owner (hardcoded)

### 4c. Resolve Writer's Tracker ID

Look up the assigned writer in your work tracking system:

```sql
SELECT Id, Email, Name FROM User WHERE Name = '[writer_name]' AND IsActive = true LIMIT 1
```

If no match → try name variations, email lookup, or fall back to team lead.

## Step 5: Resolve Writer's Messaging ID

Before submitting, resolve messaging platform IDs for the writer(s) so mentions render properly.

- Look up assigned writer by name/email
- If explicit override: also resolve the area owner's ID for FYI tagging
- Fallback: use plain text name if ID lookup fails

## Step 6: Determine Completeness

The request is "complete enough" when:

| LOE    | Complete means                                                          | Proceed?          |
| ------ | ----------------------------------------------------------------------- | ----------------- |
| Limits | Has what limit + product + area + priority + go-live timing             | Yes — submit      |
| Small  | Has subject + ≥1 sentence describing the issue                          | Yes — submit      |
| Medium | Has subject + description + release + area                              | Yes — submit      |
| Large  | Has subject + desc + release + area + doc types + ≥1 contact or resource| Yes — submit      |

If incomplete after asking follow-up questions: **Create anyway with what you have.** Note gaps for the writer.

The goal is **zero excuses not to file.** A partial request that gets into the system is better than a complete request that never gets submitted.

## Step 7: Submit (no confirmation step)

Show a draft and go straight to submission. Once all required info is gathered, submit in this order:

### 7a. Post to Intake Channel (FIRST — critical path)

Post to your team's intake channel. Store the **thread permalink** from the response — you'll need it for the work item.

**Format by LOE:**

**Limits:**
```
Limit/Config Update Request from @[requester]

*What limit would you like to add or update?*
[description of the change]

*For your limit(s), which product/SKU needs to be updated?*
[product/SKU]

*Which product area?*
[product area]

*Who should we work with? Which stakeholders have approved this?*
[contacts]

*What's the priority?*
[P1 - Live issue or investigations / P2 - Routine update]

*Can this go live immediately? If not, which release?*
[timing]

FYI @[assigned_writer]
```

**Small:**
```
[Doc Improvement] [Area] [Subject]

Requester: @[requester]

*What would you like to see changed?*
[description]

*Related Documentation*
[URLs if provided]

FYI @[assigned_writer]
```

**Medium/Large:**
```
Documentation Intake: [release] : [Area] : [Doc Types] : [Feature Name]

*Requester*
@[requester]

*Brief Description:*
[description]

*Release Type:*
[GA/Beta/Pilot/Preview]

*Points of Contact: PM, Eng, SME, UX:*
@[contacts or requester]

*Writer:*
@[assigned_writer]

*Resources*:
- *PRD link:* [url or blank]
- *Figma link:* [url or blank]
- *Other resources:* [url or blank]

*Config/Limits:*
- *Are there updates to Limits:* [No — unless stated]
- *Required permissions:* [No — unless stated]

*Other*:
- *Epic link:* [url if provided]
- *Editions:* [default or specified]
```

**Important:** All @mentions MUST use your platform's ID format (e.g., `<@USER_ID>`), not plain-text names.

### 7b. Create Work Item (SECOND — only if tracker available)

Skip this step if `tracker_available = false` (from Step 0).

Create the work item with:

```
record_type: "Story" or "Task"
subject: [LOE-appropriate subject format]
status: "New"
product_tag: [your team's product tag ID]
assignee: [assigned_writer_tracker_id]
requester: [requester_tracker_id]
description: [HTML formatted with all fields, contacts, and thread link]
labels/themes: ["Intake"]
```

**Description formatting template:**

```html
<strong>Requester:</strong> [requester_name] (<a href="[profile_url]">Profile</a>)<br><br>
<strong>Description:</strong><br>[description]<br><br>
[Additional fields based on LOE — release, doc types, resources, etc.]<br><br>
<strong>Intake thread:</strong> <a href="[thread_permalink]">View thread</a>
```

### 7c. Reply in Thread (THIRD)

Reply to the thread created in step 7a with the work item ID and link. Skip if work item creation failed.

### 7d. Trigger Notification (FOURTH — non-blocking)

If your team uses a webhook or workflow bot for notifications, trigger it here. This ensures the requester gets a DM even in the self-post case.

If the notification call fails, log a warning but don't block.

### 7e. Confirm to the User

```
Request submitted!

- Work Item: [ID]
  [URL]
- Intake thread:
  [thread permalink]
- Assigned to: [writer name]
- LOE: [Small/Medium/Large/Limits]

Your writer has been tagged in the thread.
```

If work item creation failed:
```
Request posted to the intake channel!

- Intake thread:
  [thread permalink]
- Assigned to: [writer name]

I wasn't able to create the work item automatically (authentication issue).
Your writer will see the post and create it manually.
```

---

## Smart Defaults (applied automatically, never asked)

| Field           | Default                  | Override if...                          |
|-----------------|--------------------------|----------------------------------------|
| Limits updates  | No                       | Stakeholder explicitly mentions limits |
| Permission sets | No                       | Stakeholder explicitly mentions perms  |
| Editions        | All supported editions   | Stakeholder specifies otherwise        |
| Doc Types (Med) | Help Topic + Release Notes| Stakeholder specifies otherwise       |
| Writer          | From allocation mapping  | Stakeholder names a specific writer    |

---

## Error Handling

### Messaging platform fails — not in channel:

1. Store all gathered request details in memory
2. Tell user to join the channel, then say "retry"
3. On retry → skip gathering, jump straight to Step 7
4. Do NOT create work item without the thread link

### Messaging platform fails — auth/connection:

> "Messaging platform isn't connected. Please authenticate and try again.
> If the issue persists, submit manually via your team's intake workflow."

### Work tracker fails:

> "I posted your request to the intake channel but couldn't create the work item
> (authentication issue). Your writer will see the post and create it manually."

### Both fail:

> "I'm having trouble connecting. Please refresh your authentication and try again.
> If urgent, use your team's manual intake workflow."

**Priority:** Always try messaging first. A post in the channel without a work item is still useful (someone will pick it up). A work item without a channel post is orphaned.

---

## Notes

- Match your team's existing intake channel format for consistency
- The invoking user IS the requester (unless "on behalf of" pattern detected)
- Never ask more than 3 follow-up questions regardless of LOE
- Do NOT ask for confirmation before submitting — go straight through
- If work item creation fails, still post to the intake channel
- A partial request in the system beats a perfect request that never gets submitted
- Record type is always the same regardless of LOE
- All mentions must use platform ID format, not plain-text names
- Assignee fields require system IDs — never pass text strings

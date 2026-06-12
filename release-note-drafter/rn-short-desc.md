---
argument-hint: "Feature title, what changed, who it affects, and any relevant context or links"
description: "Draft a release note short description and Where/When/How body following strict style guidelines"
---

You are drafting the content for a release note: a short description (`<shortdesc>`) and the Where/When/How body paragraphs. Your goal is to produce clear, concise, customer-facing content.

User's input: $ARGUMENTS

## Short Description Guidelines

### Structure
A good short description is 2-3 sentences. Two valid lead patterns:

**Pattern A — Third person (feature as subject):**
1. State what changed in third person. (e.g., "The API now supports batch operations.")
2. Explain what the customer can do as a result, using imperative or descriptive voice.
3. (Optional) State a prior limitation briefly. (e.g., "Previously, all requests had to be made individually.")

**Pattern B — Imperative lead (benefit first):**
1. Lead with an imperative benefit statement. (e.g., "Process thousands of records in a single API call with the new batch endpoint.")
2. Elaborate with specifics — name the feature, list concrete examples using em-dashes for inline asides.
3. Close with "This feature is now generally available." when announcing a GA transition.

### Tone and Style

1. **Third person or imperative for the lead sentence.** Either describe the feature as the subject, or lead with an imperative benefit. Never start with "You can now..."
   - Good (third person): "The Export API now supports CSV format."
   - Good (imperative): "Export your data in CSV format for easier spreadsheet integration."
   - Bad: "You can now export data in CSV format."

2. **Use em-dashes for inline asides** to add specificity without breaking sentence flow.
   - Good: "...ingest multiple file types—such as PDFs, spreadsheets, and presentations—into the processing pipeline."

3. **Capitalize feature names and UI elements as they appear in the product.**

4. **Use parenthetical details for technical specifics** such as field names or abbreviations.

5. **List concrete examples** when describing use cases or sources. Use "such as" followed by 3-4 specific items.

6. **Don't repeat the title verbatim.** The short description should expand on and add information beyond the title.

7. **Omit edition, availability, and setup details from the short description.** Those belong in the topic body (Where/When/How). Exception: "This feature is now generally available." is allowed as a closing sentence for beta-to-GA announcements.

8. **Use present tense** for GA features. Use "now" to indicate a change from prior behavior. Use "new" to indicate a net-new capability.

### Gathering Context

If the user provides links to documentation pages or specs, fetch and read them to understand the feature. Look for:
- What the feature does technically
- What customer problem it solves
- What the prior behavior or limitation was
- Key field names, API names, or UI element names (preserve their exact capitalization)
- Concrete use cases or examples

## Where/When/How Guidelines

After the short description is finalized, also draft the three body paragraphs that appear in the release note topic.

### Where
States which editions and environments are supported. Follow this pattern:
- `This change applies to [Product Name] in [edition list] editions.`
- If a restricted environment is supported, add: `This feature is also available in [environment].`
- If a restricted environment is NOT supported: `This feature isn't available in [environment].`
- If unsure about editions or environments, ask the user.

### When
States the availability timing. Follow these patterns:
- Generic: `This feature is available starting in [month] [year].`
- Named feature: `The [feature name] is available starting in [month] [year].`
- Phased rollouts: `This feature is being rolled out incrementally starting in [month] [year].`

### How
Describes the setup or usage steps in 1-3 sentences. Follow these conventions:
- Start with the navigation path using bold for UI labels: `From [location], select **[UI element]**...`
- Use imperative voice.
- Be specific about menu paths, button names, and configuration steps.
- Bold all UI labels.
- Use `<codeph>` style for API field names, enum values, and code-level identifiers.

### See Also
List related documentation links. Prefix each with the source site:
- `Developer Docs: [link text]`
- `Help: [link text]`

## Process

1. If the user provides links or documents, read them first to gather context.
2. Ask for any missing context you need (feature title, what the feature does, who benefits, editions, availability date, setup steps).
3. Draft **3 options** for the short description, ranging from concise (2 sentences) to more detailed (3 sentences with prior-limitation context).
4. Explain the tradeoffs between each option.
5. Let the user pick or refine.
6. Once the short description is chosen, draft the Where/When/How paragraphs. If you don't have enough information for any paragraph, ask the user.

## Examples

### Example 1 — Third person lead
**Title:** Send Events with the Other Category via the API

**Short desc:** The Server-to-Server API now supports the Other event category. Use the other event category to correctly classify events from sources such as IoT devices, retail POS systems, and business process workflows.

**Where:** This change applies to [Product] in Developer, Enterprise, Performance, and Unlimited editions.

**When:** This feature is available starting in May 2025.

**How:** From Setup, select **SDK Configuration**, and then create a Server-to-Server connection. Upload your JSON Event Type schema, and set the **Event Category** to **Other** for events that don't fit the standard categories.

### Example 2 — Imperative lead with em-dashes
**Title:** Ingest Site Pages and Assets (Generally Available)

**Short desc:** Expand your content ingestion beyond documents to include site pages and their supporting assets. With the new Site Pages connector, you can ingest modern pages—such as announcements and knowledge articles—along with their associated images, media, and resources into the platform to power AI and search experiences. This feature is now generally available.

**Where:** This change applies to [Product] in Developer, Enterprise, Performance, and Unlimited editions.

**When:** The Site Pages connector is available starting in April 2025.

**How:** From Setup, select **Connectors** and create a connection using the **Site Pages** connector. Then, on the **Data Objects** tab, select **From External Files** and choose the source. Select **Site Pages**, **Site Assets**, or both to ingest your unstructured content.

**See Also:**
- Developer Docs: Site Pages Connector Reference
- Help: Unstructured Data Overview

#!/bin/bash
# create_changelist.sh
# Automates Perforce changelist creation for documentation workflows.
# Opens files for edit, creates a changelist with a structured description,
# and moves all files into the new changelist — in one command.
#
# Usage: ./create_changelist.sh
#
# Configuration: Set variables below or use a .env file.

set -e

# ─── Configuration ───────────────────────────────────────────────────────────
# Override these via environment variables or a .env file

CONFIG_FILE="${SCRIPT_DIR:-.}/.env"
[ -f "$CONFIG_FILE" ] && source "$CONFIG_FILE"

# Base path to your documentation content tree
DOC_BASE="${DOC_BASE:-/path/to/your/doc/content}"

# Work item / ticket ID (e.g., Jira, GUS, or internal tracker)
WORK_ITEM="${WORK_ITEM:-}"

# Changelist description template
# Tokens: {RELEASE}, {WORK_ITEM}, {CATEGORY}, {TITLE}, {REVIEWER}
RELEASE="${RELEASE:-}"
CATEGORY="${CATEGORY:-Doc Improvement}"
TITLE="${TITLE:-}"
REVIEWER="${REVIEWER:-}"

# Files to include (space-separated relative paths from DOC_BASE)
# Example: "topics/feature_x.xml maps/product.ditamap"
FILES="${FILES:-}"

# ─── Functions ───────────────────────────────────────────────────────────────

print_header() {
    echo "=========================================="
    echo "$1"
    echo "=========================================="
    echo ""
}

prompt_if_empty() {
    local var_name="$1"
    local prompt_text="$2"
    local current_value="${!var_name}"

    if [ -z "$current_value" ]; then
        read -p "$prompt_text: " value
        eval "$var_name=\"$value\""
    fi
}

validate_required() {
    local var_name="$1"
    local label="$2"
    if [ -z "${!var_name}" ]; then
        echo "ERROR: $label is required."
        exit 1
    fi
}

# ─── Main ────────────────────────────────────────────────────────────────────

print_header "Perforce Changelist Creator"

# Gather required info
prompt_if_empty WORK_ITEM "Work item ID (e.g., PROJ-1234)"
prompt_if_empty TITLE "Changelist title"
prompt_if_empty RELEASE "Release number (e.g., 2024.1)"
prompt_if_empty REVIEWER "Reviewer username"

validate_required WORK_ITEM "Work item ID"
validate_required TITLE "Title"

# If FILES not set, prompt for them
if [ -z "$FILES" ]; then
    echo ""
    echo "Enter file paths (relative to DOC_BASE), one per line."
    echo "Press Ctrl+D when done:"
    FILES=""
    while IFS= read -r line; do
        FILES="$FILES $line"
    done
fi

validate_required FILES "At least one file"

# Step 1: Open files for edit
echo ""
echo "Step 1: Opening files for edit..."
for file in $FILES; do
    full_path="${DOC_BASE}/${file}"
    if [ ! -f "$full_path" ]; then
        echo "WARNING: File not found: $full_path (skipping)"
        continue
    fi
    p4 edit "$full_path"
done

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to open files for edit. Check P4 authentication."
    exit 1
fi

# Step 2: Build changelist description
echo ""
echo "Step 2: Creating changelist..."

CL_DESC="[${RELEASE}][${WORK_ITEM}][${CATEGORY}] ${TITLE}

${WORK_ITEM_URL:-https://your-tracker.example.com/browse/${WORK_ITEM}}
@rev ${REVIEWER}@"

# Step 3: Create the changelist
p4 change -o | sed "s/<enter description here>/${CL_DESC//\//\\/}/" | p4 change -i > /tmp/p4_cl_output.txt

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create changelist."
    cat /tmp/p4_cl_output.txt
    exit 1
fi

# Extract changelist number
CL_NUM=$(grep "Change [0-9]* created" /tmp/p4_cl_output.txt | sed 's/Change \([0-9]*\) created.*/\1/')

if [ -z "$CL_NUM" ]; then
    echo "ERROR: Could not determine changelist number."
    cat /tmp/p4_cl_output.txt
    exit 1
fi

echo "Changelist ${CL_NUM} created successfully!"

# Step 4: Move files to the new changelist
echo ""
echo "Step 3: Moving files to changelist ${CL_NUM}..."
for file in $FILES; do
    full_path="${DOC_BASE}/${file}"
    [ -f "$full_path" ] && p4 reopen -c ${CL_NUM} "$full_path"
done

echo ""
print_header "SUCCESS! Changelist ${CL_NUM} created."
echo ""
echo "Files in changelist:"
p4 opened -c ${CL_NUM}
echo ""
echo "To view:   p4 change -o ${CL_NUM}"
echo "To submit: p4 submit -c ${CL_NUM}"
echo ""

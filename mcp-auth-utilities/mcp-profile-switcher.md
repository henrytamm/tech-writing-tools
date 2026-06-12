---
argument-hint: "profile_name | list | current"
description: "Switch MCP server profile. Use 'list' to see available profiles, 'current' to see active profile."
---

I'll help you manage your MCP server profiles.

**Command:** $ARGUMENTS

```bash
# Configuration
# CUSTOMIZE: Path to your profiles configuration file
PROFILES_FILE="$HOME/.mcp-server/profiles.json"
# CUSTOMIZE: Path to your your AI coding tool configuration file
AI_TOOL_CONFIG="$HOME/.ai-tool-config.json"
# CUSTOMIZE: The key name for your MCP server in the config
MCP_SERVER_KEY="mcp-server"
# CUSTOMIZE: The environment variable that controls the active profile
PROFILE_ENV_VAR="MCP_PROFILE"

COMMAND="$ARGUMENTS"

# Check if profiles file exists
if [ ! -f "$PROFILES_FILE" ]; then
    echo "Error: profiles.json not found at $PROFILES_FILE"
    echo "Please ensure your MCP server is properly configured."
    exit 1
fi

# Handle special commands
if [ "$COMMAND" = "list" ]; then
    echo "Available Profiles:"
    grep -A 1 '"name":' "$PROFILES_FILE" | grep -E '"name"|"description"' | sed 'N;s/.*"name": *"\([^"]*\)".*\n.*"description": *"\([^"]*\)".*/  - \1: \2/'
    echo ""
    echo "Usage: /mcp-profile <name> | current | list"
    exit 0
fi

if [ "$COMMAND" = "current" ]; then
    CURRENT_PROFILE=$(grep -A 5 "\"$MCP_SERVER_KEY\"" "$AI_TOOL_CONFIG" | grep "\"$PROFILE_ENV_VAR\"" | sed 's/.*"'"$PROFILE_ENV_VAR"'": *"\([^"]*\)".*/\1/' 2>/dev/null)
    if [ -n "$CURRENT_PROFILE" ]; then
        echo "Active Profile: $CURRENT_PROFILE"
        CURRENT_DESC=$(grep -A 3 '"name": *"'"$CURRENT_PROFILE"'"' "$PROFILES_FILE" | grep '"description"' | sed 's/.*"description": *"\([^"]*\)".*/\1/' 2>/dev/null)
        [ -n "$CURRENT_DESC" ] && echo "Description: $CURRENT_DESC"
    else
        echo "No active profile found"
        echo "Use '/mcp-profile list' to see available profiles"
    fi
    exit 0
fi

# Profile switch request
PROFILE="$COMMAND"

# Validate the profile name
VALID_PROFILES=$(grep '"name"' "$PROFILES_FILE" | sed 's/.*"name": *"\([^"]*\)".*/\1/' 2>/dev/null)

if [ -z "$VALID_PROFILES" ]; then
    echo "Error: Failed to parse profiles.json or no profiles found"
    exit 1
fi

if ! echo "$VALID_PROFILES" | grep -q "^$PROFILE$"; then
    echo "Invalid profile: '$PROFILE'"
    echo ""
    echo "Available profiles: $(echo "$VALID_PROFILES" | tr '\n' ' ')"
    exit 1
fi

# Create backup and update config
cp "$AI_TOOL_CONFIG" "$AI_TOOL_CONFIG.backup"

sed -i.tmp 's/"'"$PROFILE_ENV_VAR"'": *"[^"]*"/"'"$PROFILE_ENV_VAR"'": "'"$PROFILE"'"/' "$AI_TOOL_CONFIG"

if grep -q "\"$PROFILE_ENV_VAR\": *\"$PROFILE\"" "$AI_TOOL_CONFIG"; then
    echo "Profile switched to: $PROFILE"
    rm -f "$AI_TOOL_CONFIG.tmp" "$AI_TOOL_CONFIG.backup"
    echo ""
    echo "Restart your AI coding tool to activate the new profile."
else
    echo "Failed to update profile"
    mv "$AI_TOOL_CONFIG.backup" "$AI_TOOL_CONFIG"
    rm -f "$AI_TOOL_CONFIG.tmp"
    exit 1
fi
```

After switching profiles, you'll have access to the tools and capabilities specific to that profile's domain.

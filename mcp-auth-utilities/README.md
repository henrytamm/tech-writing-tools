# MCP Auth Utilities

Claude Code slash commands for managing MCP (Model Context Protocol) server authentication and profiles.

## What's Included

| Command | What It Does |
|---------|-------------|
| `/mcp-auth` | Browser-based OAuth authentication for MCP servers |
| `/mcp-device-auth` | OAuth2 Device Code Flow — for headless/SSH environments where you can't open a browser directly |
| `/mcp-profile` | Switch between MCP server profiles (different tool sets for different workflows) |

## Why

MCP servers connect AI tools to external services (Slack, work trackers, databases, etc.) but they need authentication. These commands make auth management a one-liner instead of hunting for binary paths and environment variables.

The profile switcher is useful when you have multiple MCP configurations — e.g., one profile for documentation work (Slack + work tracker + version control) and another for engineering (code search + CI/CD + monitoring).

## Setup

```bash
# Copy to your Claude Code commands directory
cp mcp-auth.md ~/.claude/commands/mcp-auth.md
cp mcp-device-auth.md ~/.claude/commands/mcp-device-auth.md
cp mcp-profile-switcher.md ~/.claude/commands/mcp-profile.md
```

Then customize the paths in each file:
- Update `MCP_BIN` path pattern to match your MCP server installation
- Update `PROFILES_FILE` path for the profile switcher
- Update `CLAUDE_CONFIG` if your Claude config is in a non-standard location

## Usage

```bash
# Authenticate (opens browser)
/mcp-auth

# Authenticate from SSH/headless (gives you a URL to open manually)
/mcp-device-auth

# List available profiles
/mcp-profile list

# See current active profile
/mcp-profile current

# Switch to a different profile
/mcp-profile my-other-profile
```

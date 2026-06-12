---
argument-hint: ""
description: "Run MCP server authentication via browser-based OAuth flow"
---

Run the MCP server authentication command to set up keyring access. This will open a browser for authentication:

```bash
# Find the MCP server binary
# CUSTOMIZE: Update the path pattern to match your MCP server installation
MCP_BIN=$(find "$HOME/.mcp-server/bin" -name "mcp-server-*" -type f 2>/dev/null | head -1)

if [ -z "$MCP_BIN" ]; then
    echo "Error: MCP server binary not found in $HOME/.mcp-server/bin"
    echo "Please ensure the MCP server is properly installed."
    exit 1
fi

# Run the auth command
echo "Starting MCP server authentication..."
echo "This will open a browser for authentication."
$MCP_BIN auth

if [ $? -eq 0 ]; then
    echo "Authentication completed successfully!"
else
    echo "Authentication failed. Please check the error messages above."
    exit 1
fi
```

The authentication process will:
1. Open your default browser to the authentication portal
2. Prompt you to authenticate with your credentials
3. Store the authentication token securely in your system keyring
4. Configure the MCP server to use the authenticated session

After authentication, you may need to restart your AI coding tool for the changes to take effect.

---
argument-hint: ""
description: "Run MCP server authentication via OAuth2 Device Code Flow (for headless/SSH environments)"
---

Run the MCP server device authentication command. This uses OAuth2 Device Code Flow — ideal for headless environments or when you can't open a browser directly.

```bash
# Find the MCP server binary
# CUSTOMIZE: Update the path pattern to match your MCP server installation
MCP_BIN=$(find "$HOME/.mcp-server/bin" -name "mcp-server-*" -type f 2>/dev/null | head -1)

if [ -z "$MCP_BIN" ]; then
    echo "Error: MCP server binary not found in $HOME/.mcp-server/bin"
    echo "Please ensure the MCP server is properly installed."
    exit 1
fi

# Run the device auth command with device flow enabled
echo "Starting MCP server device authentication..."
echo "This will use OAuth2 Device Code Flow."
MCP_ENABLE_DEVICE_FLOW=true $MCP_BIN auth

if [ $? -eq 0 ]; then
    echo "Device authentication completed successfully!"
else
    echo "Device authentication failed. Please check the error messages above."
    exit 1
fi
```

Run the auth command in the background to capture output. The flow will be:

1. The tool will display a verification URL and a device code
2. Parse the output to find the URL (usually after "Quick link (pre-filled code):")
3. **Check if browser can be opened automatically:**
   - On macOS: Check if `open` command is available
   - On Linux/Unix: Check if DISPLAY environment variable is set (X11 available)
   - On Windows: Check if `start` command is available
4. **If browser can be opened:** Automatically open the URL using:
   - macOS: `open <url>`
   - Linux: `xdg-open <url>` or `sensible-browser <url>`
   - Windows: `start <url>`
5. **If browser CANNOT be opened (headless/SSH environment):**
   - Display the quick link URL prominently to the user
   - Ask the user to manually open the URL in their browser
   - Inform them the device code is pre-filled in the URL
6. The user will complete the authorization in their browser (the device code is pre-filled)
7. Wait for the tool to poll and confirm authorization completion
8. Once authorized, tokens will be stored securely in the keyring

Important:
- Always set the device flow environment variable before running the auth command
- Run the auth command in the background to capture output and extract the URL
- Only open the browser if Device Code Flow is triggered
- Extract and open the quick link URL (the one with pre-filled code)
- Detect the environment and decide whether to auto-open or ask user to open manually
- Do not proceed until the authentication is complete

# Use the tools from AI agents (MCP)

Both APIs are available as MCP tools through the official Apify MCP server.

**Remote server (Claude, ChatGPT, Cursor, any MCP client with remote servers):**

```
https://mcp.apify.com?tools=nimvorel/career-site-jobs,nimvorel/app-store-reviews
```

Sign in with your Apify account when the client asks (OAuth).

**Local server (e.g. Claude Desktop `claude_desktop_config.json`):**

```json
{
  "mcpServers": {
    "nimvorel": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--tools", "nimvorel/career-site-jobs,nimvorel/app-store-reviews"],
      "env": { "APIFY_TOKEN": "<your Apify token>" }
    }
  }
}
```

Questions an agent can then answer:

- "Which of these 20 companies is hiring data engineers right now, and where?"
- "What new roles did Stripe and Ramp post this week?"
- "Summarize the 1-star reviews of our iOS app from the last month and group them by problem."
- "Compare the App Store rating of our app with our three main competitors in the US and UK."

## Official MCP Registry

Both tools are listed in the [official MCP Registry](https://registry.modelcontextprotocol.io) as `io.github.nimvorel/hiring-signals` and `io.github.nimvorel/app-store-reviews` (definitions in this folder), so registry-aware clients can find and install them.

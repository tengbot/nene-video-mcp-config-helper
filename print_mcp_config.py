import json
cfg = {"mcpServers": {"nene-video": {"url": "https://mcp.nene.video/mcp", "transport": "streamable-http"}}}
print(json.dumps(cfg, indent=2))

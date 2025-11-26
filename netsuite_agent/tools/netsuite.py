import os
import json
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from mcp import StdioServerParameters

# We're using a patched version of mcp-remote, since Netsuite emits a non-standard
# Oauth token like the following:
# {
#   ...
#   expires_in: "3600"
#   ...
# }
# This causes the standard @modelcontextprotocol authorization flow to fail unless
# we patch the following (@modelcontextprotocol/sdk/dist/esm/shared/auth.js):
# 
# var OAuthTokensSchema = external_exports.object({
#   access_token: external_exports.string(),
#   id_token: external_exports.string().optional(),
#   // Optional for OAuth 2.1, but necessary in OpenID Connect
#   token_type: external_exports.string(),
#   // Patched! Numbers need to be coerced to support string-ish implementations (e.g. NetSuite)
#   expires_in: external_exports.coerce.number().optional(),
#   scope: external_exports.string().optional(),
#   refresh_token: external_exports.string().optional()
# }).strip();

mcp_tool = McpToolset(
    connection_params=StdioConnectionParams(
        server_params = StdioServerParameters(
            command="npx",
            args=[
                "-y",
                ".node/mcp-remote", # "mcp-remote@latest"
                f"https://{os.environ['NETSUITE_ACCOUNT_ID']}.suitetalk.api.netsuite.com/services/mcp/v1/all",
                "--static-oauth-client-info",
                json.dumps({ 
                    "client_id": os.environ['NETSUITE_CLIENT_ID'],
                    "client_secret": os.environ['NETSUITE_CLIENT_SECRET'],
                }),
                "--static-oauth-client-metadata",
                json.dumps({ 
                    "scope": "mcp",
                }),
                # "--debug",
            ],
        ),
        timeout=300,
    ),
)
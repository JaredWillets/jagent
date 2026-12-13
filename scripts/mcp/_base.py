from contextlib import asynccontextmanager
from urllib.parse import urlparse, parse_qs
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from mcp.shared.auth import OAuthToken

from scripts.tools._base import Tool
from scripts.tools import ToolRegistry

import webbrowser
import asyncio
import sqlite3
import json

from mcp.client.auth import OAuthClientProvider
from mcp.shared.auth import OAuthClientMetadata
from pydantic import AnyUrl

def create_oauth(url: str, storage: TokenStorage):
    return OAuthClientProvider(
        server_url=url,
        client_metadata=OAuthClientMetadata(
            client_name="My Agent Harness",
            redirect_uris=[
                AnyUrl("http://127.0.0.1:8765/callback")
            ],
            grant_types=[
                "authorization_code",
                "refresh_token"
            ],
            response_types=["code"],
            token_endpoint_auth_method="none",
        ),
        storage=storage,
        redirect_handler=redirect_handler,
        callback_handler=callback_handler,
    )

class MCPTool(Tool):
    pass

class MCPSource:
    def __init__(self, url, auth = None):
        self.url = url
        self.auth = auth
        self._session = None

    @asynccontextmanager
    async def _connect(self):
        async with streamable_http_client(address) as (read, write): ## TODO: Re-add auth
            async with ClientSession(read, write) as session:
                await session.initialize()
                yield session

    async def _list_tools(self):
        async with self._connect() as session:
            tools = await session.list_tools()
            return tools.tools

    def list_tools(self):
        return asyncio.run(self._list_tools())



class MCPManager:
    def __init__(self, config, registry):

        self.config = config
        self.registry = registry
        self.sources = {}
        self.tools = {}

        self._build_sources()
        self._create_tools()
        self._register_tools()

    def _build_sources(self):

        for name, url in self.config.items():
            self.sources[name] = MCPSource(url) ##! TODO: NEED TO ADD SUPPORT FOR AUTH

    def _create_tools(self):

        for name, source in self.sources.items():
            tools = source.list_tools()

            for tool in tools:
                print(tool)

    def _register_tools(self):
        pass ## TODO: Fill in function

    def getToken(self):
        pass ## TODO: Fill in function

    def authorize(self):

        pass ## TODO: Fill in function

    def get_source(self, source_name: str):
        try:
            return self.sources[source_name]
        except KeyError:
            return None



if __name__ == "__main__":


    address = "https://mcptest.io/fixtures/schemas/mcp"

    addresses = {
        # "courtlistener":"https://mcp.courtlistener.com/",
        "schema-test":"https://mcptest.io/fixtures/schemas/mcp"
    }

    registry = ToolRegistry()

    manager = MCPManager(addresses, registry)

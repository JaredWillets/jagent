# from scripts.tools._base import Tool

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

import asyncio
import json

class MCPManager:
    def __init__(self):
        pass ## TODO

if __name__ == "__main__":

    address = "https://mcptest.io/fixtures/schemas/mcp"

    async def _list_tools():

        async with streamable_http_client(address) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()

                tools = await session.list_tools()

                for tool in tools.tools:
                    print(tool.name)
                    print(tool.description)
                    print(json.dumps(tool.input_schema, indent=4))
    asyncio.run(_list_tools())

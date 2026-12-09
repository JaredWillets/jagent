from scripts.tools.base import Tool

class ToolRegistry:
    def __init__(self):
        self.tools = {}
    def unregister(self, name: str, collection = None):
        if collection is None:
            registered_name = tool.name
        else:
            registered_name = f"{collection}.{tool.name}"

        del self.tools[registered_name]

    def register(self, tool: Tool, collection = None):
        if collection is None:
            registered_name = tool.name
        else:
            registered_name = f"{collection}.{tool.name}"
            tool.set_collection(collection)

        self.tools[registered_name] = tool

    def export(self):
        return self.tools.values()

    def call(self, registered_name: str, arguments: dict) -> str:
        return self.tools[registered_name].execute(arguments)

    def get_tool(self, registered_name) -> Tool | None:
        return self.tools[registered_name] if registered_name in self.tools else None

    def __contains__(self, value):
        return value in self.tools



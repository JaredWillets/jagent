from dataclasses import dataclass
from typing import Callable, Any


@dataclass
class Tool:
    name: str
    description: str
    parameters: dict
    handler: Callable[..., Any]
    collection: str | None = None
    formatter: Callable[..., str] | None = None

    def execute(self, arguments: dict) -> Any:
        return self.stringify(self.handler(**arguments))

    def schema(self) -> dict:
        return {
            "name":self.name,
            "description":self.description,
            "parameters":self.parameters
        }

    def stringify(self, tool_out) -> str:
        return str(tool_out)

    def set_collection(self, collection: str):
        self.collection = collection

    def get_registry_name(self):
        if self.collection:
            return f"{self.collection}.{self.name}"
        else:
            return self.name

@dataclass
class ToolCall:
    tool: str | Tool
    arguments: dict

    formatter: Callable[..., str] | None = None

    def __str__(self):
        if self.formatter:
            return self.formatter(self.name, self.arguments)
        arg_string = ", ".join(f"{k}={v}" for k,v in self.arguments.items())
        return f"{self.name}({arg_string})"

    def __getattr__(self, attr):
        if attr == "name":
            return self._get_name()
        elif attr == "exists":
            return isinstance(self.tool, Tool)

    def _get_name(self):
        return self.tool if isinstance(self.tool, str) else self.tool.get_registry_name()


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

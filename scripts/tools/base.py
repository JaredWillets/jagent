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
    tool: Tool
    arguments: dict

    formatter: Callable[..., str] | None = None

    def __str__(self):
        if self.formatter:
            return self.formatter(formatter)
        arg_string = ", ".join(f"{k}={v}" for k,v in self.arguments.items())
        return f"{self.tool.get_registry_name()}({arg_string})"

    def export(self):
        pass

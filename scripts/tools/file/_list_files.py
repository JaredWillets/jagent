from .._base import Tool
import os

def func() -> str:
    out = [
        file for file in os.listdir(os.path.join("workspace"))
    ]
    filter(lambda x: os.path.isfile(os.path.join("workspace", x)), out)
    return "\n".join(out)

list_files = Tool(
    name="list_files",
    description="List all files in the workspace folder",
    parameters = {
        "type":"object",
        "properties":{ },
        "additionalProperties":False
    },
    handler=func
)

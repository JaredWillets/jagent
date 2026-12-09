from .._base import Tool
import os

def func(filename) -> str:
    with open(os.path.join("workspace", filename), 'r') as f:
        return f.read()

read_file = Tool(
    name="read_file",
    description="Read workspace file content",
    parameters = {
        "type":"object",
        "properties":{
            "filename":{"type":"string"}
        },
        "required":["filename"],
        "additionalProperties":False
    },
    handler=func
)

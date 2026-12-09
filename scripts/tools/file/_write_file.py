from .._base import Tool
import os

def func(filename, content) -> str:
    with open(os.path.join("workspace", filename), 'w') as f:
        f.write(content)
    return "File written."

write_file = Tool(
    name="write_file",
    description="Writes content to a workspace file",
    parameters = {
        "type":"object",
        "properties":{
            "filename":{"type":"string"},
            "content":{"type":"string"}
        },
        "required":["filename", "content"],
        "additionalProperties":False
    },
    handler=func
)

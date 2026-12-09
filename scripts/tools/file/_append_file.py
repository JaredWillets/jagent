from .._base import Tool
import os

def func(filename, content) -> str:
    with open(os.path.join("workspace", filename), 'a') as f:
        f.write(content)
    return "File appended."

append_file = Tool(
    name="append_file",
    description="Append content to a workspace file",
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

from .._base import Tool
import os

def func(filename) -> str:
    os.remove(os.path.join("workspace", filename))
    return "File deleted"

delete_file = Tool(
    name="delete_file",
    description="Delete a file in the workspace folder",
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

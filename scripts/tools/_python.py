from ._base import Tool

def func(script: str) -> str:
    """Run a custom python script"""
    print("Python Script: " + script)
    confirm = input("Confirm script (y/n):")
    if confirm:
        return exec(script)
    else:
        return "User rejected script"


python = Tool(
    name="python",
    description="Run a custom python script",
    parameters = {
        "type":"object",
        "properties":{
            "script":{"type":"string"}
        },
        "required":["script"],
        "additionalProperties":False
    },
    handler=func
)

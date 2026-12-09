from ._base import Tool

def func(prompt: str) -> str:
    """Ask the user for more information"""
    return input("\033[33m" + prompt + "\033[0m ")

ask_user = Tool(
    name="ask_user",
    description="Ask the user a question or otherwise get information from the user",
    parameters = {
        "type":"object",
        "properties":{
            "prompt":{"type":"string"}
        },
        "required":["prompt"],
        "additionalProperties":False
    },
    handler=func
)

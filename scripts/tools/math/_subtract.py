from .._base import Tool

def func(minuend: float, subtrahend:float) -> float:
    return minuend-subtrahend

subtract = Tool(
    name="subtract",
    description="Subtract two numbers",
    parameters = {
        "type":"object",
        "properties": {
            "minuend": {"type":"number"},
            "subtrahend": {"type":"number"}
        },
        "required":["minuend", "subtrahend"],
        "additionalProperties":False
    },
    handler = func
)

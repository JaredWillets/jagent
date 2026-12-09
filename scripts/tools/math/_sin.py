from .._base import Tool
import math

def func(theta: float) -> float:
    return math.sin(theta)

sin = Tool(
    name="sin",
    description="Find the sin of a number",
    parameters = {
        "type":"object",
        "properties": {
            "theta": {"type":"number"},
        },
        "required":["theta"],
        "additionalProperties":False
    },
    handler = func
)

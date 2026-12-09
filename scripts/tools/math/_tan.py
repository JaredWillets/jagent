from .._base import Tool
import math

def func(theta: float) -> float:
    return math.tan(theta)

tan = Tool(
    name="tan",
    description="Find the tan of a number",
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

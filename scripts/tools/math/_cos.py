from .._base import Tool
import math

def func(theta: float) -> float:
    return math.cos(theta)

cos = Tool(
    name="cos",
    description="Find the cos of a number",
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

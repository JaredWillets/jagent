from .._base import Tool

def func(dividend: float, divisor:float) -> float:
    return dividend/divisor

divide = Tool(
    name="divide",
    description="Divide two numbers",
    parameters = {
        "type":"object",
        "properties": {
            "dividend": {"type":"number"},
            "divisor": {"type":"number"}
        },
        "required":["dividend", "divisor"],
        "additionalProperties":False
    },
    handler = func
)

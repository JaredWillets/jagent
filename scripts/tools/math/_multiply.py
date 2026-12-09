from .._base import Tool

def func(factor_a: float, factor_b:float) -> float:
    return factor_a*factor_b

multiply = Tool(
    name="multiply",
    description="Multiply two numbers",
    parameters = {
        "type":"object",
        "properties": {
            "factor_a": {"type":"number"},
            "factor_b": {"type":"number"}
        },
        "required":["factor_a", "factor_b"],
        "additionalProperties":False
    },
    handler = func
)

from .._base import Tool

def func(addend_a: float, addend_b:float) -> float:
    return addend_a+addend_b

add = Tool(
    name="add",
    description="Add two numbers",
    parameters = {
        "type":"object",
        "properties": {
            "addend_a": {"type":"number"},
            "addend_b": {"type":"number"}
        },
        "required":["addend_a", "addend_b"],
        "additionalProperties":False
    },
    handler = func
)

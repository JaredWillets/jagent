from ._base import Tool
import datetime
import pytz

def func(timezone = None) -> str:
    """Get the current time"""
    if not timezone:
        timezone = "US/Eastern"
    return datetime.datetime.now(pytz.timezone(timezone)).isoformat()

get_datetime = Tool(
    name="get_time",
    description="Get the current date and time",
    parameters = {
        "type":"object",
        "properties":{
            "timezone":{"type":"string"}
        },
        "additionalProperties":False
    },
    handler=func
)

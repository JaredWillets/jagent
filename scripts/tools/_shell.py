from ._base import Tool
import subprocess
import os

def func(script: str) -> str:
    """Run a custom python script"""
    print("Shell Script: " + script)
    confirm = input("Confirm script (y/n):")
    if confirm:
        out = subprocess.run(script, shell = True, capture_output=True)
        return f"returncode = {out.returncode}\nstdout = {out.stdout}\nstderr = {out.stderr}"
    else:
        return "User rejected script"


shell = Tool(
    name="shell",
    description="Run a custom shell script",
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

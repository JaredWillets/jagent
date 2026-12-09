from dataclasses import dataclass
from ..tools._base import ToolCall

class Conversation:

    def __init__(self):
        self.messages = []

    def add(self, message = None, role = None, content = None, thinking = None, tool_calls = None):

        message = message or Message()

        if isinstance(message, dict):
            message = Message(**message)

        _message = Message(
            role = role or message.role or None,
            content = content or message.content or None,
            thinking = thinking or message.thinking or None,
            tool_calls = tool_calls or message.tool_calls or None
        )

        self.messages.append(_message)

    def __getitem__(self, idx):
        return self.messages[idx]
    
    def __len__(self):
        return len(self.messages)

    def export(self):
        return [message.export() for message in self.messages]

@dataclass
class Message:
    role: str = ""
    content: str = ""
    thinking: str | None = None
    tool_calls: list[ToolCall] | None = None

    def export(self) -> dict:
        if self.tool_calls:
            print(self.tool_calls[0])
            print(type(self.tool_calls[0]))
        return {
            "role":self.role,
            "content":self.content,
            "thinking":self.thinking,
            "tool_calls":[call.export() for call in self.tool_calls or []]
        }

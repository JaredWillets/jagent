from ._base import BaseModel
from ..tools._base import Tool, ToolCall
from ..conversations import Conversation
from ..config import OllamaModel as OllamaModelConfig

import ollama
from ollama import Client, Message

class OllamaModel(BaseModel):

    def __init__(self, config: OllamaModelConfig, system_prompt = ""):

        self.client = Client(host=config.host)
        self.think = config.think
        self.parameters = config.parameters
        self.model_name = config.name
        self.system_prompt = system_prompt

    def addSystemPrompt(self, conversation: Conversation):
        conversation.add(content=self.system_prompt, role = "system")

    def sendPrompt(self, prompt: str, registry = None, conversation: Conversation = None):
        
        conversation = conversation or Conversation()
        registry = registry or Registry()

        conversation.add(content = prompt, role="user")

        while True:

            stream = self.client.chat(
                model = self.model_name,
                messages = self._decode_messages(conversation),
                think = self.think,
                stream = True,
                tools=self._decode_tools(registry),
                options = self.parameters
            )

            tool_calls = []
            content = ""
            thinking = ""

            for chunk in stream:
                if chunk.message.thinking:
                    print("\033[90m", end = "", flush = True)
                    print(chunk.message.thinking, end = "",flush = True)
                    print("\033[0m", end = "", flush = True)
                    thinking += chunk.message.thinking
                if chunk.message.content:
                    content += chunk.message.content
                    print(chunk.message.content, end = "",flush = True)
                if chunk.message.tool_calls:
                    tool_calls.extend(chunk.message.tool_calls)

                if chunk.done:
                    cached = getattr(chunk, "prompt_eval_cached_count", 0)

                    print(f"\n\n{chunk.prompt_eval_count} in / {chunk.eval_count} out / {cached} cached")

            tool_calls = [self._encode_tool_call(call, registry) for call in tool_calls]

            conversation.add(
                role = "assistant",
                content = content,
                thinking = thinking or None,
                tool_calls = tool_calls or None
            )

            for call in tool_calls:

                if not registry:
                    conversation.add(role="tool", content="No tool registry defined. Tools cannot be retrieved.")
                    continue

                if not call.exists:
                    conversation.add(role="tool", content=f"Could not find tool: {call.name}")
                    print(f"Could not find tool: {call.name}")
                    continue

                print(f"\033[32m{call}\033[0m")
                output = self._execute_tool_call(call)
                conversation.add(role="tool", content=output)
                print(f"\033[34m{output}\033[0m")

            if not tool_calls:
                break

    def _decode_tools(self, registry: Registry) -> list[dict]:
        return [self._decode_tool(tool) for tool in registry.export()]

    def _decode_tool(self, tool: Tool):
        return {
            "type":"function",
            "function": {
                "name":tool.get_registry_name(),
                "description":tool.description,
                "parameters":tool.parameters
            }
        }

    def _execute_tool_call(self, call: ToolCall) -> str:
        return call.tool.execute(call.arguments)

    def _encode_tool_call(self, call, registry: Registry):
        return ToolCall(
            tool=registry.get_tool(call.function.name) or call.function.name,
            arguments=call.function.arguments
        )

    def _decode_tool_call(self, call: ToolCall):
        return Message.ToolCall(
            function=Message.ToolCall.Function(
                name=call.name,
                arguments=call.arguments
            )
        )
    def _decode_message(self, message):
        return {
            "role":message.role,
            "content":message.content,
            "thinking":message.thinking,
            "tool_calls":[self._decode_tool_call(call) for call in message.tool_calls or []]
        }

    def _decode_messages(self, conversation: Conversation):
        return [self._decode_message(message) for message in conversation.messages]

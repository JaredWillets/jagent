from scripts.model_providers import OllamaModel
from scripts import tools
from scripts.tools import ToolRegistry
from scripts.conversations import Conversation
from scripts.config import Config

conversation = Conversation()

registry = ToolRegistry()

registry.register(tools.math.add, collection="math")
registry.register(tools.math.divide, collection="math")
registry.register(tools.math.subtract, collection="math")
registry.register(tools.math.multiply, collection="math")
registry.register(tools.math.sin, collection="math")
registry.register(tools.math.cos, collection="math")
registry.register(tools.math.tan, collection="math")


registry.register(tools.file.write_file, collection="file")
registry.register(tools.file.read_file, collection="file")
registry.register(tools.file.delete_file, collection="file")
registry.register(tools.file.append_file, collection="file")
registry.register(tools.file.list_files, collection="file")

registry.register(tools.ask_user)
registry.register(tools.get_datetime)
registry.register(tools.python)
registry.register(tools.shell)

config = Config("config.json")

system_prompt = open("workspace/agent.md", "r").read() + "\n# Memories" + open("workspace/memory.md", "r").read()

model = OllamaModel(config.models.ollama["gemma4:12b"], system_prompt)

model.addSystemPrompt(conversation)

while True:
    try:
        prompt = input("> ")
    except EOFError:
        break
    except KeyboardInterrupt:
        break
    if prompt == "/bye":
        break

    model.sendPrompt(prompt, registry=registry, conversation=conversation)

print("Bye!")

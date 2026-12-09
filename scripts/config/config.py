import yaml
import os
import pathlib
from dataclasses import dataclass
import json

file_path = pathlib.Path(__file__).parent.resolve()
config_path = os.path.abspath(os.path.join(file_path, os.pardir, os.pardir, "config"))

class Model:
    def __init__(self, config):
        raise NotImplementedError("Model not implemented")
    def __getitem__(self, item):
        return getattr(self, item)

class OllamaModel(Model):
    def __init__(self, name, config):
        self.name = name

        self.host = "http://localhost:11434"
        if 'host' in config:
            self.host = config['host']

        self.parameters = {}
        if 'parameters' in config:
            self.parameters = config['parameters']

        self.think = False
        if 'think' in config:
            self.think = config['think']

class ModelProvider:
    def __init__(self, name, config):
        self.name = name
        
        if self.name == "ollama":
            self.model_type = OllamaModel
        else:
            raise NotImplementedError("Model provider not registered")
        
        self.models = {
            k: self.model_type(k,v) for k, v in config.items()
        }

    def __getattr__(self, attr):
        return self.models[attr]

    def __getitem__(self, item):
        return self.models[item]

    def __call__(self, attr):
        return self.models[attr]

class ModelConfig:
    def __init__(self, config):
        self.providers = { k: ModelProvider(k, v) for k, v in config.items() }

    def __getattr__(self, attr):
        return self.providers[attr]

    def __getitem__(self, item):
        return self.providers[item]

class TriggerManagerConfig:
    def __init__(self, config):
        pass ## TODO

class Config:
    def __init__(self, config):
        if isinstance(config, str):
            config = json.load(open(config, 'r'))
        self._load_config(config)

    def _load_config(self, config):
        self.system_prompt = open("workspace/agent.md", "r").read() + "\n# Memories" + open("workspace/memory.md", "r").read()
        self.models = ModelConfig(config["models"])

    def __getitem__(self, item):
        return getattr(self, item)




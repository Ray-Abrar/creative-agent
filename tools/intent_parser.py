# tools/intent_parser.py
from models.text_model import Llama3TextModel

class IntentParser:
    def __init__(self):
        self.model = Llama3TextModel()

    def parse(self, prompt):
        return self.model.generate(f"Extract 5 key creative concepts from: {prompt}")
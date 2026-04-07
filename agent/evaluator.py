# agent/evaluator.py
from models.text_model import Llama3TextModel
import re

class Evaluator:
    def __init__(self):
        self.model = Llama3TextModel()

    def evaluate(self, concepts, images):
        prompt = f"""
You are an evaluation model.

Evaluate how well the generated images match the following concepts:

{concepts}

Return ONLY a float between 0 and 1.
No words. No explanation. Only the number.
"""

        raw = self.model.generate(prompt)

        # Extract the first float from the response
        match = re.search(r"[-+]?\d*\.\d+|\d+", raw)
        if not match:
            raise ValueError(f"Model did not return a valid score: {raw}")

        return float(match.group(0))
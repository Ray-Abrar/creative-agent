# agent/pipeline.py
from tools.intent_parser import IntentParser
from tools.retriever import ReferenceRetriever
from tools.image_generator import ImageGenerator
from tools.layout_composer import LayoutComposer
from agent.memory import Memory
from agent.evaluator import Evaluator

class CreativePipeline:
    def __init__(self):
        self.memory = Memory()
        self.intent = IntentParser()
        self.retriever = ReferenceRetriever()
        self.generator = ImageGenerator()
        self.composer = LayoutComposer()
        self.evaluator = Evaluator()

    def run(self, user_prompt):
        concepts = self.intent.parse(user_prompt)
        self.memory.store("concepts", concepts)

        refs = self.retriever.retrieve(concepts)
        self.memory.store("references", refs)

        images = self.generator.generate(concepts)
        self.memory.store("images", images)

        moodboard = self.composer.compose(images)
        self.memory.store("moodboard", moodboard)

        score = self.evaluator.evaluate(concepts, images)

        return {
            "concepts": concepts,
            "references": refs,
            "images": images,
            "moodboard": moodboard,
            "score": score
        }
# tools/image_generator.py
from models.image_model import SDXLImageModel
from PIL import Image
from io import BytesIO

class ImageGenerator:
    def __init__(self):
        self.model = SDXLImageModel()

    def generate(self, concepts):
        prompt = f"Generate 4 images for: {concepts}"
        img_bytes = self.model.generate(prompt)
        img = Image.open(BytesIO(img_bytes))
        return [img] * 4  # generate 4 copies for demo
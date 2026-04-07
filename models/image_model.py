# models/image_model.py
import requests
from dotenv import load_dotenv
import os

load_dotenv()

class SDXLImageModel:
    def __init__(self):
        # Correct HF Router endpoint
        self.api_url = (
            "https://router.huggingface.co/hf-inference/models/"
            "stabilityai/stable-diffusion-xl-base-1.0"
        )

        self.token = os.getenv("HF_TOKEN")
        if not self.token:
            raise ValueError("Missing HF_TOKEN in .env")

        self.headers = {"Authorization": f"Bearer {self.token}"}

    def generate(self, prompt):
        payload = {"inputs": prompt}
        response = requests.post(self.api_url, headers=self.headers, json=payload)

        if response.status_code != 200:
            raise RuntimeError(
                f"HF API error: {response.status_code} - {response.text}"
            )

        return response.content  # raw image bytes
from models.image_model import SDXLImageModel

model = SDXLImageModel()
img = model.generate("a futuristic neon cyberpunk cafe, purple lights")
print("Image bytes:", len(img))
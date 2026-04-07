# tools/layout_composer.py
from PIL import Image

class LayoutComposer:
    def compose(self, imgs):
        w, h = imgs[0].size
        grid = Image.new("RGB", (w*2, h*2))
        grid.paste(imgs[0], (0,0))
        grid.paste(imgs[1], (w,0))
        grid.paste(imgs[2], (0,h))
        grid.paste(imgs[3], (w,h))
        return grid
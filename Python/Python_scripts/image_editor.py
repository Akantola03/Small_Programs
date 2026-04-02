from PIL import Image, ImageEnhance, ImageFilter
import os

base_path = os.path.dirname(os.path.abspath(__file__))

path = os.path.join(base_path, "Imgs")
pathOut = os.path.join(base_path, "editedImgs")

os.makedirs(pathOut, exist_ok=True)

for i, filename in enumerate(os.listdir(path)):
    img = Image.open(f"{path}/{filename}")

    edit = img.filter(ImageFilter.SHARPEN).convert('L')

    factor = 1.5
    enhancer = ImageEnhance.Contrast(edit)
    edit = enhancer.enhance(factor)

    clean_name = os.path.splitext(filename)[0]

    edit.save(f'{pathOut}/{clean_name}_edited.jpeg')

    print(f'Kuva {i + 1} muokattu')
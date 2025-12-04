from PIL import Image
import uuid
import os

UPLOAD_DIR = "uploads"

def save_temp_image(file):
    img_id = str(uuid.uuid4()) + ".png"
    filepath = os.path.join(UPLOAD_DIR, img_id)

    with open(filepath, "wb") as buffer:
        buffer.write(file.file.read())

    return filepath

def resize_image(file, width, height):
    path = save_temp_image(file)
    img = Image.open(path)
    resized = img.resize((width, height))

    out_path = path.replace(".png", "_resized.png")
    resized.save(out_path)
    return out_path

def convert_to_grayscale(file):
    path = save_temp_image(file)
    img = Image.open(path)
    gray_img = img.convert("L")

    out_path = path.replace(".png", "_gray.png")
    gray_img.save(out_path)
    return out_path

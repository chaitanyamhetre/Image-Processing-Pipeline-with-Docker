from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from utils import resize_image, convert_to_grayscale, save_temp_image
import os

# Create FastAPI app instance
app = FastAPI()

# Directory where images will be saved
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def home():
    """
    Home endpoint to verify the server is running.
    Returns a simple JSON message.
    """
    return {"message": "Image Manipulation Service Running"}


@app.post("/resize")
def resize_endpoint(width: int, height: int, file: UploadFile = File(...)):
    """
    Resize an uploaded image to the given width and height.

    Parameters:
    - width (int): target width
    - height (int): target height
    - file (UploadFile): the image file uploaded by user

    Returns:
    - FileResponse: sends the resized image back to the user
    """
    output_path = resize_image(file, width, height)
    return FileResponse(output_path)


@app.post("/grayscale")
def grayscale_endpoint(file: UploadFile = File(...)):
    """
    Convert an uploaded image to grayscale.

    Parameters:
    - file (UploadFile): the image file uploaded by user

    Returns:
    - FileResponse: sends the grayscale image back to the user
    """
    output_path = convert_to_grayscale(file)
    return FileResponse(output_path)

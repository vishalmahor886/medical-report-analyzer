import pytesseract
import urllib.request
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
def extract_text_from_image(image_path):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img)

    return text

"""
url = "https://i.sstatic.net/IvV2y.png"

headers = {
    "User-Agent": "Mozilla/5.0"
}

req = urllib.request.Request(url, headers=headers)

file_path = "IvV2y.png"

with urllib.request.urlopen(req) as response:
    with open(file_path, "wb") as f:
        f.write(response.read())

print("Downloaded successfully!")

# Use correct path
text = extract_text_from_image(file_path)
print(text)"""
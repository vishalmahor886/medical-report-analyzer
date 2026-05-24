"""from transformers import pipeline
from PIL import Image
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize image captioning pipeline
image_captioner = pipeline("image-to-text", model="nlpconnect/vit-gpt2-image-captioning")

def predict_xray(image_path: str) -> str:"""

"""    "Generate a caption/analysis for an X-ray image using the image-to-text model."""
"""    image = Image.open(image_path)
    result = image_captioner(image)
    # The pipeline returns a list of dicts with "generated_text"
    if isinstance(result, list) and result:
        return result[0].get("generated_text", "")
    return str(result)

if __name__ == "__main__":
    # Example usage – replace with your actual image path.
    test_image = os.getenv("XRAY_SAMPLE_PATH", "C:/project/ML-project/medical-report-analyzer/xray.jpg")
    print(predict_xray(test_image))"""
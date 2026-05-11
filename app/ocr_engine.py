import pytesseract
from app.preprocessing import preprocess_image

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text(image_path: str):

    try:
        processed_image = preprocess_image(image_path)

        custom_config = r'--oem 3 --psm 6'

        text = pytesseract.image_to_string(
            processed_image,
            config=custom_config
        )

        return text.strip()

    except Exception as e:
        return f"OCR Error: {str(e)}"
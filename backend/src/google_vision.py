import os
import io
from google.cloud import vision

print(" *** START LOAD: google_vision.py *** ")
PROJECT_ROOT = os.getenv("PROJECT_ROOT")
credentials_path = os.path.join(PROJECT_ROOT, 'backend', 'google-vision.json')
if not os.path.exists(credentials_path):
    raise FileNotFoundError(f"Credential file not found. Looked for it at: {credentials_path}")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = credentials_path
print(f"Set Google credentials to: {credentials_path}")


def detect_text(content, debug=False):
    client = vision.ImageAnnotatorClient()
    # Create an image object
    image = vision.Image(content=content)

    # Perform text detection
    if debug:
        print("Sending image to Google Cloud Vision...")
    response = client.text_detection(image=image)

    # Check for errors
    if response.error.message:
        raise Exception(
            '{}\nFor more info on error messages, check: '
            'https://cloud.google.com/apis/design/errors'.format(
                response.error.message))

    texts = response.text_annotations

    if texts:
        if debug:
            print("\n--- Extracted Text Start ---")
            print(texts[0].description)
            print("--- Extracted Text End ---")

        # The first annotation is always the full text block
        return texts[0].description
    else:
        if debug:
            print("No text found in the image.")

        # Return an empty string if no text is found (safer than returning None)
        return ""

def detect_text_from_path(path, debug=False):
    # Open the image file
    with io.open(path, 'rb') as image_file:
        content = image_file.read()
    return detect_text(content, debug=debug)

image_path = os.path.join(PROJECT_ROOT, 'backend', 'test_image.png')
if not os.path.exists(image_path):
    raise FileNotFoundError(f"Test image file not found. Looked for it at: {image_path}")
print(f"Processing image: {image_path}")
extracted_text = detect_text_from_path(image_path, debug=True)
print("\n--- FINAL RESULT ---")
print(extracted_text)
print(" *** COMPLETE LOAD: google_vision.py *** ")
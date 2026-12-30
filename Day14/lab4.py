
import requests
import base64
from pathlib import Path

# Ask user for image filename
filename = input("Enter image filename: ")

try:
    image_path = Path(filename)

    if not image_path.is_file():
        raise FileNotFoundError(filename)

    # Convert image into Base64
    image_data = base64.b64encode(
        image_path.read_bytes()
    ).decode("utf-8")

    # Prompt
    prompt = """
    Identify the objects in this image.

    Generate 5 to 10 relevant labels.
    Return only a numbered list of labels.
    """

    # Ollama API
    url = "http://localhost:11434/api/chat"

    data = {
        "model": "llama3.2-vision",
        "messages": [
            {
                "role": "user",
                "content": prompt,
                "images": [image_data]
            }
        ],
        "stream": False
    }

    print("Sending image to Llama Vision...")

    response = requests.post(
        url,
        json=data,
        timeout=600
    )

    response.raise_for_status()

    result = response.json()

    print("\n========== IMAGE LABELS ==========\n")
    print(result["message"]["content"])

except FileNotFoundError:
    print("Image file not found. Check the filename.")

except requests.exceptions.RequestException as e:
    print("Ollama API error:", e)

except Exception as e:
    print("Error:", e)


import requests
from pypdf import PdfReader
from getpass import getpass

# Get OpenRouter API key securely
api_key = getpass("Enter OpenRouter API key: ")

# Ask user for PDF filename
filename = input("Enter PDF filename: ")

# OpenRouter API endpoint
url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

try:
    # Read PDF
    reader = PdfReader(filename)

    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    if not text.strip():
        print("No readable text found in PDF.")
        raise SystemExit

    # Split PDF content into chunks
    chunks = [text[i:i+8000] for i in range(0, len(text), 8000)]

    summaries = []

    # Summarize each chunk using OpenRouter
    for i, chunk in enumerate(chunks):
        print(f"Processing part {i+1}/{len(chunks)}...")

        prompt = f"""
        Summarize the following PDF content.
        Include important points in simple language.

        PDF Content:
        {chunk}
        """

        data = {
            "model": "openrouter/free",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }

        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()
        summaries.append(
            result["choices"][0]["message"]["content"]
        )

    # Generate final summary
    final_prompt = f"""
    Prepare a clear and concise final summary
    of this PDF using the following section summaries:

    {" ".join(summaries)}
    """

    final_data = {
        "model": "openrouter/free",
        "messages": [
            {
                "role": "user",
                "content": final_prompt
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=final_data,
        timeout=180
    )

    response.raise_for_status()

    print("\n========== PDF SUMMARY ==========\n")
    print(response.json()["choices"][0]["message"]["content"])

except FileNotFoundError:
    print("PDF file not found. Check the filename.")

except requests.exceptions.HTTPError as e:
    print("OpenRouter API error:", e)
    print(response.text)

except requests.exceptions.RequestException as e:
    print("Connection error:", e)

except Exception as e:
    print("Error:", e)

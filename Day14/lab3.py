
import requests
from pypdf import PdfReader

# Ask user for PDF filename
filename = input("Enter PDF filename: ")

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

    # Split text into manageable chunks
    chunks = [text[i:i+10000] for i in range(0, len(text), 10000)]

    summaries = []

    # Summarize each chunk using Llama
    for i, chunk in enumerate(chunks):
        print(f"Processing part {i+1}/{len(chunks)}...")

        prompt = f"""
        Summarize the following PDF content.
        Include the important points in simple language.

        PDF Content:
        {chunk}
        """

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False
            },
            timeout=600
        )

        response.raise_for_status()
        summaries.append(response.json()["response"])

    # Combine summaries
    final_prompt = f"""
    Prepare a clear and concise final summary
    of this PDF using the following section summaries:

    {" ".join(summaries)}
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": final_prompt,
            "stream": False
        },
        timeout=600
    )

    response.raise_for_status()

    print("\n========== PDF SUMMARY ==========\n")
    print(response.json()["response"])

except FileNotFoundError:
    print("PDF file not found. Check the filename.")

except requests.exceptions.RequestException as e:
    print("Ollama API error:", e)

except Exception as e:
    print("Error:", e)

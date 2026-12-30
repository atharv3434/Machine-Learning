
import requests

# Ollama local REST API URL
url = "http://localhost:11434/api/generate"

# Prompt to send to Llama
prompt = "Tell about 7 rings song?"

# Request data
data = {
    "model": "llama3.2",
    "prompt": prompt,
    "stream": False
}

# Send request to local Llama model
response = requests.post(url, json=data)

# Get and display the response
if response.status_code == 200:
    result = response.json()
    print("Llama Response:")
    print(result["response"])
else:
    print("Error:", response.text)

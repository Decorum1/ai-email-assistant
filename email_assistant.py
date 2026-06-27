import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

print("AI Email Assistant")
print("------------------")

purpose = input("What is the email about? ")
recipient = input("Who are you sending it to? ")
tone = input("What tone should it use? e.g. professional, friendly, apologetic: ")

prompt = f"""
You are a professional email writing assistant.

Write a clear email based on the details below.

Purpose:
{purpose}

Recipient:
{recipient}

Tone:
{tone}

Provide:
1. Subject line
2. Email body
"""

response = requests.post(
    OLLAMA_URL,
    json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }
)

if response.status_code == 200:
    print("\nGENERATED EMAIL:\n")
    print(response.json()["response"])
else:
    print("Error:", response.text)

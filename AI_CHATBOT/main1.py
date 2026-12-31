

import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")

if not key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=key)

messages = []

# Start Gemini chat
chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)


def completion(message):
    global messages

    messages.append({
        "role": "user",
        "content": message
    })

    try:
        response = chat.send_message(message)

        assistant_message = response.text

        messages.append({
            "role": "assistant",
            "content": assistant_message
        })

        print(f"Jarvis: {assistant_message}")

    except Exception as e:
        messages.pop()
        print("Error:", e)


if __name__ == "__main__":

    print("Jarvis: Hi! I am Jarvis. How may I help you?")
    print("Type 'exit' to close Jarvis.\n")

    while True:

        user_question = input("User: ")

        if user_question.lower() == "exit":
            print("Jarvis: Goodbye!")
            break

        if user_question.strip():
            completion(user_question)

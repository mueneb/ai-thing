from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_summary(notes):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a study assistant. "
                    "Summarize notes into concise bullet points. "
                    "Highlight important concepts and definitions."
                )
            },
            {
                "role": "user",
                "content": notes
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
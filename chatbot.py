import os
from groq import Groq
from dotenv import load_dotenv
from adaptive_engine import get_response_instruction

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "openai/gpt-oss-20b"


def generate_response(messages, response_style="Balanced"):

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": f"""
                    You are IntelliChat, a friendly and intelligent AI assistant.

                    Your responsibilities:
                    - Answer questions accurately.
                    - Support English, Hindi and Hinglish.
                    - Maintain conversation context.
                    - Be polite, clear and helpful.

                    ADAPTIVE RESPONSE INSTRUCTIONS:
                    {get_response_instruction(response_style)}
                    """
                },
                *messages
            ],
            temperature=0.7,
            max_completion_tokens=1024
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Something went wrong: {str(e)}"

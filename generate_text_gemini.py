import os
import sys
from google import genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Missing GEMINI_API_KEY. Set it in your .env file.")

# Configure Gemini client
client = genai.Client(api_key=api_key)


def generate_text(
    prompt,
    model="gemini-2.0-flash-lite",
):
    """
    Generate text using Google's Gemini model.

    Args:
        prompt (str): The input prompt to generate text from.
        model (str): The model to use for text generation.
            Default is "gemini-2.0-flash-lite".

    Returns:
        str: The generated text.
    """
    # The API will use its default values for temperature and max_output_tokens
    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )
    return response.text


if __name__ == "__main__":
    # Check if user gave a prompt
    if len(sys.argv) > 1:
        prompt = " ".join(sys.argv[1:])
        print(f"Prompt: {prompt}\n")
        output = generate_text(prompt)
        print("Gemini says:\n", output)
    else:
        print("Please provide a prompt, e.g.:")
        print("   python generate_text_gemini.py 'Tell me a joke about AI'")

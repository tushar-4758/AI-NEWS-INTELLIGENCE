import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Please add it to your .env file."
    )

genai.configure(api_key=api_key)

# Initialize Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")


def ask_ai(article, question):
    """
    Answers user questions based only on the provided news article.
    """

    prompt = f"""
You are an AI News Intelligence Assistant.

Your task is to answer the user's question using ONLY the information
available in the news article.

Instructions:
- Do not make up facts.
- If the answer is not present in the article, reply:
  "The article does not contain that information."
- Keep the answer concise (maximum 80 words).
- Use clear and professional language.

News Article:
{article}

User Question:
{question}

Answer:
"""

    try:
        response = model.generate_content(prompt)

        if response.text:
            return response.text.strip()
        else:
            return "No response generated."

    except Exception as e:
        return f"Error: {str(e)}"
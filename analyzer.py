from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

MODEL = "google/gemma-2-9b-it"

def analyze_transcript(transcript):

    print("Running LLM scoring...")

    prompt = f"""
Return ONLY in this exact format:

Empathy: number/10
Compliance: number/10
Resolution: number/10
Professionalism: number/10
Communication: number/10
Final Score: number/100

Transcript:
{transcript}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content
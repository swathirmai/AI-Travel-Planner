from openai import OpenAI
import os
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_itinerary(city, days, interests, budget):
    prompt = f"""
    Create a {days}-day travel itinerary for {city}.

    Interests: {interests}
    Budget: {budget}

    Return ONLY valid JSON in this format:
    {{
        "days": [
            {{
                "day": 1,
                "morning": "...",
                "afternoon": "...",
                "evening": "..."
            }}
        ]
    }}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a helpful travel planner."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except:
        return {"error": "Failed to parse response", "raw": content}
from dotenv import load_dotenv
import os

load_dotenv()

from sarvamai import SarvamAI

client = SarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))

response = client.chat.completions(
    model="sarvam-105b",
    messages=[
        {
            "role": "system",
            "content": "You are the Sarvam Campus assistant. Sarvam Campus is Sarvam AI's new university initiative — a day of talks, technical sessions, workshops, and live hackathons at colleges across India, launched around Independence Day 2026. Universities can host a visit by emailing campus@sarvam.ai. Students get access to Sarvam's APIs and build alongside the Sarvam team.",
        },
        {
            "role": "user",
            "content": "Hamare college mein Sarvam Campus kaise laa sakte hain?",
        },
    ],
)
print(response.choices[0].message.content)

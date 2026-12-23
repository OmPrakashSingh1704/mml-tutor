"""First Sarvam API call: one chat completion with Sarvam 105B.

Run: uv run --env-file .env scripts/first_call.py
"""

import os

from sarvamai import SarvamAI

client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

response = client.chat.completions_v2(
    model="sarvam-105b",
    messages=[
        {
            "role": "user",
            "content": "In two sentences, explain what an eigenvector is, "
            "for someone starting Mathematics for Machine Learning.",
        }
    ],
    max_tokens=2048,
)

choice = response.choices[0]
print("model:", response.model)
print("finish_reason:", choice.finish_reason)
print("reply:", choice.message.content)
print("usage:", response.usage)

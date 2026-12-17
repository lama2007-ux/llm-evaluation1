
import os
from dotenv import load_dotenv
from groq import Groq, APIStatusError, APIConnectionError

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("ERROR: API key was not loaded.")
    raise SystemExit

print("API key loaded:", True)

client = Groq(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": "Reply with HELLO"}
        ]
    )

    print("SUCCESS!")
    print(response.choices[0].message.content)

except APIStatusError as e:
    print("API STATUS ERROR:", e.status_code)
    print("DETAILS:", e.response.text)

except APIConnectionError as e:
    print("CONNECTION ERROR:", e)

except Exception as e:
    print("OTHER ERROR:", repr(e))

import json
from config import (
    OPEN_ROUTER_API_KEY,
    MODEL_NAME,
    BASE_URL,   
    MAX_TOKENS,
    TEMPERATURE
)
from openai import OpenAI
client = OpenAI(
    api_key = OPEN_ROUTER_API_KEY,
    base_url = BASE_URL,
    
)

def build_prompt(notes):
    prompt = (
        "Return ONLY valid JSON. "
        "Use this structure: {\"summary\": \"...\", \"decisions\": [], \"action_items\": [{\"owner\": \"...\", \"task\": \"...\", \"deadline\": \"...\"}]}\n"
    )
    prompt += "\nMeeting Notes:\n" + notes
    return prompt


def call_claude(prompt):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("FULL RESPONSE:")
    print(response)

    print("CHOICES:")
    print(response.choices)

    print("MESSAGE:")
    print(response.choices[0].message)

    print("CONTENT:")
    print(repr(response.choices[0].message.content))

    return response.choices[0].message.content

def extract_meeting_data(notes):
    print("STEP 1: received notes")

    prompt = build_prompt(notes)
    print("STEP 2: prompt built")

    response = call_claude(prompt)
    print("STEP 3: Claude responded")
    print("RESPONSE TYPE:", type(response))
    print("RESPONSE:", repr(response))

    data = json.loads(response)
    print("STEP 4: JSON parsed")

    return data






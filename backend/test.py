from openai import OpenAI
from  config import (
    OPEN_ROUTER_API_KEY,
    BASE_URL,
    MODEL_NAME,
)
client = OpenAI(
    api_key = OPEN_ROUTER_API_KEY,
    base_url = BASE_URL
)

response = client.chat.completions.create(
    model = MODEL_NAME,
    max_tokens = 200,
    messages = [
        {
            "role" : "user",
            "content" : "say hello"
        }
    ]

)
print(response.choices[0].message.content)

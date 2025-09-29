
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
    api_key="AIzaSyBdKFI0aJCKsHy_7ufQ8rJEvqRI83_mkpo",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {
            "role":"user", "content":"Hey, What will be square of number 16?"
        }
    ]
)
print(response.choices[0].message.content)

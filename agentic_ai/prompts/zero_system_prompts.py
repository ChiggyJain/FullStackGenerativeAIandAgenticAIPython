

from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
    api_key="AIzaSyBdKFI0aJCKsHy_7ufQ8rJEvqRI83_mkpo",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

### Zero Shot Prompting: Directly giving instructions/question/task to the model
### without giving prior examples
systemPromptStr = """
You should only and only answer the coding related questions. 
Do not answer anything else. 
If user ask something other than coding, just say sorry.
"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {
            "role":"system", "content":systemPromptStr
        },
        {
            "role":"user", "content":"Hey, Can you write code in python of addition of two numbers (10,20)"
        }
    ]
)
print(response.choices[0].message.content)

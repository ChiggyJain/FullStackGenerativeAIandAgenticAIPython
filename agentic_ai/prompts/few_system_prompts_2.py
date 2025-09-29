


from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
    api_key="AIzaSyBdKFI0aJCKsHy_7ufQ8rJEvqRI83_mkpo",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

### Few Shot Prompting: Directly giving instructions/question/task to the model
### We are giving prior examples
### Defining rule, output-format, structure response format etc
systemPromptStr = """
You should only and only answer the coding related questions. 
Do not answer anything else. 
If user ask something other than coding, just say sorry.

Rule:
- Strictly follow the output in JSON format   

Output Format:
{{
    "code":"string" or None
    "isCodingQuestion: boolean
}}    
Examples:

Q: Can you explain the a+b whole square?
A:{{
    "code": None
    "isCodingQuestion: False
}} 

Q: Hey, write a code in python for adding two numbers.
A: {{
    "code": "def additionTwoNumbers(n1, n2):
       return n1+n2"
    "isCodingQuestion: False
}} 

"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {
            "role":"system", "content":systemPromptStr
        },
        {
            # "role":"user", "content":"Hey, Write a code in C++ for addition of two numbers?"
            "role":"user", "content":"Hey, What is whole square number?"
        }
    ]
)
print(response.choices[0].message.content)

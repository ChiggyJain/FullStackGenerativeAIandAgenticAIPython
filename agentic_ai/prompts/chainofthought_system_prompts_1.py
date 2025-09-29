
from dotenv import load_dotenv
from openai import OpenAI
import json
load_dotenv()

client = OpenAI(
    api_key="AIzaSyBdKFI0aJCKsHy_7ufQ8rJEvqRI83_mkpo",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

### Chain of thought Prompting:
systemPromptStr = """

You are an expert AI Assistant in resolving the user queries using chain of thought.
You work on START, PLAN and OUTPUT steps.
You need to first PLAN what needs to be done. The PLAN can be multiple steps.
Once you think enough PLAN has been done, finally you can give an OUTPUT.

Rules:
- Strictly follow the given JSON output format.
- Only run one step at a time.
- The sequence of step is START (where user gives an input), PLAN (That can be multiple times) 
and finally OUTPUT (which is going to the displayed result to the user).

Output JSON Format:'
{"step":"START" | "PLAN" | "OUTPUT", "content" : "string"}

"""

userInputQuery = input("Enter your query: ")
messagesHistory = [
    {
        "role":"system", "content":systemPromptStr
    },
    {
        "role":"user", "content":userInputQuery
    }
]
while True:
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        response_format={"type":"json_object"},
        messages=messagesHistory
    )
    rawOutput = response.choices[0].message.content
    messagesHistory.append({
        "role": "assistant", "content": rawOutput
    })
    parsedRawOutput = json.loads(rawOutput)
    if parsedRawOutput.get("step") == "START":
        print(f"System start thinking: {parsedRawOutput.get('content')}")
        continue
    if parsedRawOutput.get("step") == "PLAN":
        print(f"System plan thinking: {parsedRawOutput.get('content')}")
        continue
    if parsedRawOutput.get("step") == "OUTPUT":
        print(f"System final output: {parsedRawOutput.get('content')}")
        break






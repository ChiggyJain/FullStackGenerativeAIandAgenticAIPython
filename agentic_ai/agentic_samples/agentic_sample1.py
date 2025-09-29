
from dotenv import load_dotenv
from openai import OpenAI
import json
import requests
load_dotenv()

### openai client initialization
client = OpenAI()

### available tools
def get_weather(cityName:str):
    print("Inside-Function: get_weather")
    url = f"https://wttr.in/{cityName.lower()}?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200:
       return f"The weather in {cityName} is {response.text}"
    return "Something went wrong"

# print(get_weather("Bhiwandi"))

availableToolDict = {
    "get_weather" : get_weather
}

def main():
    ### Chain of thought Prompting:
    systemPromptStr = """
    
    You are an expert AI Assistant in resolving the user queries using chain of thought.
    You work on START, PLAN, TOOL and OUTPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.
    You can also call a tool if required from the list of available tools.
    For every tool call wait for the observe step which is the output from called tool
    
    Rules:
    - Strictly follow the given JSON output format.
    - Only run one step at a time.
    - The sequence of step is START (where user gives an input), PLAN (That can be multiple times) 
    and finally OUTPUT (which is going to the displayed result to the user).
    
    Output JSON Format:'
    {"step":"START" | "PLAN" | "TOOL" | "OUTPUT", "content" : "string", "tool":"string", "input":"string"}
    
    Available Tools:
    - get_weather(cityName:str): Takes city-name as an input string and returns the weather info about the city. 
    
    Example1:
    START: What is the weather of Bhiwandi
    PLAN:{"step":"PLAN", "content":"Seems like user is interested in getting weather of Bhiwandi in India"}
    PLAN:{"step":"PLAN", "content":"Lets see if we have any available tool from the list of available tools"}
    PLAN:{"step":"PLAN", "content":"Great!, we have get_weather tool available for this query"}
    PLAN:{"step":"PLAN", "content":"I need to call get_weather tool for Bhiwandi as input for city"}
    PLAN:{"step":"TOOL", "tool":"get_weather", "content":"Bhiwandi"}
    PLAN:{"step":"OBSERVE", "tool":"get_weather", "output":"The temp of Bhiwandi is cloudy with 20 c"}
    PLAN:{"step":"PLAN", "content":"Great! I got the weather info about Bhiwandi"}
    PLAN:{"step":"OUTPUT", "content":"The current weather in Bhiwandi is cloudy with 20 c"}
        
    """

    messagesHistory = [
        {"role":"system", "content":systemPromptStr}
    ]
    while True:
        userInputQuery = input("Enter your query: ")
        messagesHistory.append({"role":"user", "content":userInputQuery})
        while True:
            response = client.chat.completions.create(
                model="gpt-4o",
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
            if parsedRawOutput.get("step") == "TOOL":
                tool_to_call = parsedRawOutput.get("tool")
                tool_input = parsedRawOutput.get("input")
                print(f"System found tool-name: {tool_to_call} and tool-input: {tool_input}")
                tool_response = availableToolDict[tool_to_call](tool_input)
                messagesHistory.append({
                    "role":"developer", "content" : json.dumps({
                        "step":"OBSERVE", "tool" : tool_to_call, "input" : tool_input, "output" : tool_response
                    })
                })
                print(f"System tool-response: {tool_response}")
                continue
            if parsedRawOutput.get("step") == "PLAN":
                print(f"System plan: {parsedRawOutput.get('content')}")
                continue
            if parsedRawOutput.get("step") == "OUTPUT":
                print(f"System final output: {parsedRawOutput.get('content')}")
                break

main()





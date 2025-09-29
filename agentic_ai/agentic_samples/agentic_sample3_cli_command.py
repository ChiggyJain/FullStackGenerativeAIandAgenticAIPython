
from dotenv import load_dotenv
from openai import OpenAI
import json
import requests
from pydantic import BaseModel, Field
from typing import Optional
import os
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
def run_system_command(cmd:str):
    result = os.system(cmd)
    return result

### available tools
availableToolDict = {
    "get_weather" : get_weather,
    "run_system_command" : run_system_command
}

### Structure output format
class MyOutputFormat(BaseModel):
    step:str=Field(
        ...,
        description="The ID of the step. Example: PLAN, OUTPUT, TOOL"
    )
    content:Optional[str] = Field(
        None,
        description="The optional string of the content"
    )
    tool:Optional[str] = Field(
        None,
        description="The ID of the tool to call"
    )
    input:Optional[str] = Field(
        None,
        description="The input params for the tool"
    )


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
    - run_system_command(cmd:str): Takes a system linux command as string and execute the command on user's system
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
            response = client.chat.completions.parse(
                model="gpt-4o",
                response_format=MyOutputFormat,
                messages=messagesHistory
            )
            rawOutput = response.choices[0].message.content
            messagesHistory.append({
                "role": "assistant", "content": rawOutput
            })
            parsedRawOutput = response.choices[0].message.parsed
            if parsedRawOutput.step == "START":
                print(f"System start thinking: {parsedRawOutput.content}")
                continue
            if parsedRawOutput.step == "TOOL":
                tool_to_call = parsedRawOutput.tool
                tool_input = parsedRawOutput.input
                print(f"System found tool-name: {tool_to_call} and tool-input: {tool_input}")
                tool_response = availableToolDict[tool_to_call](tool_input)
                messagesHistory.append({
                    "role":"developer", "content" : json.dumps({
                        "step":"OBSERVE", "tool" : tool_to_call, "input" : tool_input, "output" : tool_response
                    })
                })
                print(f"System tool-response: {tool_response}")
                continue
            if parsedRawOutput.step == "PLAN":
                print(f"System plan: {parsedRawOutput.content}")
                continue
            if parsedRawOutput.step == "OUTPUT":
                print(f"System final output: {parsedRawOutput.content}")
                break

main()





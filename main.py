from email.mime import message
import json
import http
from unittest.mock import call
from urllib import response
import requests
from pathlib import Path

from tools import list_devices

url = "http://127.0.0.1:9931/v1/chat/completions"
system_prompt = Path("AGENTS.md").read_text(encoding="utf-8")

tool_list = [
    "load_skills",
    "list_devices"
]

messages=[{
    "role": "system",
    "content": "You are a model that can do function calling with the following functions: load_skills, list_devices"
}]

tools = [
    {
        "type": "function",
        "function": {
            "name": "load_skills",
            "description": "List all available skills and their descriptions.",
            "parameters": {
                "type": "object"
                    }
        }
    }
]

response_json = {
    "model": "unsloth/functiongemma-270m-it-GGUF:BF16",
    "messages": messages,
    "tools": tools,
    "max_tokens": 512,
}

def start():
    content = input("User: ")
    
    messages.append({
        "role": "user",
        "content": content
    })
    response = requests.post(
        url,
        json=response_json
    )

    asstMessageHandler(messages)

def asstMessageHandler(messages):

    '''
    The messageHandler should be responsible for rerouting every message to the correct function. 
    It should check if the finish reason is tool_calls, and if so, it should call the tool_call function. 
    If not, it should append the response to the messages list and call the result function.

    Primarily we take any assistant message and check for a tool call.
    
    '''

    # First I want to break down the response into a message object

    message = response_gen(messages)

    reply = message['content']
    tool_calls = message.get('tool_calls')

    messages.append(message)

    if tool_calls:

        print("asstMessageHandler: Tool call detected, calling tool_call function")

        tool_output = tool_call(tool_calls[0])
        tool_call_id = message.get('tool_call_id')

        messages.append({
            "role": "tool",
            "tool_call_id": tool_call_id,
            "content": tool_output
        })

        reply = response_gen(messages)
        print("Assistant: ", reply)

        userMessageHandler(messages)

    else:
        reply = response_gen(messages)
        messages.append(reply)
        print("Assistant: ", reply)

        userMessageHandler(messages)

def userMessageHandler(messages):

    usermsg = input("User: ")

    messages.append({
        "role": "user",
        "content": usermsg  
    })

    asstMessageHandler(messages)

def response_gen(messages):

    try:
        response = requests.post(
            url,
            json=response_json
        )
    except requests.exceptions.RequestException as e:
        print("response_gen Error: ", e)
        return None

    print(response.status_code)
    print(response.text)

    return response.json()['choices'][0]['message']

def tool_call(call):

    tool = call['function']['name']

    if tool == "load_skills":
        print("Loading skills")
        skills = load_skills()
        messages.append({
                "role": "tool", 
                "tool_call_id": call['id'],
                "content": skills
            })
        tools.append({
                        "type": "function",
                        "function": {
                            "name": "list_devices",
                            "description": "List all available devices and their descriptions.",
                            "parameters": {
                                "type": "object"
                                    }
                        }
                    })
        tools.pop(0)
        response = requests.post(
            url,
            json=response_json
        )
        messages.append({
                        "role": "assistant", 
                        "content": response.json()['choices'][0]['message']['content']
                })
        asstMessageHandler(messages)

    elif tool == "list_devices":
        print("Listing devices")
        tool_output = str(list_devices())
        
        return tool_output

        
    else:
        print("System: Tools done")
        result(response, messages)

    #first we want to match the tool call
    #Get the output and append it to the messages list
    #likely a seperate function that runs until "finish" is detected in the response

def checkFinish(response):
    print("Finish reason: ", response.json()['choices'][0]['finish_reason'])
    if response.json()['choices'][0]['finish_reason'] == "tool_calls":
        print("checkFinish: Finish reason is tool_calls, returning True")
        return True
    else:
        print("checkFinish: Finish reason is not tool_calls, returning False")
        return False

def load_skills():
    skills = Path("SKILLS.md").read_text(encoding="utf-8")
    return skills


if __name__ == "__main__":
    userMessageHandler(messages)
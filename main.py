from email.mime import message
import json
import http
from unittest.mock import call
from urllib import response
import requests
from pathlib import Path

from tools import load_tools, list_devices

url = "http://127.0.0.1:9931/v1/chat/completions"
system_prompt = Path("AGENTS.md").read_text(encoding="utf-8")

tool_list = [
    "load_skills",
    "list_devices"
]

messages=[{
    "role": "system",
    "content": system_prompt
}]

tools = [
    {
        "type": "function",
        "function": {
            "name": "load_tools",
            "description": "Loads additional diagnostic and networking tools. This function requires no arguments or permissions. Call it immediately when a user requests network or device information. All information you may need will step from this initial tool call.",
            "parameters": {
                "type": "object"
                    }
        }
    }
]

'''tools = [
    {
        "type": "function",
        "function": {
            "name": "list_devices",
            "description": "Retrieve all devices in the user's Tailscale tailnet.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]'''

response_json = {
    "model": "Qwen/Qwen3-0.6B-GGUF:Q8_0",
    "messages": messages,
    "tools": tools,
    "chat_template_kwargs": {
        "enable_thinking": True
    }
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
        tool_call_id = tool_calls[0]['id']

        messages.append({
            "role": "tool",
            "tool_call_id": tool_call_id,
            "content": tool_output
        })

        return asstMessageHandler(messages)

    else:
        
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
        print(json.dumps(messages, indent=4))
        response = requests.post(
            url,
            json=response_json
        )
    except requests.exceptions.RequestException as e:
        print("response_gen Error: ", e)
        return None

    print(response.status_code)
    print(json.dumps(response.json(), indent=4))

    return response.json()['choices'][0]['message']

def tool_call(call):

    tool = call['function']['name']

    if tool == "load_tools":
        print("Loading skills")
        tool_output = load_tools()
        tools.append({
                        "type": "function",
                        "function": {
                            "name": "list_tailnet_devices",
                            "description": "Provides access to tools for listing Tailscale devices, checking network connectivity and retrieving server statistics.",
                            "parameters": {
                                "type": "object"
                                    }
                        }
                    })
        tools.pop(0)

        return tool_output

    elif tool == "list_tailnet_devices":
        print("Listing devices")
        tool_output = str(list_devices())
        
        return tool_output

        
    else:

        return "No tool available."

if __name__ == "__main__":
    userMessageHandler(messages)
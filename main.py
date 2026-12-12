import json
import http
import requests
from pathlib import Path

from tools import list_devices

url = "https://hades.tail20e067.ts.net:8447/v1/chat/completions"
system_prompt = Path("AGENTS.md").read_text(encoding="utf-8")

tool_list = [
    "load_skills",
    "list_devices"
]

messages=[{
    "role": "system",
    "content": system_prompt
}]

response_json = {
    "model": "Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf",
    "messages": messages,
    "tools": [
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

    messageHandler(messages, response)


#response = response()
def result(response, messages):

    response = response.json()['choices'][0]['message']['content']

    messages.append(
        {
        "role": "assistant", 
        "content": response
    }
    )

    # Just for logging the response to a file

    with open("log.md", "a") as f:
        f.write(str(response.json()['choices'][0]))
    print(response.json()['choices'][0]['message']['content'],"\n")
    print(response.json()['timings']['prompt_per_second'],"\n")
    print(response.json()['timings']['prompt_per_token_ms'],"\n")
    #print(response.json()['choices'][0]['message']['tool_calls'])

    messageHandler(messages)

def messageHandler(messages, response):

    print(response.json()['choices'][0]['message']['content'],"\n")


    if checkFinish(response) == True:
        print("messageHandler: Finish reason is tool_calls, returning True")
        tool_call(messages, response)
    else:
        messages.append({
            "role": "assistant",
            "content": response.json()['choices'][0]['message']['content']
        })
        response = requests.post(
            url,
            json=response_json
        )
        response = response.json()['choices'][0]['message']['content']
        messages.append({
            "role": "assistant", 
            "content": response
        })  
        result(response, messages)
        start()
    

def tool_call(messages, response):

    tool = response.json()['choices'][0]['message']['tool_calls'][0]['function']['name']

    if tool == "load_skills":
        print("Loading skills")
        skills = load_skills()
        messages.append({
                "role": "tool", 
                "content": skills
            })
        response = requests.post(
            url,
            json=response_json
        )
        messages.append({
                        "role": "assistant", 
                        "content": response.json()['choices'][0]['message']['content']
                })
        messageHandler(messages, response)

    elif tool == "list_devices":
        print("Listing devices")
        devices = list_devices()
        messages.append({
                "role": "tool", 
                "content": devices
            })
        response = requests.post(
            url,
            json=response_json
        )
        messages.append({
                        "role": "assistant", 
                        "content": response.json()['choices'][0]['message']['content']
                })
        response = requests.post(
                            url,
                            json=response_json
                        )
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


start()
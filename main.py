import json
import http
import requests
from pathlib import Path

url = "https://hades.tail20e067.ts.net:8447/v1/chat/completions"
system_prompt = Path("AGENTS.md").read_text(encoding="utf-8")

messages = [
    {
        "role": "system", 
        "content": system_prompt
    }
]

response = requests.post(
    url,
    json={
        "model": "Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf",
        "messages": messages,
    }
)

#response = response()
def result(response=response):

    messages.append(
        {
        "role": "assistant", 
        "content": response.json()['choices'][0]['message']['content']
    }
    )

    print(response.json()['choices'][0]['message']['content'],"\n")
    print(response.json()['timings']['prompt_per_second'],"\n")
    print(response.json()['timings']['prompt_per_token_ms'],"\n")

    print(messages)

    reply()

def reply():
    content = input("Enter your message: ")
    messages.append({
        "role": "user", 
        "content": content
    })
    response = requests.post(
        url,
        json={
            "model": "Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf",
            "messages": messages,
        }
    )
    result(response)

reply()
import requests
import json

def print_json(title, data):
    print(f"\n--- {title} ---")
    print(json.dumps(data, indent=2, ensure_ascii=False))


# ---------------------------
# Primera request
# ---------------------------

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": "Bearer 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",
    "Content-Type": "application/json",
}

payload1 = {
    "model": "minimax/minimax-m2.5:free",
    "messages": [
        {
            "role": "user",
            "content": "How many r's are in the word 'strawberry'?"
        }
    ],
    "reasoning": {"enabled": True}
}

# Imprimir REQUEST 1
print_json("REQUEST 1", {
    "url": url,
    "headers": headers,
    "body": payload1
})

response = requests.post(
    url=url,
    headers=headers,
    data=json.dumps(payload1)
)

response_json = response.json()

# Imprimir RESPONSE 1
print_json("RESPONSE 1", response_json)


# ---------------------------
# Preparar siguiente mensaje
# ---------------------------

assistant_message = response_json['choices'][0]['message']

messages = [
    {"role": "user", "content": "How many r's are in the word 'strawberry'?"},
    {
        "role": "assistant",
        "content": assistant_message.get('content'),
        "reasoning_details": assistant_message.get('reasoning_details')
    },
    {"role": "user", "content": "Are you sure? Think carefully."}
]

payload2 = {
    "model": "minimax/minimax-m2.5:free",
    "messages": messages,
    "reasoning": {"enabled": True}
}

# Imprimir REQUEST 2
print_json("REQUEST 2", {
    "url": url,
    "headers": headers,
    "body": payload2
})

response2 = requests.post(
    url=url,
    headers=headers,
    data=json.dumps(payload2)
)

response2_json = response2.json()

# Imprimir RESPONSE 2
print_json("RESPONSE 2", response2_json)
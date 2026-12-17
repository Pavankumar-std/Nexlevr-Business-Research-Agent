from litellm import completion

response = completion(
    model="ollama_chat/qwen2.5:7b",
    messages=[
        {
            "role": "user",
            "content": "Explain Zomato's food delivery business in 3 simple sentences."
        }
    ],
    api_base="http://127.0.0.1:11434"
)

print("\n========== AI RESPONSE ==========\n")
print(response.choices[0].message.content)

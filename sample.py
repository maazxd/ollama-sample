import ollama

client = ollama.Client()
model = "llama2"
prompt = "Write a Python function that checks if a number is prime."

response = client.generate(model=model, prompt=prompt)
print("response received:", response)
print(response['response'])
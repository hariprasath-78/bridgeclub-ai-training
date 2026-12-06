import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

response = model.prompt("Explain Transformer in Simple terms.")

print(response.text())
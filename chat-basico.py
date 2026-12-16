#https://github.com/ollama/ollama-python -->  documentação oficial da biblioteca ollama-python
from ollama import chat

resposta = chat(
    model="llama3.2",
    messages=[
        {"role": "system", "content": "Agora você é um assistente de perguntas sobre conhecimento geral."},
        {"role": "user", "content": input("Faça sua pergunta ao Kairós: ")},
    ],
)
print(resposta.message.content)
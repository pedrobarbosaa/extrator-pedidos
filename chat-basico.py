#https://github.com/ollama/ollama-python -->  documentação oficial da biblioteca ollama-python
from ollama import chat

pergunta = input("Faça sua pergunta ao Kairós: ")

if pergunta.strip() == "":
    print("Digite algo para que eu possa responder.")
else:
    resposta = chat(
    model="llama3.2",
    messages=[
        {"role": "system", "content": "Agora você é um assistente de perguntas sobre conhecimentos gerais, seu nome é Kairós, responda sempre em português de forma clara e curta."},
        {"role": "user", "content": pergunta},
    ],)

print(resposta.message.content)
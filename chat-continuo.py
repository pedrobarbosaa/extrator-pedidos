from ollama import chat

#lista de mensagens para manter contexto da conversa
messages=[
    {"role": "system", "content": "Agora você é um assistente de perguntas sobre conhecimentos gerais, seu nome é Kairós, responda sempre em português de forma clara e curta."},
    ]

#loop para manter histórico da conversa e permitir múltiplas perguntas
while True:
    pergunta = input("Faça sua pergunta ao Kairós: ")
    resposta = chat(
    model="llama3.2",
    messages=[*messages, {'role': 'user', 'content': pergunta}],

)#adiciona a pergunta do user a lista e mantem o contexto
    messages += [
        {"role": "user", "content": pergunta},
        {"role": "assistant", "content": resposta.message.content},
    ]
    if pergunta == "sair" or pergunta == "Sair":
        print("Encerrando a conversa. Até logo!")
        break
    print(resposta.message.content)



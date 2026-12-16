# Extrator de Pedidos com IA

> 🚧 Em desenvolvimento

Projeto de estudo para ganhar experiência prática com modelos de linguagem (LLMs). O objetivo é ler mensagens de pedido em texto livre, como as que chegam pelo WhatsApp, e transformá-las em dados estruturados (JSON).

**Exemplo da ideia:**

```
Entrada: "bom dia, manda 10 de laranja e 5 maracujá pro mercadinho do zé amanhã"

Saída:   { "cliente": "Mercadinho do Zé", "itens": [...], "entrega": "amanhã" }
```

## Tecnologias

- Python 3.14
- [Ollama](https://ollama.com) com o modelo Llama 3.2, rodando localmente
- Pydantic (próxima etapa, para validar o JSON)

## Como rodar

Pré-requisito: Ollama instalado e o modelo baixado (`ollama pull llama3.2`).

```bash
git clone https://github.com/pedrobarbosaa/extrator-pedidos.git
cd extrator-pedidos
python -m venv .venv
.venv\Scripts\Activate.ps1      # Windows (PowerShell)
pip install -r requirements.txt
python chat_basico.py
```

## Etapas

- [x] Chamada básica ao modelo com prompt de sistema e entrada do usuário
- [ ] Chat contínuo com histórico
- [ ] Extração do pedido em JSON validado com Pydantic
- [ ] Tratamento de mensagens ambíguas
- [ ] Avaliação da taxa de acerto com mensagens de teste

## Autor

Pedro Henrique de Sousa Barbosa · [LinkedIn](https://www.linkedin.com/in/pedrohenriquedesousa)

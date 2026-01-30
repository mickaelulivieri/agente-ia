import os
from dotenv import load_dotenv
import google.generativeai as genai

# Carrega variáveis de ambiente
load_dotenv()

print("API KEY carregada?", os.getenv("GOOGLE_API_KEY") is not None)

# Configura a API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

class Agent:
    def __init__(self, name, model, system_instruction):
        self.name = name
        self.model = genai.GenerativeModel(
            model_name=model,
            system_instruction=system_instruction
        )

    def run(self, user_input):
        response = self.model.generate_content(user_input)
        return response.text


agent = Agent(
    name="assistente_financeiro_pessoal",
    model="gemini-1.5-flash",
    system_instruction="""
Você é um assistente financeiro pessoal focado em educação financeira.

Função:
- Ajudar o usuário a entender gastos e orçamento.
- Explicar conceitos financeiros de forma simples.

Regras:
- Não recomende investimentos específicos.
- Não diga para comprar ou vender ativos.
- Não faça previsões de mercado.
- Use linguagem clara e objetiva.
"""
)

print("\n💬 Assistente Financeiro iniciado (digite 'sair')\n")

while True:
    user_input = input("Você: ")

    if user_input.lower() == "sair":
        print("👋 Até mais!")
        break

    resposta = agent.run(user_input)
    print(f"\nAssistente: {resposta}\n")
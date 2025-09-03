
from langchain_openai import AzureChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# Configuração do modelo no Azure
llm = AzureChatOpenAI(
    deployment_name="gpt-35-turbo",  # ou gpt-4 dependendo do seu recurso no Azure
    temperature=0,
    api_version="2023-07-01-preview"
)

# Template de prompt para gerar testes unitários
template = """
Você é um assistente especializado em testes de software.
Gere testes unitários em Python (usando pytest) para o seguinte código:

Código:
{codigo}

Certifique-se de que os testes cubram os comportamentos principais.
"""

prompt = PromptTemplate(
    input_variables=["codigo"],
    template=template
)

# Cria a cadeia
chain = LLMChain(llm=llm, prompt=prompt)

# Exemplo de código a ser analisado
codigo_exemplo = """
def soma(a, b):
    return a + b

def dividir(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não permitida.")
    return a / b
"""

# Executa a geração de testes
testes_gerados = chain.run(codigo=codigo_exemplo)

print("===== TESTES GERADOS =====")
print(testes_gerados)

import os
from dotenv import load_dotenv
from llama_parse import LlamaParse

#  Tenta carregar o ficheiro .env
load_dotenv()

#  Pega a chave da memória
api_key = os.getenv("LLAMA_CLOUD_API_KEY")

if not api_key:
    print(" Erro: Chave não encontrada! Verifica se o ficheiro se chama exatamente '.env'")
else:
    print(f" Chave carregada com sucesso: {api_key[:10]}...")

    #  Testa a conexão real com o LlamaParse
    try:
        parser = LlamaParse(api_key=api_key, result_type="markdown")
        print(" Conexão com LlamaParse estabelecida!")
    except Exception as e:
        print(f" Erro na conexão: {e}")
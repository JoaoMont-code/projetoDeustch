import os
import sys
from dotenv import load_dotenv
from llama_parse import LlamaParse

load_dotenv()

def processar_exame(caminho_pdf):
    # Configura o leitor de PDF com IA
    parser = LlamaParse(
        api_key=os.getenv("LLAMA_CLOUD_API_KEY"),
        result_type="markdown" # Transforma o PDF em texto fácil para o Java ler
    )
    
    # Extração real
    documentos = parser.load_data(caminho_pdf)
    
    # Pega o texto extraído
    texto_final = ""
    for doc in documentos:
        texto_final += doc.text
        
    print(texto_final) # O Java vai capturar isso aqui

if __name__ == "__main__":
    if len(sys.argv) > 1:
        processar_exame(sys.argv[1])
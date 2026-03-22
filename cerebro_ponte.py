import sys

def analisar_medico(arquivo):
    # Simulação da tua IA (LlamaParse/CrewAI)
    print(f"--- ANALISANDO DOCUMENTO: {arquivo} ---")
    print("Diagnóstico Sugerido: Infeção Respiratória.")
    print("Termos encontrados em Alemão: Husten (Tosse), Fieber (Febre).")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        analisar_medico(sys.argv[1])
    else:
        print("Nenhum ficheiro fornecido.")
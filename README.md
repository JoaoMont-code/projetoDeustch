# 🏥 GesundheitsDaten-Brücke (Ponte de Dados de Saúde)

**GesundheitsDaten-Brücke** é uma solução para a interoperabilidade de dados na saúde internacional. O projeto conecta sistemas médicos heterogêneos de diferentes países e idiomas, facilitando a extração, padronização e comunicação de informações de saúde de forma estruturada.

---

## 💡 O Problema e a Solução

- **O Desafio:** A falta de padronização e as barreiras linguísticas entre sistemas médicos de diferentes países dificultam a troca ágil de informações de pacientes e prontuários.
- **A Solução:** Uma arquitetura híbrida que une a robustez do **Java (Spring Boot / Maven)** no backend com rotinas de extração de documentos e processamento inteligente em **Python**.

---

## 📁 Estrutura do Repositório

```text
projetoDeustch/
│
├── 📁 src/main/           # Backend Java (API / Lógica principal)
├── 📄 pom.xml             # Dependências e configurações do Maven
├── 📄 mvnw.cmd            # Wrapper do Maven para execução local
│
├── 📄 ExtraiDados.py      # Módulo Python para extração de dados em documentos
├── 📄 cerebro_ponte.py    # Core de processamento e inteligência da ponte
├── 📄 texte_conexao.py    # Script para validação de conexão e testes
│
├── 📄 documento_teste.pdf # Documento de apoio para validação das rotinas de extração
└── 📄 requirements.txt    # Gerenciamento de bibliotecas do Python

# Mundo Invest - Client Management & Pipefy Integration

Esta é uma API RESTful de alto desempenho desenvolvida em **FastAPI** para o gerenciamento de leads e clientes da **Mundo Invest**, integrada ao fluxo de funil de vendas do **Pipefy**. O sistema automatiza a esteira de entrada de clientes e intercepta webhooks de atualização de cards, aplicando regras de negócio inteligentes baseadas no patrimônio líquido para definir a prioridade do atendimento.

## 🛠️ Tecnologias Utilizadas
* Python 3.13+
* FastAPI
* Uvicorn
* SQLAlchemy (ORM)
* SQLite (Banco de dados local)
* Pytest (Testes automatizados)
* Pydantic v2 (Validação de contratos de dados)

---

## 🚀 Instruções de Execução Local

### Pré-requisitos
* Python instalado (Versão 3.13 estável recomendada).
* Terminal de sua escolha (PowerShell, Bash ou Prompt de Comando).

### Passo a Passo para Instalação e Inicialização

1. **Navegue até a pasta raiz do projeto:**
   ```powershell
   cd "C:\Users\User\Desktop\TESTE TÉCNICO Desenvolvedor Backend (Client Management & Pipefy Integration)\mundo_invest_api"
# Exercício 4.2 — Servidor MCP local que consome a API do 4.1

**Aluno:** Marcos Lopes Meira
**Disciplina:** Governo Digital (Mestrado IDP)

Servidor MCP (transporte stdio) que expõe a API REST de tarefas do Exercício 4.1 (`http://localhost:8000`) como duas tools:

| Tool | Chamada HTTP por baixo | Retorno |
|---|---|---|
| `criar_tarefa(titulo: str)` | `POST /tarefas` com `{"titulo": titulo}` | objeto `{"id", "titulo", "concluida"}` |
| `listar_tarefas()` | `GET /tarefas` | lista de tarefas |

## Como rodar

```bash
pip install -r requirements.txt
# terminal 1: API do 4.1
cd ../exercicio-4.1 && uvicorn app.main:app --port 8000
# terminal 2: cliente de teste (sobe o servidor MCP via stdio)
python cliente_teste.py
```

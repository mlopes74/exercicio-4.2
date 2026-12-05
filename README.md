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

O `cliente_teste.py` sobe o `servidor_mcp.py` via stdio, faz `initialize`, `list_tools`, chama `criar_tarefa` com `{"titulo": "tarefa via mcp"}` e depois `listar_tarefas`, e imprime no stdout só um JSON (logs vão para o stderr):

```json
{"tools": ["criar_tarefa", "listar_tarefas"], "criar_resultado": {"id": 1, "titulo": "tarefa via mcp", "concluida": false}, "listar_resultado": [{"id": 1, "titulo": "tarefa via mcp", "concluida": false}]}
```

Funciona com o SDK `mcp` 1.x (`FastMCP`) e 2.x (`MCPServer`), e o cliente lê o resultado tanto de `structuredContent` quanto de um ou vários `TextContent`.

## Reflexão

Quem chama a tool `criar_tarefa` não precisa saber que por baixo há um `POST` para `http://localhost:8000/tarefas` com corpo JSON que responde `201`: o MCP tornou irrelevantes o verbo HTTP, a URL e a porta, os status codes e a serialização JSON, porque o chamador só vê um nome de função com um argumento `titulo` e recebe a tarefa já como objeto.

"""Servidor MCP (stdio) que expõe a API REST de tarefas do Exercício 4.1."""

import httpx

try:  # mcp 1.x
    from mcp.server.fastmcp import FastMCP
except ImportError:  # mcp 2.x renomeou FastMCP para MCPServer
    from mcp.server.mcpserver import MCPServer as FastMCP

API_URL = "http://localhost:8000"

mcp = FastMCP("tarefas-mcp")


@mcp.tool()
def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa na API do 4.1 e devolve a tarefa criada."""
    resp = httpx.post(f"{API_URL}/tarefas", json={"titulo": titulo}, timeout=10)
    resp.raise_for_status()
    return resp.json()


@mcp.tool()
def listar_tarefas() -> list:
    """Lista todas as tarefas cadastradas na API do 4.1."""
    resp = httpx.get(f"{API_URL}/tarefas", timeout=10)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    mcp.run()

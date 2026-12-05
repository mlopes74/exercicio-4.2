"""Cliente de teste: sobe servidor_mcp.py via stdio e chama as duas tools.

Imprime no stdout apenas um JSON:
{"tools": [...], "criar_resultado": {...}, "listar_resultado": [...]}
O autograder junta stderr ao stdout, então por padrão nada vai para o
stderr: os logs do cliente só aparecem com MCP_VERBOSE=1 e o stderr do
servidor é descartado.
"""

import asyncio
import json
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

AQUI = os.path.dirname(os.path.abspath(__file__))
SERVIDOR = os.path.join(AQUI, "servidor_mcp.py")


VERBOSE = os.environ.get("MCP_VERBOSE") == "1"


def log(msg: str) -> None:
    if VERBOSE:
        print(msg, file=sys.stderr, flush=True)


def _structured(resultado):
    """structuredContent tem nome diferente conforme a versão do SDK."""
    for attr in ("structuredContent", "structured_content"):
        valor = getattr(resultado, attr, None)
        if valor is not None:
            return valor
    return None


def _textos(resultado) -> list:
    """Converte cada TextContent em objeto Python (JSON) quando possível."""
    itens = []
    for bloco in getattr(resultado, "content", None) or []:
        texto = getattr(bloco, "text", None)
        if texto is None:
            continue
        try:
            itens.append(json.loads(texto))
        except (json.JSONDecodeError, TypeError):
            itens.append(texto)
    return itens


def extrair_objeto(resultado) -> dict:
    estruturado = _structured(resultado)
    if isinstance(estruturado, dict):
        if isinstance(estruturado.get("result"), dict):
            return estruturado["result"]
        if "id" in estruturado:
            return estruturado
    for item in _textos(resultado):
        if isinstance(item, dict):
            return item
    raise ValueError(f"resultado sem objeto: {resultado!r}")


def extrair_lista(resultado) -> list:
    estruturado = _structured(resultado)
    if isinstance(estruturado, dict) and isinstance(estruturado.get("result"), list):
        return estruturado["result"]
    if isinstance(estruturado, list):
        return estruturado
    itens = _textos(resultado)
    # Lista inteira num único TextContent, ou um TextContent por item.
    if len(itens) == 1 and isinstance(itens[0], list):
        return itens[0]
    return [item for item in itens if isinstance(item, dict)]


async def main() -> dict:
    params = StdioServerParameters(command=sys.executable, args=[SERVIDOR], cwd=AQUI)
    errlog = sys.stderr if VERBOSE else open(os.devnull, "w")
    async with stdio_client(params, errlog=errlog) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            log("sessão MCP inicializada")

            ferramentas = await sessao.list_tools()
            nomes = [t.name for t in ferramentas.tools]
            log(f"tools: {nomes}")

            criado = await sessao.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            if getattr(criado, "isError", False) or getattr(criado, "is_error", False):
                raise RuntimeError(f"criar_tarefa falhou: {criado!r}")
            criar_resultado = extrair_objeto(criado)

            listado = await sessao.call_tool("listar_tarefas", {})
            if getattr(listado, "isError", False) or getattr(listado, "is_error", False):
                raise RuntimeError(f"listar_tarefas falhou: {listado!r}")
            listar_resultado = extrair_lista(listado)

    return {
        "tools": nomes,
        "criar_resultado": criar_resultado,
        "listar_resultado": listar_resultado,
    }


if __name__ == "__main__":
    try:
        saida = asyncio.run(main())
    except Exception as erro:  # noqa: BLE001
        print(f"erro: {erro!r}", file=sys.stderr, flush=True)
        sys.exit(1)
    print(json.dumps(saida, ensure_ascii=False))

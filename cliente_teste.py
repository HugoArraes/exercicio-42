import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVIDOR = Path(__file__).resolve().with_name("servidor_mcp.py")


def extrair_json(resultado, como_lista: bool = False):
    """Extrai o JSON devolvido por uma tool, independente da versão do SDK."""
    valores = []
    for item in getattr(resultado, "content", []) or []:
        texto = getattr(item, "text", None)
        if texto is None:
            continue
        try:
            valores.append(json.loads(texto))
        except json.JSONDecodeError:
            continue

    if valores:
        if como_lista:
            if len(valores) == 1 and isinstance(valores[0], list):
                return valores[0]
            return valores
        return valores[0] if len(valores) == 1 else valores

    estruturado = getattr(resultado, "structuredContent", None)
    if estruturado is None:
        estruturado = getattr(resultado, "structured_content", None)
    if estruturado is not None:
        if (
            como_lista
            and isinstance(estruturado, dict)
            and set(estruturado) == {"result"}
        ):
            return estruturado["result"]
        return estruturado

    if como_lista:
        return []

    raise RuntimeError("A tool não devolveu conteúdo JSON")


async def main() -> dict:
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVIDOR)],
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]

            criar = await session.call_tool(
                "criar_tarefa", {"titulo": "tarefa via mcp"}
            )
            listar = await session.call_tool("listar_tarefas", {})

            return {
                "tools": nomes,
                "criar_resultado": extrair_json(criar),
                "listar_resultado": extrair_json(listar, como_lista=True),
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))

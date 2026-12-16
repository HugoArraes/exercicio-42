import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVIDOR = Path(__file__).resolve().with_name("servidor_mcp.py")


def extrair_json(resultado):
    """Extrai o JSON devolvido por uma tool, independente da versão do SDK."""
    for item in getattr(resultado, "content", []) or []:
        texto = getattr(item, "text", None)
        if texto is not None:
            try:
                return json.loads(texto)
            except json.JSONDecodeError:
                continue

    estruturado = getattr(resultado, "structuredContent", None)
    if estruturado is not None:
        return estruturado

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
                "listar_resultado": extrair_json(listar),
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))

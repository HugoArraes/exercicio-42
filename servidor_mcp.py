import logging

import httpx

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:  # SDK MCP 2.x renomeou FastMCP para MCPServer
    from mcp.server.mcpserver import MCPServer as FastMCP

# O autograde combina stdout e stderr ao capturar o cliente; evita ruído do httpx.
for _logger in ("httpx", "httpx2", "httpcore", "httpcore2"):
    logging.getLogger(_logger).setLevel(logging.WARNING)

API = "http://localhost:8000"
mcp = FastMCP("tarefas-mcp")


@mcp.tool()
def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa na API e devolve o objeto criado."""
    resp = httpx.post(f"{API}/tarefas", json={"titulo": titulo}, timeout=10)
    resp.raise_for_status()
    return resp.json()


@mcp.tool()
def listar_tarefas() -> list:
    """Lista as tarefas cadastradas na API."""
    resp = httpx.get(f"{API}/tarefas", timeout=10)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    mcp.run()  # transporte stdio por padrão

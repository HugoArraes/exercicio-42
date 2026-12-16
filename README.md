# Exercício 4.2 — MCP server local que consome a API 4.1

MCP server via stdio que expõe tools de uma lista de tarefas e as implementa chamando a API REST do Exercício 4.1 em `http://localhost:8000`.

```text
Agente / LLM ──MCP──▶ servidor_mcp.py ──HTTP──▶ API 4.1 (localhost:8000)
```

## Requisitos

- Exercício 4.1 concluído e API rodando em `http://localhost:8000`
- Python ≥ 3.10 e pip
- SDK oficial MCP para Python (`mcp`) e `httpx`

## Instalação

```bash
pip install -r requirements.txt
```

## Como rodar

Terminal A — no repositório do Exercício 4.1, reinicie a API para deixar o store limpo:

```bash
uvicorn app.main:app --port 8000
```

Terminal B — no repositório do Exercício 4.2:

```bash
python cliente_teste.py
```

O cliente sobe `servidor_mcp.py` via stdio, lista as tools, cria uma tarefa e lista as tarefas. A saída no stdout é um único envelope JSON:

```json
{
  "tools": ["criar_tarefa", "listar_tarefas"],
  "criar_resultado": {"id": 1, "titulo": "tarefa via mcp", "concluida": false},
  "listar_resultado": [{"id": 1, "titulo": "tarefa via mcp", "concluida": false}]
}
```

## Tools expostas

| Tool | Assinatura | Comportamento |
|---|---|---|
| `criar_tarefa` | `criar_tarefa(titulo: str) -> dict` | Faz `POST /tarefas` na API e devolve a tarefa criada |
| `listar_tarefas` | `listar_tarefas() -> list` | Faz `GET /tarefas` na API e devolve a lista |

## Compatibilidade com o SDK MCP

O servidor funciona com `mcp` 1.x (`FastMCP`) e 2.x (`MCPServer`). O cliente de teste normaliza a resposta das tools tanto quando o conteúdo vem em um único bloco JSON quanto quando uma lista é dividida em múltiplos blocos de conteúdo.

## Estrutura do repositório

```text
.
├── servidor_mcp.py        # MCP server (tools que chamam a API 4.1)
├── cliente_teste.py       # imprime o envelope JSON consumido na validação
├── requirements.txt       # mcp, httpx
├── README.md
└── .autograde-exercise    # 4.2
```

## Troubleshooting

- **API 4.1 não está no ar:** suba `uvicorn app.main:app --port 8000` no repositório do Exercício 4.1.
- **JSON inválido no stdout:** garanta que `cliente_teste.py` imprima apenas `json.dumps(...)`; logs devem ir para `stderr`.
- **Nome de tool divergente:** as tools precisam se chamar exatamente `criar_tarefa` e `listar_tarefas`.
- **`criar_resultado` sem `id`:** a tool precisa chamar a API de verdade e devolver o JSON retornado por ela.

"""Confere a estrutura das ADRs e os links internos da documentação.

Regras:
- toda ADR em docs/adr/NNNN-*.md tem cabeçalho com `status:` válido e a seção "## Fontes";
- toda ADR aparece no índice docs/adr/README.md;
- todo link relativo em arquivos Markdown aponta para um arquivo que existe.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
STATUS_VALIDOS = {"proposta", "aceita", "rejeitada", "obsoleta", "substituída"}
LINK = re.compile(r"\]\(([^)\s]+)\)")
IGNORAR = ("http://", "https://", "mailto:", "#")
PASTAS_FORA = {".git", "node_modules", ".venv", "venv"}


def conferir_adrs() -> list[str]:
    erros: list[str] = []
    pasta = RAIZ / "docs" / "adr"
    indice = (pasta / "README.md").read_text(encoding="utf-8")
    for adr in sorted(pasta.glob("[0-9][0-9][0-9][0-9]-*.md")):
        texto = adr.read_text(encoding="utf-8")
        nome = adr.relative_to(RAIZ)
        cabecalho = re.match(r"---\n(.*?)\n---\n", texto, re.S)
        if not cabecalho:
            erros.append(f"{nome}: falta o cabeçalho entre '---'")
        else:
            status = re.search(r"^status:\s*(\S+)", cabecalho.group(1), re.M)
            if not status or status.group(1) not in STATUS_VALIDOS:
                erros.append(f"{nome}: status ausente ou inválido")
        if not re.search(r"^## Fontes\s*$", texto, re.M):
            erros.append(f"{nome}: falta a seção '## Fontes'")
        if adr.name not in indice:
            erros.append(f"{nome}: não está no índice docs/adr/README.md")
    return erros


def conferir_links() -> list[str]:
    erros: list[str] = []
    for arquivo in sorted(RAIZ.rglob("*.md")):
        if PASTAS_FORA.intersection(arquivo.relative_to(RAIZ).parts):
            continue
        texto = arquivo.read_text(encoding="utf-8")
        texto = re.sub(r"```.*?```", "", texto, flags=re.S)
        for alvo in LINK.findall(texto):
            if alvo.startswith(IGNORAR):
                continue
            caminho = (arquivo.parent / alvo.split("#", 1)[0]).resolve()
            if not caminho.exists():
                erros.append(f"{arquivo.relative_to(RAIZ)}: link quebrado para {alvo}")
    return erros


def main() -> int:
    erros = conferir_adrs() + conferir_links()
    for erro in erros:
        print(f"erro: {erro}")
    if erros:
        return 1
    print("documentação ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())

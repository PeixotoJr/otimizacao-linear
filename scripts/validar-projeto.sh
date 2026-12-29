#!/usr/bin/env bash
# Valida o repositório: estilo, testes, estrutura e regras de reprodutibilidade.
# Uso: bash scripts/validar-projeto.sh   (a partir de qualquer pasta)
set -uo pipefail
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RAIZ" || exit 2
falhas=0
etapa() { printf '\n== %s\n' "$1"; }
falhou() { echo "   FALHOU: $1"; falhas=$((falhas + 1)); }

etapa "Estilo (ruff)"
ruff check . || falhou "ruff encontrou problemas"

etapa "Caminhos absolutos em código Python"
if grep -rnE "(['\"])(/home/|/Users/|[A-Za-z]:\\\\)" --include='*.py' python tests 2>/dev/null; then
    falhou "há caminhos absolutos (use caminhos relativos ou otimizacao.dados)"
else
    echo "   ok"
fi

etapa "Livro-base fora do repositório"
if [ -n "$(find . -path ./.venv -prune -o -iname '*arenales*.pdf' -print -o -iname '*pesquisa_operacional*.pdf' -print)" ]; then
    falhou "PDF do livro-base encontrado"
else
    echo "   ok"
fi

etapa "Workflows do GitHub Actions (actionlint)"
if command -v actionlint >/dev/null; then
    if actionlint -color=false .github/workflows/*.yml; then echo "   ok"; else falhou "actionlint"; fi
else
    echo "   pulado: actionlint não instalado (pip install actionlint-py shellcheck-py)"
fi

etapa "Testes (pytest)"
python -m pytest -q || falhou "pytest"

echo
if [ "$falhas" -eq 0 ]; then
    echo "Validação concluída sem falhas."
else
    echo "Validação concluída com $falhas falha(s)."
fi
exit "$falhas"

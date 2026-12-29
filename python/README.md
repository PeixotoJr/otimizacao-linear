# Python

| Pasta | Conteúdo |
|---|---|
| `otimizacao/` | pacote reutilizável (instalado com `pip install -e .`) |
| `topicos/tNN/` | exemplo de cada tópico: `README.md`, `exemplo.py` e `exemplo.ipynb` equivalentes |
| `notebooks/` | notebooks completos por tema (em desenvolvimento) |

Executar um exemplo (a partir da raiz do repositório):

```bash
python python/topicos/t04/exemplo.py
bash scripts/executar-exemplos.sh         # todos
python scripts/gerar_notebooks.py          # regenera os .ipynb a partir dos .py
```

Os exemplos também rodam sem instalar o pacote: cada script acrescenta `python/` ao `sys.path` se `otimizacao` não estiver instalado.

## Pacote `otimizacao`

| Módulo | Conteúdo | Tópicos |
|---|---|---|
| `dados.py` | `carregar`, `listar` (instâncias de `dados/didaticos/`) e `carregar_livro` (arquivos locais do aluno em `dados/livro/`) | todos |
| `modelos.py` | `ProblemaLinear` (validação de dimensões, tipos e valores ausentes) e `resolver` (HiGHS via SciPy, com duais na convenção do livro) | todos |
| `forma_padrao.py` | máx → mín, folgas, excessos, variáveis livres e não positivas, $b<0$; recuperação da solução original | T03 |
| `grafico.py` | vértices da região factível 2D, ótimo por vértices, gráfico com curvas de nível | T04 |
| `simplex.py` | soluções básicas, simplex revisado, simplex em tabelas com frações exatas, regras de Dantzig e de Bland, duas fases (com remoção de linhas redundantes) | T05–T08 |
| `dualidade.py` | construção do dual, folgas complementares | T10 |
| `sensibilidade.py` | multiplicadores simplex, faixas de validade de $b$ e de $c$ | T11 |
| `dual_simplex.py` | dual simplex em tabelas e inclusão de nova restrição | T12 |
| `inteira.py` | *branch-and-bound* didático (registro da árvore), corte de Gomory | T15 |
| `redes.py` | Dijkstra, Ford, CPM, Kruskal, Ford-Fulkerson (com corte mínimo), simplex para redes | T16 |

Os algoritmos são **didáticos**: priorizam a correspondência com o livro (notação, ordem dos passos, tabelas) sobre o desempenho. Para problemas reais use HiGHS, CBC ou NetworkX.

## Testes

| Pasta | O que verifica |
|---|---|
| `tests/unitarios/` | cada módulo, inclusive casos extremos: infactível, ilimitado, ótimos múltiplos, degeneração, ciclagem (exemplo de Beale com e sem Bland), posto incompleto, restrições redundantes, variáveis livres, $b<0$, valores ausentes, dimensões incompatíveis |
| `tests/algoritmos/` | implementações didáticas contra HiGHS (SciPy) e NetworkX em instâncias aleatórias com sementes fixas |
| `tests/reprodutibilidade/` | saída dos exemplos, números dos slides, gabaritos e convenções de sinal |
| `tests/notebooks/` | notebooks sincronizados com os scripts e executáveis (`-m lento`) |
| `tests/laboratorios/` | núcleo JavaScript dos laboratórios contra referências geradas pelo pacote (`node:test`) e ESLint |
| `tests/validacao/` | estrutura, links e metadados do repositório; portal gerado (links, acessibilidade, contraste); navegador real (opcional) |

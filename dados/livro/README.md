# Dados do livro-base

Os dados, tabelas e exemplos de Arenales et al. (2011) **não são distribuídos** neste repositório (ver [LICENSE-CONTEUDO.md](../../LICENSE-CONTEUDO.md)). Arquivos `.json`, `.csv` e `.xlsx` desta pasta são ignorados pelo Git.

| Referência | Uso no curso | Arquivo local (opcional) | Situação |
|---|---|---|---|
| Seção 1.3, exemplo ilustrativo de modelagem (MRP), pp. 5–11 | OTL-T01 | `mrp_secao_1_3.json` | substituído no repositório pela instância autoral [`mrp_didatico`](../didaticos/mrp_didatico.json); o deck do Cap. 1 mantém os números do livro |

## Como usar os dados do livro com o seu exemplar

Quem tiver o livro pode digitar os dados do exemplo da Seção 1.3 em `dados/livro/mrp_secao_1_3.json`, com os mesmos campos de `mrp_didatico.json`:

| Campo | Conteúdo |
|---|---|
| `semanas` | número de semanas do horizonte |
| `demanda_item1` | lista com a demanda semanal do item final |
| `custo_estoque` | `{"1": ..., "2": ...}` custo de estocar uma unidade por semana |
| `custo_setup` | `{"1": ..., "2": ...}` custo de preparação por lote |
| `custo_unitario` | `{"1": ..., "2": ...}` custo de produção por unidade |
| `horas_por_unidade` | `{"1": ..., "2": ...}` horas de máquina por unidade |
| `capacidade_horas` | horas disponíveis por semana |

Com o arquivo presente, `python python/topicos/t01/exemplo.py` usa esses dados e reproduz os números do deck do Cap. 1; o teste `test_mrp_cap01_com_dados_do_livro` (em `tests/reprodutibilidade/test_numeros_slides.py`) passa a ser executado. Sem o arquivo, o teste é pulado e o exemplo usa `mrp_didatico`.

Para simular a ausência do arquivo: `OTL_SEM_DADOS_LIVRO=1`.

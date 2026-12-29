# Perguntas frequentes

### O livro-base está disponível no repositório?

Não. O livro é protegido por direitos autorais. O repositório cita seções, exemplos e exercícios pelo número; os exemplos numéricos são autorais. Ver [LICENSE-CONTEUDO.md](../LICENSE-CONTEUDO.md).

### Qual versão do Python devo usar?

Python 3.11 ou superior. As versões das bibliotecas em `requirements.txt` foram escolhidas para funcionar a partir do 3.11.

### Por que o PuLP está fixado na versão 2.9?

As versões 3.x e 4.x mudaram a API. Os exemplos da disciplina usam a API clássica (`LpProblem`, `LpVariable`, `lpSum`) e o *solver* CBC, que vem embutido na versão 2.9.

### O `pi` do PuLP tem sinal diferente do λ do livro. Quem está certo?

Os dois. O sinal depende de o problema ser de máximo ou de mínimo e da convenção do *software*. Ver [convencoes-de-sinal.md](convencoes-de-sinal.md).

### "Viável" ou "factível"?

Usamos **factível**, a terminologia do livro-base. Ver [notacao.md](notacao.md).

### Preciso instalar LaTeX?

Só para compilar os slides localmente. Os PDFs serão gerados automaticamente pelo GitHub Actions e publicados no portal.

### Posso usar ferramentas de IA nos exercícios?

Depende das regras de cada atividade. Ver [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md).

### Encontrei um erro em um slide ou exemplo. O que faço?

Abra uma *issue* com o modelo "Erro conceitual ou de cálculo", indicando o tópico, o arquivo e o valor esperado.

# Dashboard Financeiro 📊

Controle financeiro simples em Python: lê um CSV de lançamentos, mostra o resumo no terminal e gera um relatório HTML com totais e gráfico mensal.

## O que faz

- Soma **receitas**, **despesas** e **saldo**
- Agrupa por **mês** e por **categoria** de despesa
- Gera `relatorio.html` com os totais e barras por mês
- Valida os dados do CSV (tipo e data)

## Como rodar

Pré-requisito: Python 3 instalado. Não precisa instalar nenhuma biblioteca.

```bash
python dashboard_financeiro.py
```

Isso usa `dados_exemplo.csv` e gera `relatorio.html`. Para usar seus próprios dados:

```bash
python dashboard_financeiro.py meus_dados.csv meu_relatorio.html
```

O CSV precisa ter as colunas `data,tipo,descricao,valor,categoria`, com `tipo` igual a `receita` ou `despesa` e data no formato `AAAA-MM-DD`. Veja `dados_exemplo.csv` como modelo.

## Tecnologias

- Python 3 (biblioteca padrão)

## Estrutura

```text
dashboard_financeiro.py  # leitura do CSV, resumo e geração do HTML
dados_exemplo.csv        # 13 lançamentos fictícios de exemplo
relatorio_exemplo.html   # relatório gerado a partir do exemplo
requirements.txt         # sem dependências externas
```

## Autor

Guilherme Gomes — estudante de Análise e Desenvolvimento de Sistemas.

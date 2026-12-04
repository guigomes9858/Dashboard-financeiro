"""Dashboard de controle financeiro (projeto de portfólio).

Lê um arquivo CSV com colunas data,tipo,descricao,valor e categoria,
mostra um resumo no terminal e gera um relatório HTML (relatorio.html)
com totais e um gráfico de barras simples em SVG.

Uso:
    python dashboard_financeiro.py
    python dashboard_financeiro.py dados_exemplo.csv
    python dashboard_financeiro.py dados_exemplo.csv relatorio.html

Sem dependências externas — só a biblioteca padrão do Python 3.
"""

import csv
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path


def carregar_lancamentos(caminho):
    """Lê o CSV e devolve uma lista de lançamentos validados."""
    lancamentos = []
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            tipo = linha["tipo"].strip().lower()
            if tipo not in ("receita", "despesa"):
                raise ValueError(f"Tipo inválido na linha: {linha}")
            lancamentos.append(
                {
                    "data": datetime.strptime(linha["data"].strip(), "%Y-%m-%d").date(),
                    "tipo": tipo,
                    "descricao": linha["descricao"].strip(),
                    "valor": float(linha["valor"]),
                    "categoria": linha["categoria"].strip(),
                }
            )
    if not lancamentos:
        raise ValueError("O arquivo CSV não tem lançamentos.")
    return lancamentos


def resumir(lancamentos):
    """Calcula totais, saldo e agrupamentos por mês e por categoria."""
    receitas = sum(l["valor"] for l in lancamentos if l["tipo"] == "receita")
    despesas = sum(l["valor"] for l in lancamentos if l["tipo"] == "despesa")
    por_mes = defaultdict(lambda: {"receita": 0.0, "despesa": 0.0})
    for lancamento in lancamentos:
        mes = lancamento["data"].strftime("%Y-%m")
        por_mes[mes][lancamento["tipo"]] += lancamento["valor"]
    por_categoria = defaultdict(float)
    for lancamento in lancamentos:
        if lancamento["tipo"] == "despesa":
            por_categoria[lancamento["categoria"]] += lancamento["valor"]
    return {
        "receitas": receitas,
        "despesas": despesas,
        "saldo": receitas - despesas,
        "por_mes": dict(sorted(por_mes.items())),
        "por_categoria": dict(
            sorted(por_categoria.items(), key=lambda item: item[1], reverse=True)
        ),
    }


def _barra(valor, maximo, largura_maxima=400):
    """Largura em pixels de uma barra, proporcional ao maior valor."""
    if maximo <= 0:
        return 0
    return round(valor / maximo * largura_maxima)


def gerar_html(resumo, titulo="Dashboard financeiro"):
    """Gera o relatório HTML com os totais e o gráfico mensal."""
    maximo = max(
        (mes["receita"] for mes in resumo["por_mes"].values()),
        default=0,
    )
    maximo = max(maximo, *(mes["despesa"] for mes in resumo["por_mes"].values()))
    linhas_mensais = "".join(
        f"""<tr><td>{mes}</td>
        <td><div class="barra receita" style="width:{_barra(valores['receita'], maximo)}px"></div> R$ {valores['receita']:,.2f}</td>
        <td><div class="barra despesa" style="width:{_barra(valores['despesa'], maximo)}px"></div> R$ {valores['despesa']:,.2f}</td>
        <td>R$ {valores['receita'] - valores['despesa']:,.2f}</td></tr>"""
        for mes, valores in resumo["por_mes"].items()
    )
    linhas_categorias = "".join(
        f"<tr><td>{categoria}</td><td>R$ {valor:,.2f}</td></tr>"
        for categoria, valor in resumo["por_categoria"].items()
    )
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head><meta charset="UTF-8"><title>{titulo}</title>
<style>
body {{ font-family: Arial, sans-serif; background: #121212; color: #fff; margin: 0; padding: 24px; }}
h1 {{ color: #00df9a; }} table {{ border-collapse: collapse; width: 100%; max-width: 900px; }}
td, th {{ border: 1px solid #2c2c2c; padding: 8px; text-align: left; }}
.barra {{ height: 14px; display: inline-block; vertical-align: middle; }}
.receita {{ background: #00df9a; }} .despesa {{ background: #e5484d; }}
.resumo span {{ margin-right: 24px; font-size: 18px; }}
</style></head>
<body>
<h1>{titulo}</h1>
<p class="resumo"><span>Receitas: <strong>R$ {resumo['receitas']:,.2f}</strong></span>
<span>Despesas: <strong>R$ {resumo['despesas']:,.2f}</strong></span>
<span>Saldo: <strong>R$ {resumo['saldo']:,.2f}</strong></span></p>
<h2>Por mês</h2>
<table><tr><th>Mês</th><th>Receitas</th><th>Despesas</th><th>Saldo</th></tr>
{linhas_mensais}</table>
<h2>Despesas por categoria</h2>
<table><tr><th>Categoria</th><th>Total</th></tr>
{linhas_categorias}</table>
</body></html>
"""


def main():
    entrada = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dados_exemplo.csv")
    saida = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("relatorio.html")
    lancamentos = carregar_lancamentos(entrada)
    resumo = resumir(lancamentos)
    print(f"Lançamentos: {len(lancamentos)}")
    print(f"Receitas:  R$ {resumo['receitas']:,.2f}")
    print(f"Despesas:  R$ {resumo['despesas']:,.2f}")
    print(f"Saldo:     R$ {resumo['saldo']:,.2f}")
    print("Despesas por categoria:")
    for categoria, valor in resumo["por_categoria"].items():
        print(f"  {categoria}: R$ {valor:,.2f}")
    saida.write_text(gerar_html(resumo), encoding="utf-8")
    print(f"Relatório gerado em: {saida}")


if __name__ == "__main__":
    main()

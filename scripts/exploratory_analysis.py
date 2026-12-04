#!/usr/bin/env python3
"""
exploratory_analysis.py — roda o checklist analítico padrão descrito em
references/framework-analitico.md sobre uma tabela (xlsx/csv/tsv) e imprime
um relatório em texto, além de salvar um JSON com os mesmos números para
reuso (ex.: alimentar a skill apresentacao-executiva-dados).

Não decide sozinho quais achados vão para o documento final — isso é
julgamento de quem está lendo o relatório. O script só garante que os
números de cada bloco do checklist sejam calculados de forma consistente,
para que a redação parta de dados reais, nunca de estimativas.

Uso:
    python exploratory_analysis.py arquivo.xlsx \
        --metric Clicks \
        --category Segments \
        --bucket-col "Word Count" \
        --driver-col Inlinks \
        --out resumo.json

Todos os --flags são opcionais. Sem nenhum, o script ainda roda os blocos
1 (estrutura) e 2 (estatística descritiva), que não dependem de saber qual
coluna é a métrica de negócio.
"""
import argparse
import json
import sys

import numpy as np
import pandas as pd


def load_table(path, sheet=None):
    if path.lower().endswith((".xlsx", ".xlsm", ".xls")):
        return pd.read_excel(path, sheet_name=sheet or 0)
    if path.lower().endswith(".tsv"):
        return pd.read_csv(path, sep="\t")
    return pd.read_csv(path)


def pct(n, d):
    return round(100 * n / d, 1) if d else 0.0


def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


def block_structure(df, out):
    section("1. ESTRUTURA E COMPLETUDE")
    print(f"Linhas: {len(df)}  |  Colunas: {len(df.columns)}")
    dup = int(df.duplicated().sum())
    print(f"Linhas duplicadas: {dup}")
    miss = df.isna().sum()
    miss_pct = (miss / len(df) * 100).round(1)
    miss_tbl = pd.DataFrame({"faltantes": miss, "pct": miss_pct})
    miss_tbl = miss_tbl[miss_tbl["faltantes"] > 0].sort_values("pct", ascending=False)
    if len(miss_tbl):
        print("\nColunas com dados faltantes:")
        print(miss_tbl.to_string())
    else:
        print("\nNenhuma coluna com dados faltantes.")
    out["structure"] = {
        "rows": len(df), "cols": len(df.columns), "duplicates": dup,
        "missing": {k: {"n": int(v["faltantes"]), "pct": float(v["pct"])}
                    for k, v in miss_tbl.to_dict("index").items()},
    }
    # Padrão de missingness: colunas que faltam exatamente juntas (mesmo bloco)
    if len(miss_tbl) >= 2:
        cols_with_na = miss_tbl.index.tolist()
        groups = df[cols_with_na].isna().apply(lambda r: tuple(r), axis=1).value_counts()
        if len(groups) <= 6:
            print("\nPadrões de ausência conjunta (linhas que faltam juntas indicam a mesma origem/fonte):")
            for pattern, n in groups.items():
                missing_here = [c for c, is_na in zip(cols_with_na, pattern) if is_na]
                if missing_here:
                    print(f"  {n} linhas faltando juntas em: {', '.join(missing_here)}")


def block_describe(df, out):
    section("2. ESTATÍSTICA DESCRITIVA (colunas numéricas)")
    num = df.select_dtypes(include=[np.number])
    if num.empty:
        print("Nenhuma coluna numérica detectada.")
        return
    desc = num.describe().T.round(2)
    print(desc.to_string())
    out["describe"] = json.loads(desc.to_json(orient="index"))


def block_concentration(df, metric, out):
    section(f"3. CONCENTRAÇÃO / PARETO — métrica: {metric}")
    s = df[metric].fillna(0)
    total = s.sum()
    zero_n = int((s == 0).sum())
    print(f"Linhas com {metric} = 0: {zero_n} ({pct(zero_n, len(s))}%)")
    if total == 0:
        print("Soma da métrica é zero — pulei o cálculo de concentração.")
        return
    sorted_desc = s.sort_values(ascending=False)
    shares = {}
    for p in (1, 5, 10, 20, 50):
        n = max(1, int(len(s) * p / 100))
        share = round(100 * sorted_desc.head(n).sum() / total, 1)
        shares[p] = share
        print(f"Top {p}% das linhas ({n}) concentram {share}% do total de {metric}")
    out["concentration"] = {"metric": metric, "total": float(total),
                             "zero_rows": zero_n, "zero_pct": pct(zero_n, len(s)),
                             "top_shares_pct": shares}


def block_correlation(df, metric, out):
    section(f"4. CORRELAÇÃO — o que realmente se move com {metric}")
    num = df.select_dtypes(include=[np.number])
    if metric not in num.columns:
        print(f"'{metric}' não é numérica — pulei correlação.")
        return
    corr = num.corr()[metric].drop(metric).sort_values(ascending=False).round(3)
    print(corr.to_string())
    out["correlation_with_metric"] = corr.to_dict()


def block_category(df, metric, category, out):
    section(f"5. QUEBRA POR CATEGORIA — {category} x {metric}")
    g = df.groupby(category, dropna=False)[metric].agg(["size", "sum", "mean"]).round(2)
    g["pct_zero"] = df.groupby(category, dropna=False)[metric].apply(lambda s: pct((s == 0).sum(), len(s)))
    g = g.sort_values("sum", ascending=False)
    print(g.to_string())
    out["by_category"] = json.loads(g.to_json(orient="index"))


def block_buckets(df, metric, bucket_col, out, n_bins=5):
    section(f"6. FAIXAS (BUCKETS) — {bucket_col} x {metric} médio")
    s = df[bucket_col]
    try:
        bins = pd.qcut(s, q=n_bins, duplicates="drop")
    except ValueError:
        bins = pd.cut(s, bins=n_bins)
    g = df.groupby(bins, observed=True)[metric].agg(["size", "mean"]).round(2)
    print(g.to_string())
    print("\nAtenção: a faixa com melhor média não é sempre a maior — vale checar")
    print("se o efeito é monotônico ou se há um 'ponto ideal' no meio da distribuição")
    print("(caso comum: conteúdo curto demais e longo demais performam pior que o meio-termo).")
    out["buckets"] = {"bucket_col": bucket_col, "table": json.loads(g.to_json(orient="index", default_handler=str))}


def block_waste(df, metric, driver_col, out, driver_percentile=90):
    section(f"7. DESPERDÍCIO / DESALINHAMENTO — {driver_col} alto sem retorno em {metric}")
    threshold = df[driver_col].quantile(driver_percentile / 100)
    waste = df[(df[metric] == 0) & (df[driver_col] >= threshold)]
    print(f"Limiar de '{driver_col} alto' (percentil {driver_percentile}): {threshold:.1f}")
    print(f"Linhas com {metric}=0 e {driver_col} >= limiar: {len(waste)}")
    if len(waste):
        print(f"Soma de '{driver_col}' nessas linhas: {waste[driver_col].sum():.0f}")
        print("\nEssas linhas recebem investimento/atenção desproporcional ao retorno.")
    out["waste"] = {"driver_col": driver_col, "threshold": float(threshold),
                     "n_rows": int(len(waste)), "driver_sum": float(waste[driver_col].sum()) if len(waste) else 0}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--sheet", default=None, help="Nome/índice da aba, se xlsx com múltiplas abas")
    ap.add_argument("--metric", help="Coluna numérica que representa o resultado de negócio (ex.: Clicks, Revenue, Conversions)")
    ap.add_argument("--category", help="Coluna categórica para quebrar a métrica (ex.: Segments, Região, Canal)")
    ap.add_argument("--bucket-col", help="Coluna numérica para dividir em faixas e comparar a métrica média (ex.: Word Count, Preço)")
    ap.add_argument("--bucket-bins", type=int, default=5, help="Número de faixas no bloco 6 (padrão: 5)")
    ap.add_argument("--driver-col", help="Coluna numérica de 'investimento/força' para checar desalinhamento com a métrica (ex.: Inlinks, Budget, Impressões)")
    ap.add_argument("--out", default=None, help="Caminho para salvar o resumo em JSON")
    args = ap.parse_args()

    df = load_table(args.file, args.sheet)
    out = {}

    block_structure(df, out)
    block_describe(df, out)

    if args.metric:
        if args.metric not in df.columns:
            sys.exit(f"Coluna --metric '{args.metric}' não existe. Colunas disponíveis: {list(df.columns)}")
        block_concentration(df, args.metric, out)
        block_correlation(df, args.metric, out)
        if args.category:
            block_category(df, args.metric, args.category, out)
        if args.bucket_col:
            block_buckets(df, args.metric, args.bucket_col, out, args.bucket_bins)
        if args.driver_col:
            block_waste(df, args.metric, args.driver_col, out)
    else:
        print("\n(Nenhum --metric informado — rodei só os blocos 1 e 2. Para o restante do")
        print(" checklist, rode de novo passando --metric com a coluna de resultado principal.)")

    if args.out:
        with open(args.out, "w") as f:
            json.dump(out, f, indent=2, default=str, ensure_ascii=False)
        print(f"\nResumo salvo em {args.out}")


if __name__ == "__main__":
    main()

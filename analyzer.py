"""Analisador de logs de API/integração.

Lê linhas de log no formato:
2026-12-23T10:15:00 IP=192.168.0.10 METHOD=POST PATH=/api/pedidos STATUS=500 MS=842

Agrupa erros por status, endpoint e IP e gera relatório em Markdown/JSON.
Projeto de portfólio/demonstração — dados de exemplo são fictícios.
"""
import argparse, json, re
from collections import Counter
from dataclasses import dataclass

PADRAO = re.compile(
    r"(?P<ts>\S+) IP=(?P<ip>\S+) METHOD=(?P<method>\S+) "
    r"PATH=(?P<path>\S+) STATUS=(?P<status>\d{3}) MS=(?P<ms>\d+)"
)

@dataclass
class Registro:
    ip: str; method: str; path: str; status: int; ms: int

def parse_linha(linha):
    """Retorna Registro ou None se a linha não seguir o formato."""
    m = PADRAO.search(linha.strip())
    if not m:
        return None
    d = m.groupdict()
    return Registro(d["ip"], d["method"], d["path"], int(d["status"]), int(d["ms"]))

def analisar(registros):
    """Calcula os agregados principais do relatório."""
    total = len(registros)
    erros = [r for r in registros if r.status >= 400]
    return {
        "total": total,
        "erros": len(erros),
        "taxa_erro_pct": round(100 * len(erros) / total, 2) if total else 0.0,
        "por_status": dict(Counter(str(r.status) for r in registros).most_common()),
        "erros_por_endpoint": dict(Counter(r.path for r in erros).most_common()),
        "erros_por_ip": dict(Counter(r.ip for r in erros).most_common()),
        "tempo_medio_ms": round(sum(r.ms for r in registros) / total, 1) if total else 0.0,
        "mais_lentos": [
            {"path": r.path, "status": r.status, "ms": r.ms}
            for r in sorted(registros, key=lambda r: r.ms, reverse=True)[:5]
        ],
    }

def relatorio_md(resumo):
    linhas = ["# Relatório de logs de integração", "",
              f"- Requisições: **{resumo['total']}**",
              f"- Erros (>=400): **{resumo['erros']}** ({resumo['taxa_erro_pct']}%)",
              f"- Tempo médio: **{resumo['tempo_medio_ms']} ms**", "",
              "## Erros por endpoint"]
    linhas += [f"- `{p}`: {n}" for p, n in resumo["erros_por_endpoint"].items()] or ["- Nenhum"]
    linhas += ["", "## Erros por IP de origem"]
    linhas += [f"- `{ip}`: {n}" for ip, n in resumo["erros_por_ip"].items()] or ["- Nenhum"]
    linhas += ["", "## Requisições mais lentas"]
    linhas += [f"- `{x['path']}` status {x['status']} — {x['ms']} ms" for x in resumo["mais_lentos"]]
    return "\n".join(linhas) + "\n"

def main():
    ap = argparse.ArgumentParser(description="Analisa logs de API/integração")
    ap.add_argument("arquivo", help="arquivo .log de entrada")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    args = ap.parse_args()
    with open(args.arquivo, encoding="utf-8") as f:
        registros = [r for r in (parse_linha(l) for l in f) if r]
    resumo = analisar(registros)
    print(json.dumps(resumo, ensure_ascii=False, indent=2) if args.json else relatorio_md(resumo))

if __name__ == "__main__":
    main()

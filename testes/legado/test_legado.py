#!/usr/bin/env python3
"""Teste de compatibilidade com arquivos salvos por versões antigas do Singular.

Uso:  python test_legado.py caminho/para/index.html [pasta_de_fixtures]

Para cada versão em fixtures/ confere:
  1) o estado salvo (getState) abre na versão atual com os mesmos traços, perícias, itens e totais;
  2) salvar e reabrir na versão atual não altera nada;
  3) o .gcs exportado pela versão antiga importa com os mesmos dados.
Requer: pip install playwright && playwright install chromium
"""
import json, sys, pathlib
from playwright.sync_api import sync_playwright
from comum import RESUMO_JS

AQUI = pathlib.Path(__file__).parent
CHAVES = {
    "tracos": lambda r: r["nome"],
    "pericias": lambda r: r["nome"] + "|" + r["espec"],
    "itens": lambda r: "|".join(r["celulas"]),
}
CAMPOS_BASE_DO_TRACO = {"base", "ppl", "nivel"}


def abrir(browser, html):
    pg = browser.new_page(viewport={"width": 390, "height": 900})
    pg.erros = []
    pg.on("pageerror", lambda e: pg.erros.append(str(e)[:200]))
    pg.goto(pathlib.Path(html).resolve().as_uri(), wait_until="load")
    pg.wait_for_timeout(7000)
    return pg


def diferencas(esperado, obtido, ignorar_base=False):
    """Compara só as seções presentes em `esperado` (fixtures antigas podem ter só os traços)."""
    dif = []
    for secao, chave in CHAVES.items():
        if secao not in esperado:
            continue
        por_chave = {chave(r): r for r in obtido[secao]}
        for e in esperado[secao]:
            o = por_chave.get(chave(e))
            if o is None:
                dif.append(f"{secao}: falta {chave(e)!r}")
                continue
            for campo, valor in e.items():
                if ignorar_base and secao == "tracos" and campo in CAMPOS_BASE_DO_TRACO:
                    continue
                if valor != o[campo]:
                    dif.append(f"{secao}: {chave(e)!r} {campo} era {valor!r} e agora é {o[campo]!r}")
        esperadas = {chave(e) for e in esperado[secao]}
        dif += [f"{secao}: inesperado {c!r}" for c in por_chave.keys() - esperadas]
    for campo, valor in esperado.get("totais", {}).items():
        if valor != obtido["totais"][campo]:
            dif.append(f"totais: {campo} era {valor!r} e agora é {obtido['totais'][campo]!r}")
    return dif


def aplicar_estado(pg, estado):
    pg.evaluate("(s)=>applyState(JSON.parse(s))", estado)
    pg.wait_for_timeout(800)


def ler_esperado(arq):
    dados = json.loads(arq.read_text(encoding="utf-8"))
    return {"tracos": dados} if isinstance(dados, list) else dados


def main(html, pasta=None):
    fixtures = pathlib.Path(pasta) if pasta else AQUI / "fixtures"
    falhas = 0
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--allow-file-access-from-files"])
        for arq in sorted(fixtures.glob("*.esperado.json")):
            versao = arq.name.replace(".esperado.json", "")
            esperado = ler_esperado(arq)
            relatorio, erros = [], []

            pg = abrir(browser, html)
            aplicar_estado(pg, (fixtures / f"{versao}.state.json").read_text(encoding="utf-8"))
            relatorio.append(("abrir estado salvo", diferencas(esperado, pg.evaluate(RESUMO_JS))))
            novo = pg.evaluate("JSON.stringify(getState())")
            erros += pg.erros
            pg.close()

            pg = abrir(browser, html)
            aplicar_estado(pg, novo)
            relatorio.append(("salvar e reabrir", diferencas(esperado, pg.evaluate(RESUMO_JS))))
            erros += pg.erros
            pg.close()

            gcs = fixtures / f"{versao}.gcs.json"
            if gcs.exists() and gcs.read_text(encoding="utf-8").strip():
                pg = abrir(browser, html)
                pg.evaluate("(t)=>{document.getElementById('import-textarea').value=t;importFromText()}", gcs.read_text(encoding="utf-8"))
                pg.wait_for_timeout(500)
                pg.evaluate("document.getElementById('reset-modal-confirm-btn').click()")
                pg.wait_for_timeout(2500)
                relatorio.append(("importar .gcs", diferencas(esperado, pg.evaluate(RESUMO_JS), ignorar_base=True)))
                erros += pg.erros
                pg.close()

            for etapa, dif in relatorio:
                print(("OK  " if not dif else "ERRO"), f"{versao:8}", etapa)
                for d in dif:
                    print("      -", d)
                falhas += bool(dif)
            if erros:
                print("ERRO", f"{versao:8}", "erros de script:", erros[:2])
                falhas += 1
        browser.close()
    print("\nTudo certo." if not falhas else f"\n{falhas} falha(s).")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "../../index.html", sys.argv[2] if len(sys.argv) > 2 else None))

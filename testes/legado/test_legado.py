#!/usr/bin/env python3
"""Teste de compatibilidade com arquivos salvos por versões antigas do Singular.

Uso:  python test_legado.py caminho/para/index.html [pasta_de_fixtures]

Para cada versão em fixtures/ confere:
  1) o estado salvo (getState) abre na versão atual com os mesmos traços, pontos e modificadores;
  2) salvar e reabrir na versão atual não altera nada;
  3) o .gcs exportado pela versão antiga importa com os mesmos nomes, pontos e modificadores.
Requer: pip install playwright && playwright install chromium
"""
import json, sys, pathlib
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).parent
RESUMO_JS = """()=>{const rows=[...document.querySelectorAll('.item-list-row[data-hab="1"]')].map(r=>({nome:(r.querySelector('span[contenteditable]')||r).textContent.trim(),pts:r.querySelector('.pts-input')?.value??'',base:r.dataset.habBasePts??'',ppl:r.dataset.habPpl??'',nivel:r.dataset.habLvl??'',mods:(()=>{try{return JSON.parse(r.dataset.habMods||'[]').map(m=>[m.name,m.pct??m.value??m.factor??0])}catch(e){return 'invalido'}})()}));rows.sort((a,b)=>a.nome.localeCompare(b.nome));return rows}"""


def abrir(browser, html):
    pg = browser.new_page(viewport={"width": 390, "height": 900})
    pg.erros = []
    pg.on("pageerror", lambda e: pg.erros.append(str(e)[:200]))
    pg.goto(pathlib.Path(html).resolve().as_uri(), wait_until="load")
    pg.wait_for_timeout(7000)
    return pg


def diferencas(esperado, obtido, comparar_base=True):
    campos = ["nome", "pts", "mods"] + (["base", "ppl", "nivel"] if comparar_base else [])
    por_nome = {r["nome"]: r for r in obtido}
    dif = []
    for e in esperado:
        o = por_nome.get(e["nome"])
        if o is None:
            dif.append(f"falta o traço {e['nome']!r}")
            continue
        dif += [f"{e['nome']}: {c} era {e[c]!r} e agora é {o[c]!r}" for c in campos if e[c] != o[c]]
    dif += [f"traço inesperado {n!r}" for n in por_nome.keys() - {e["nome"] for e in esperado}]
    return dif


def aplicar_estado(pg, estado):
    pg.evaluate("(s)=>applyState(JSON.parse(s))", estado)
    pg.wait_for_timeout(800)


def main(html, pasta=None):
    global FIXTURES
    FIXTURES = pathlib.Path(pasta) if pasta else AQUI / "fixtures"
    falhas = 0
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--allow-file-access-from-files"])
        for arq in sorted(FIXTURES.glob("*.esperado.json")):
            versao = arq.name.replace(".esperado.json", "")
            esperado = json.loads(arq.read_text(encoding="utf-8"))
            relatorio, erros = [], []

            pg = abrir(browser, html)
            aplicar_estado(pg, (FIXTURES / f"{versao}.state.json").read_text(encoding="utf-8"))
            relatorio.append(("abrir estado salvo", diferencas(esperado, pg.evaluate(RESUMO_JS))))
            novo = pg.evaluate("JSON.stringify(getState())")
            erros += pg.erros
            pg.close()

            pg = abrir(browser, html)
            aplicar_estado(pg, novo)
            relatorio.append(("salvar e reabrir", diferencas(esperado, pg.evaluate(RESUMO_JS))))
            erros += pg.erros
            pg.close()

            gcs = FIXTURES / f"{versao}.gcs.json"
            if gcs.exists() and gcs.read_text(encoding="utf-8").strip():
                pg = abrir(browser, html)
                pg.evaluate("(t)=>{document.getElementById('import-textarea').value=t;importFromText()}", gcs.read_text(encoding="utf-8"))
                pg.wait_for_timeout(500)
                pg.evaluate("document.getElementById('reset-modal-confirm-btn').click()")
                pg.wait_for_timeout(2500)
                relatorio.append(("importar .gcs", diferencas(esperado, pg.evaluate(RESUMO_JS), comparar_base=False)))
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

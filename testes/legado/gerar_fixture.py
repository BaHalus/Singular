#!/usr/bin/env python3
"""Gera a fixture de uma versão do Singular (rode UMA vez com o index.html de cada versão publicada).

Uso:  python gerar_fixture.py caminho/para/index.html [pasta_de_saida]
Cria <versão>.state.json, .gcs.json e .esperado.json com a ficha de teste padrão (traços, perícias e equipamento).
"""
import json, sys, pathlib
from playwright.sync_api import sync_playwright
from comum import CONSTRUIR_JS, RESUMO_JS

AQUI = pathlib.Path(__file__).parent


def main(html, saida=None):
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = browser.new_page(viewport={"width": 390, "height": 900})
        pg.goto(pathlib.Path(html).resolve().as_uri(), wait_until="load")
        pg.wait_for_timeout(7000)
        versao = pg.evaluate("window.APP_VERSION") or pathlib.Path(html).stem
        pg.evaluate(CONSTRUIR_JS)
        pg.wait_for_timeout(800)
        pasta = pathlib.Path(saida) if saida else AQUI / "fixtures"
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f"{versao}.esperado.json").write_text(json.dumps(pg.evaluate(RESUMO_JS), ensure_ascii=False, indent=1), encoding="utf-8")
        (pasta / f"{versao}.state.json").write_text(pg.evaluate("JSON.stringify(getState())"), encoding="utf-8")
        (pasta / f"{versao}.gcs.json").write_text(pg.evaluate("typeof _gcsBuildCharacter==='function'?JSON.stringify(_gcsBuildCharacter()):''"), encoding="utf-8")
        print("fixture gerada para a versão", versao)
        browser.close()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)

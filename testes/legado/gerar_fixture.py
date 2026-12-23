#!/usr/bin/env python3
"""Gera a fixture de uma versão do Singular (rode UMA vez com o index.html de cada versão publicada).

Uso:  python gerar_fixture.py caminho/para/index.html [pasta_de_saida]
Cria fixtures/<versão>.state.json, .gcs.json e .esperado.json com a ficha de teste padrão.
"""
import json, sys, pathlib
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).parent
RESUMO_JS = """()=>{const rows=[...document.querySelectorAll('.item-list-row[data-hab="1"]')].map(r=>({nome:(r.querySelector('span[contenteditable]')||r).textContent.trim(),pts:r.querySelector('.pts-input')?.value??'',base:r.dataset.habBasePts??'',ppl:r.dataset.habPpl??'',nivel:r.dataset.habLvl??'',mods:(()=>{try{return JSON.parse(r.dataset.habMods||'[]').map(m=>[m.name,m.pct??m.value??m.factor??0])}catch(e){return 'invalido'}})()}));rows.sort((a,b)=>a.nome.localeCompare(b.nome));return rows}"""
CONSTRUIR_JS = """()=>{
 const add=(nome,base,pts,ppl,nivel,mods)=>{openHabModal();habSelectBase(base,pts,ppl);document.getElementById('hab-name').value=nome;
  if(nivel){const l=document.getElementById('hab-base-lvl');if(l)l.value=nivel}
  mods.forEach(([n,p])=>{habAddCustomMod();const ds=document.querySelectorAll('#hab-mod-list > div');const d=ds[ds.length-1];d.querySelector('.mod-name').value=n;const i=[...d.querySelectorAll('input')].find(i=>!i.classList.contains('mod-name'));i.value=p;i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}))});
  habConfirm()};
 setMainTab('tracos');
 add('Legado Fraqueza','Fraqueza',-10,0,0,[['Variável',-40]]);
 add('Legado Cone','Ataque Inato',10,0,0,[['Cone',100]]);
 add('Legado Acesso','Visão no Escuro',25,0,0,[['Acesso, Somente à noite',-20]]);
 add('Legado Nivel','Ataque Inato',0,5,3,[['Acurado',15],['Impreciso',-10]]);
 add('Legado Ambidestria','Ambidestria',5,0,0,[['Efeito Colateral',50]]);
}"""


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

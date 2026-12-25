"""Ficha de teste padrão e leitura do resumo da ficha, compartilhados por gerar_fixture.py e test_legado.py."""

RESUMO_JS = """()=>{
 const txt=e=>((e&&(e.innerText??e.textContent))||'').trim();
 const ordenar=(l,f)=>l.sort((a,b)=>f(a).localeCompare(f(b)));
 const tracos=[...document.querySelectorAll('.item-list-row[data-hab="1"]')].map(r=>({nome:txt(r.querySelector('span[contenteditable]')||r),pts:r.querySelector('.pts-input')?.value??'',base:r.dataset.habBasePts??'',ppl:r.dataset.habPpl??'',nivel:r.dataset.habLvl??'',mods:(()=>{try{return JSON.parse(r.dataset.habMods||'[]').map(m=>[m.name,m.pct??m.value??m.factor??0])}catch(e){return 'invalido'}})()}));
 const pericias=[...document.querySelectorAll('.item-list-row[data-type="skill"]')].map(r=>({nome:txt(r.querySelector('span[contenteditable]')),espec:r.querySelector('.skill-spec')?.value??'',atributo:r.dataset.attr??'',dif:r.dataset.diff??'',pts:r.querySelector('.pts-input')?.value??'',nh:(/NH:\\s*(-?\\d+)/.exec(txt(r))||[])[1]??''}));
 const itens=[...document.querySelectorAll('#inv-list tr')].filter(tr=>tr.querySelector('.input-qty')&&tr.children.length>3).map(tr=>({celulas:[...tr.children].map(txt).filter(t=>t&&!/^[●⚙⤵]+$/.test(t)),qtd:tr.querySelector('.input-qty').value}));
 const val=id=>txt(document.getElementById(id));
 return {tracos:ordenar(tracos,r=>r.nome),pericias:ordenar(pericias,r=>r.nome+r.espec),itens:ordenar(itens,r=>r.celulas.join('|')),totais:{peso:val('total-weight'),dinheiro:val('total-cash'),pontos:val('sum-total')}};
}"""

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
 [{n:'Legado Espada',d:'dx/a',p:4,s:''},{n:'Legado Furtividade',d:'dx/a',p:2,s:''},{n:'Legado Pesquisa',d:'iq/h',p:8,s:''},{n:'Legado Armas de Fogo',d:'dx/e',p:1,s:'Pistola'}].forEach(_gcsAddSkillRow);
 _gcsAddInvRow({n:'Legado Espada Larga',w:3,v:500,qty:1});
 _gcsAddInvRow({n:'Legado Flecha',w:0.1,v:2,qty:20});
 _gcsAddInvRow({n:'Legado Mochila',w:3,v:60,qty:1,kids:[{n:'Legado Corda',w:2,v:10,qty:2}]});
 updateAll();
}"""

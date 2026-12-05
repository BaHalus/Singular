# SINGULAR v0.13.1 — kit modular consolidado

## Como usar

1. Abra `b-Singular-basico_v0.13.1.html`.
2. Importe a biblioteca: no painel de bibliotecas, escolha `gcs_trad_2026-11-27__.zip` e toque em **Incorporar**. O básico não traz mais a biblioteca embutida.
3. No painel de importação do módulo avançado, selecione `a-Singular-modulo_avancado_v0.13.1.html`.

O arquivo completo (`c-Singular-v2_v0.13.1.html`) já traz os sistemas avançados e a biblioteca embutidos. Ele não precisa de importação.

**Onde abrir**: abra o arquivo no navegador do celular (Brave ou Chrome). O visualizador de arquivos do app Claude bloqueia o armazenamento do navegador: o arquivo abre e funciona, mas as fichas **não ficam salvas** ao fechar. (Visto no seu print; simulei esse bloqueio nos testes, mas não abri o arquivo dentro do próprio app Claude.)

## Padrão de nomes dos arquivos

| Prefixo | O que é |
|---|---|
| `a-` | módulo **avançado** |
| `b-` | versão **básica** |
| `c-` | versão **completa** (tudo em um arquivo só) |
| `z-` | pacote **zip** |

---

## Conteúdo deste ZIP — v0.13.1

- `a-Singular-modulo_avancado_v0.13.1.html`: módulo avançado importável.
- `b-Singular-basico_v0.13.1.html`: básico **sem** a biblioteca (importe o ZIP da biblioteca). Mantém só o que não está nela: 33 perícias com especialização (Conhecimento do Terreno, Biologia, Culinária e outras), 80 equipamentos (incl. os por ST), a limitação Elétrico, a vantagem Ataques Naturais, 5 ampliações (Alcance Ampliado x10/x20/x50/x100 e Acesso), raças, metacaracterísticas e o corpo Humanoide.
- `c-Singular-v2_v0.13.1.html`: completo consolidado (básico com o módulo avançado incorporado e a biblioteca embutida e atualizada).
- `LEIA-ME_modularizacao_v0.13.1.md`: este documento consolidado.

O ZIP é `z-Singular-v2_v0.13.1.zip`. A biblioteca é entregue à parte: `gcs_trad_2026-11-27__.zip`, com o relatório `Relatorio_traducao_biblioteca_2026-11-27.md`. Os prefixos a-, b-, c- e z- são mantidos; todos os arquivos deste kit levam a versão no nome.

---

## Atualização — v0.13.1: teclado só abre quando você toca num campo de texto

- O teclado do celular às vezes abria sozinho (ao abrir um modal, ao escolher um item de lista, ao criar uma linha nova), atrapalhando a busca de mais opções. Agora o programa não consegue mais forçar o foco em campo de texto (texto, número, busca, área de texto, células editáveis).
- O teclado abre quando **você** toca no próprio campo (ou no rótulo dele). Botões, caixas de marcar e listas continuam normais.
- Efeito colateral esperado: onde antes o programa já abria o teclado depois de um toque em botão ("novo", "editar"…), agora é preciso tocar no campo.
- Vale para todo o app, inclusive o módulo avançado importado. Só `b-` e `c-` mudam de código; o `a-` só sobe a versão.
- Testado em simulação (foco por código bloqueado; foco por toque no campo liberado; escolher item de lista não foca campo). Não testado em celular real.

## Atualização — v0.13.0: memória de filtros e ordenação

- Cada menu lembra os últimos filtros e a ordenação ao ser aberto de novo (guardado no aparelho).
- **Seletores (＋ adicionar):** memória separada por seletor: tipo, categoria, atributo, deus, suplemento e ordenação. O texto da busca não é lembrado.
- **Outros menus:** ordenação das orações aprendidas, coleção de HAB, construtor de HAB, escola da Feitiçaria, grupo no Psiquismo e Poderes, escola no seletor ritualístico.
- Categoria lembrada que não existe mais volta para "todas".

## Atualização — v0.12.0: Modulares/Psiquismo no completo, aptidão automática, seleção múltipla, aviso de ataque e custos de arcos

- **Habilidades Modulares e Psiquismo não adicionavam nada (completo):** no `c-` os módulos carregavam antes da função que redesenha a tela; agora se religam ao fim do carregamento (vale também para Poderes, Feitiçaria e Favorecimento Divino).
- **Feitiçaria, aptidão automática:** criada (nível 1) ou aumentada até comportar a mágica mais cara; nunca diminui sozinha.
- **Selecionar vários sem fechar:** caixa "Manter aberto (selecionar vários)" nos seletores; o que já está na ficha aparece em verde com ✓.
- **Ataque adicionado direto:** aviso de que não adiciona a vantagem/equipamento relacionado.
- **Arcos e bestas com ST:** custo igual ao da versão sem ST (sem ela, vale o menor preço). Só com a biblioteca.

## Atualização — v0.11.11: módulo avançado aparece mesmo com o armazenamento bloqueado

- **Causa do módulo avançado não aparecer no completo, no seu print**: o carregador lia o `localStorage` na primeira linha, dentro de um `try`. No visualizador do app Claude o armazenamento é bloqueado e a leitura dá erro; o erro era engolido e **nada do módulo era ligado**.
- **Correção**: a leitura agora é protegida e o módulo embutido não depende do armazenamento. Sem armazenamento, o "ligar as abas de poderes uma vez" conta como primeira vez em toda abertura.
- **Testado** bloqueando `localStorage`, `sessionStorage` e `indexedDB` no navegador de teste: o `c-` mostra as 6 subabas de Traços (Vantagens, Poderes, Hab. Modulares, Feitiçaria, Fav. Divino, Psiquismo), o módulo fica ativo, a biblioteca carrega (981 perícias) e não há erros. Antes da correção: nenhuma subaba e módulo inativo.
- Título, identificação na barra e metadado `app-version` atualizados para **0.11.11**.

---

## Atualização — v0.11.10: leitura de peso/preço memorizada e status da biblioteca sem remontar

- A leitura de texto para número usada no peso e no preço dos equipamentos (`_invNumber`) passou a guardar resultados; o laço do `updateAll` lê `textContent` em vez de `innerText`; o status da biblioteca usa os totais já montados.
- **Conferido**: as 31 tabelas internas da biblioteca ficaram idênticas e os 31 elementos marcados como negativos (vermelhos) são os mesmos. **Ganho medido: pequeno** (0 a 3%); a esperança de que o `innerText` fosse o grande vilão não se confirmou.

---

## Atualização — v0.11.9: abas avançadas sobre fichas salvas por versões antigas

- A ficha restaurada (autosave ou carregada) traz o HTML das seções sem os painéis avançados. Agora, com o módulo ativo, a restauração recria as seções de Poderes, Feitiçaria e Fav. Divino, marca as subabas e redesenha a barra.
- As abas de poderes são ligadas **uma única vez por aparelho** (marcador `singular-tracos-init-v1`); depois vale o que você escolher ligar ou desligar.
- Testado: abrir a v0.11.9 sobre uma ficha salva pela v0.11.7 passa de 3 para 6 subabas; com o processador simulado 6 e 12 vezes mais lento também aparecem.

---

## Atualização — v0.11.8: módulo avançado no arquivo completo

- **Causa**: no `c-` o módulo já vem dentro do arquivo (6 scripts com id terminado em `-mod`), mas o carregador só agia quando havia um módulo importado guardado no navegador. Sem isso o app **não marcava o módulo como ativo** e a limpeza da partida (`_purgeCascasAvancadas`) apagava os painéis avançados. Isso já acontecia no `c-` da v0.9.2.
- **Correção**: o carregador reconhece os scripts embutidos, marca o módulo como ativo e liga as subabas. Se alguém importar o módulo dentro do `c-`, ele **não é injetado de novo** (evita duplicar). O painel do módulo passa a dizer "Módulo incorporado neste arquivo — ativo".
- **Conferido**: o `c-` ficou com os mesmos elementos que o `b-` com o módulo importado (523 ids, mesmas subabas, nenhum faltando). O `b-` sem módulo continua sem painéis avançados.

---

## Atualização — v0.11.7: formatador de números reaproveitado e cache de leitura da biblioteca

- Os formatadores de número `toLocaleString('pt-BR', …)` eram criados cerca de 2.300 vezes por abertura (peso e preço dos equipamentos); agora um só é reaproveitado, com resultado idêntico.
- O resultado de `rawRows` (leitura das linhas da biblioteca) é guardado enquanto os conjuntos da biblioteca não mudam.
- **Conferido**: tabelas da biblioteca idênticas, persistência da biblioteca incorporada e da biblioteca própria (⭐) após recarregar. **Ganho medido**: 3 a 12%.
- Uma tentativa de pular a segunda montagem da biblioteca no `onload` foi **desfeita**: deixava a biblioteca vazia no `c-`.

---

## Atualização — v0.11.6: sem regravar a biblioteca a cada abertura

- Ao abrir, o app marcava a biblioteca como "alterada" e regravava os 4 MB no armazenamento do aparelho, mesmo sem mudança. Agora só regrava quando você importa, incorpora ou remove uma biblioteca.
- A chave de identidade do conjunto da biblioteca (um texto de ~4 MB) só é montada quando já existe outro conjunto para comparar.
- **Conferido**: conteúdo idêntico; incorporar o ZIP, editar a ficha e recarregar duas vezes mantém a biblioteca (981 perícias, 877 magias). **Ganho medido**: 21 a 25%.

---

## Atualização — v0.11.5: abertura mais rápida (remoção de duplicatas da biblioteca)

- A remoção de linhas duplicadas da biblioteca montava e ordenava o JSON de cada linha (21.640 vezes no `c-`, 38.203 no `b-` com biblioteca). Agora agrupa por id e nome e só compara o JSON inteiro nas colisões.
- **Conferido**: conteúdo idêntico. **Ganho medido**: 18%.

### Resultado das otimizações de abertura (v0.11.4 → v0.11.11)

Medição no navegador de teste, mediana de 3 aberturas; "celular" = processador 4 vezes mais lento:

| Cenário | v0.11.4 | v0.11.11 | Redução |
|---|---|---|---|
| `c-`, computador | 1,77 s | 0,94 s | 47% |
| `c-`, celular simulado | 6,07 s | 3,65 s | 40% |
| `b-` com biblioteca, computador | 1,56 s | 0,78 s | 50% |
| `b-` com biblioteca, celular simulado | 5,60 s | 3,59 s | 36% |

O que sobra é, em grande parte, ler e compilar o arquivo (7 MB no `c-`, com 4 MB de biblioteca). Uma opção ainda não feita: tirar do `c-` as cópias antigas (em UUID) que o app não mostra, cerca de 16% do embutido. Não foi testado em celular real nem dentro do app Claude.

---

## Atualização — v0.11.4: traduções aprovadas, conferidas com o livro oficial

Com o guia de traduções e os livros em inglês e em português, apliquei as sugestões que ficaram pendentes na v0.11.3, **corrigindo-as pelo texto oficial** onde ele diverge.

- **Biblioteca (`gcs_trad_2026-11-27__.zip`)**: 311 correções em 9 arquivos (a v0.11.3 tinha 89); os outros ficaram idênticos. O **Relatório** (`Relatorio_traducao_biblioteca_2026-11-27.md`) mostra a fonte de cada uma: Livro (com a página), Já usado na biblioteca ou Sugestão aprovada.
- **Onde o livro corrigiu minhas sugestões**: "Never freeze" → "Nunca fica paralisado"; riqueza → "Recursos iniciais: 20 vezes a média" e equivalentes; Sangue Frio → "Abaixo de 18 °C" e "Abaixo de 10 °C" (o livro usa °C); "Quarter body ST" → "1/4 da ST do corpo"; Resistente → "Danos ao Metabolismo", "Venenos, Enjoos", "Doenças, Venenos Ingeridos" e a lista oficial dos raros; Cura → "Qualquer Coisa Viva" e "Qualquer Coisa Animada"; tempos → "1 seg", "10 seg" e "1 hora; Resistível"; pressão → "pressão nativa".
- **Mantidos como estão**: Sollerets e Connoisseur (sem tradução no livro oficial), os níveis de idioma (o app lê as notas em inglês), os campos `usage` e `usage_notes` das armas, a tag `Condition` e as palavras iguais em português.
- **Completo (`c-`)**: biblioteca embutida atualizada a partir desse ZIP. O `b-` e o `a-` só trocam a versão.
- **Em aberto**: 123 bônus apontam para 74 perícias de Imbuements (Power-Ups 1) que não existem na biblioteca.
- Título, identificação na barra e metadado `app-version` atualizados para **0.11.4**.

### Verificações desta entrega

- `c-` e `b-` com o ZIP novo incorporado têm as mesmas contagens em todos os domínios (perícias 981, ampliações 211, limitações 288, modificadores de equipamento 7, magias 877, vantagens 1077, equipamentos 552). Os dois abrem sem erros e mostram 0.11.4.
- "Connoisseur" e "Sollerets" continuam no original no `c-`; as notas das entradas Idioma continuam `None`, `Broken`, `Accented`, `Native`.
- Fluxos de pré-requisito repetidos no `c-`: Engenharia (Civil e Temporal), Cirurgia, Chute para Trás, Desarmar e a mágica Bola de Fogo. `a-` importado no `b-`: "Módulo presente — ativo nesta página".
- Conferência feita só nas notas e nos termos que têm trecho correspondente nos livros; as demais seguem a sugestão aprovada. Não testado: celular real, impressão e abrir o ZIP novo no GCS oficial.

---

## Atualização — v0.11.3: tradução da biblioteca refeita (só o que tinha fonte)

A v0.11.2 traduzia de cabeça termos que têm tradução oficial e quebrava o reconhecimento dos níveis de idioma. A v0.11.3 desfez isso.

- **Regra**: só entra o que a própria biblioteca já usa para a mesma frase, ou o que é erro comprovado de referência. O que não tinha fonte ficou como estava e foi para uma lista de pendentes (aplicada na v0.11.4).
- **Biblioteca (`gcs_trad_2026-11-26b__.zip`)**: 89 correções em 8 arquivos (a v0.11.2 tinha 378). Referências (43), como Advinhação → Adivinhação, pubic speaking → Oratória, Innate Attack → Ataque Inato, Force Sword → Espada de Energia, Manejo de Navios → Manejo de Barcos e as especializações de pré-requisito (applied, air, sea, space, hyperspace); textos (45) e 1 rótulo (Shields → Escudo), só de frases que a biblioteca já traduzia em outras entradas.
- **Desfeito**: Connoisseur, Piledriver, Wet Willy, Sollerets, os níveis de idioma (None, Broken, Accented, Native), os tipos de dano nos bônus de RD, os textos dentro de scripts e todos os campos `usage` e `usage_notes` das armas (o motor compara esses nomes com a biblioteca e o app traduz só na exibição).
- **Completo (`c-`)**: biblioteca embutida atualizada. `b-` e `a-` só trocaram a versão.

---

## Atualização — v0.11.2: primeira rodada de tradução da biblioteca (substituída)

- Biblioteca `gcs_trad_2026-11-26__.zip`: 378 correções em 10 arquivos, com tradução minha para textos sem fonte. Essa rodada traduziu as notas dos níveis de idioma (que o app lê em inglês) e outros termos que têm tradução oficial. **Foi corrigida na v0.11.3 e refeita com o livro na v0.11.4.**

---

## Atualização — v0.11.1: pré-requisitos automáticos de perícias e técnicas, e perícia mãe das técnicas

A v0.11.0 foi entregue sem LEIA-ME e sem estas duas correções (pré-requisitos por especialização e lista sem repetição); a v0.11.1 a substituiu.

**Pré-requisitos automáticos de perícias e técnicas** (mesmas regras das mágicas)
- Ao escolher uma perícia ou técnica na biblioteca, o app acrescenta o que falta dos pré-requisitos: **perícias e vantagens ausentes entram com 1 ponto** (vantagem entra no nível mínimo pedido). Exemplos testados: Engenharia (Civil) traz Matemática (Aplicada); Arqueiro Zen traz Meditação, Arco e a vantagem Treinado por um Mestre.
- Grupos "um dos" e variantes (especializações) com mais de uma opção abrem um **pop-up de escolha**, com busca quando a lista é longa. O pop-up tem Adicionar, **Ignorar** (pula só esse requisito) e **Cancelar tudo** (não adiciona nada).
- **Nunca altera** atributos nem o que já está na ficha (nem o NH de perícia). Requisitos que não dá para resolver adicionando algo, como NH mínimo ou "começa com" (ex.: Mestre de Armas), continuam só como aviso ⚠.
- Um único **Desfazer (↩)** desfaz tudo o que foi adicionado. Um aviso mostra o que entrou.
- **Liga/desliga**: a mesma caixa "Adicionar pré-requisitos automaticamente" das mágicas, que agora também aparece no seletor de perícias. Fica lembrada no aparelho (padrão: ligada). Com ela desligada, perícias comuns não adicionam nada.
- Os pré-requisitos vêm do **próprio item escolhido**, não do primeiro de mesmo nome. Exemplo: Engenharia (Temporal) pede também Física; Engenharia (Civil) não. Quando o requisito exige uma especialização ("Matemática: Aplicada"), a lista já vem filtrada. Estão tratadas as grafias em inglês que a biblioteca ainda tinha (applied, air, sea, space, hyperspace).

**Perícia mãe das técnicas** (Artes Marciais)
- Padrão com **espaço em branco**, como "@Perícia de Combate Corpo a Corpo@" (45 técnicas de Artes Marciais): se **uma** perícia da ficha serve, ela vira a mãe sozinha; se **mais de uma**, abre pop-up; se **nenhuma** e a opção estiver ligada, o pop-up lista as perícias da biblioteca, e a escolhida entra com 1 ponto. Nos casos "Desarmado ou…", as desarmadas (Boxe, Briga, Caratê, Judô…) vêm primeiro.
- Padrão com perícia definida (ex.: Caratê em Chute para Trás) que falta na ficha: com a opção ligada, ela é adicionada com 1 ponto e vira a mãe.
- Técnicas baseadas em atributo (ST, DX, Esquiva) não passam por esse fluxo.
- "@Perícia@" (19 técnicas) aceita qualquer perícia da ficha; nesse caso não há lista da biblioteca.
- As categorias vêm das tags da própria biblioteca (Combate, Combate Corpo a Corpo, Combate à Distância). Para "só desarmado" uso uma lista de nomes (Briga, Boxe, Caratê, Judô, Sumô, Luta Livre, Luta Greco-Romana). Como é heurística, o pop-up sempre deixa você escolher.
- O aviso ⚠ de pré-requisito que o espaço em branco gerava (impossível de cumprir literalmente) some quando a técnica já tem perícia mãe.

**Fora do escopo**: os pré-requisitos das **vantagens** (adicionar uma vantagem não adiciona o que ela exige) e dos pacotes/HAB.

---

## Atualização — v0.10.4: nome "Disparos Rápidos" confirmado

- **"Disparos Rápidos" é a tradução oficial** do *Very Rapid Fire* (Power-Ups 4), conforme o texto em português do livro. O nome fica como está na biblioteca.
- O texto oficial confirma a regra: segue as regras de *Fogo Contínuo*, mas com **dois** disparos adicionais por ponto de margem de sucesso; contra alvos imóveis próximos, qualquer sucesso acerta todos os disparos; só pode atacar **um** alvo; custa **+10%** a mais que o Fogo Contínuo; incompatível com Recuo Adicional.

---

## Atualização — v0.10.3: ids do Rapid Fire corrigidos e cópias antigas removidas do completo

- **Rapid Fire duplicado (investigado nos arquivos originais do GCS no GitHub)**: o Basic Set tem *Rapid Fire* (8 níveis de RoF, +40% a +300%); o Power-Ups 4 (p. 21) tem *Very Rapid Fire* (os mesmos 8 níveis, cada um **+10 pontos percentuais** acima). No ZIP, as 8 "Fogo Contínuo" (Basic Set) estavam com os **ids do Very Rapid Fire**, e o app guardava só uma das duas.
- **Correção**: "Fogo Contínuo" (MB) recebeu os ids originais do Rapid Fire do Basic Set; "Disparos Rápidos" (PU4) voltou aos ids originais.
- **Biblioteca (`gcs_trad_2026-11-24c__.zip`)**: em relação ao ZIP original de 23/11, só dois arquivos diferem: `MB-Equipamentos-v5.eqp` (GdB → GeB) e `MB-Ampliacoes-v5.adm` (os 8 ids do Fogo Contínuo).
- **Completo (`c-`)**: removidos 7 itens antigos que o ZIP já traz em outra forma: 3 ampliações (Efeito Incômodo, Pacto, Desvantagem Temporária) e o container antigo "Qualidade da Arma".
- **Resultado**: `b-` + biblioteca incorporada e `c-` com as mesmas contagens em todos os domínios.

---

## Atualização — v0.10.2: magias sem cópia antiga e básico completo

- **Completo (`c-`)**: removidas as 877 cópias antigas das magias (as do formato base do GCS, com id em UUID). Ficam as 877 da biblioteca traduzida.
- **Básico (`b-`)**: 33 perícias com especialização que existem na base antiga e não estão na biblioteca mais recente passaram a ficar embutidas.
- Na biblioteca, as 8 ampliações "Disparos Rápidos" (Power-Ups 4) que repetiam ids das "Fogo Contínuo" receberam ids novos (corrigido de forma definitiva na v0.10.3).

---

## Atualização — v0.10.1: aviso de biblioteca ausente no básico

- O `b-` da v0.10.0 carrega alguns itens extras embutidos, então o app entendia que havia biblioteca e não mostrava o aviso de "Biblioteca não encontrada". Agora, se não houver nenhuma perícia nem magia, o aviso aparece e o status diz "Sem biblioteca GCS" até você importar o ZIP e tocar em **Incorporar**. Depois de **Incorporar**, o status se atualiza na hora.

---

## Atualização — v0.10.0: biblioteca atualizada, básico sem biblioteca e limitações sem custo

- **Biblioteca**: corrigida a grafia antiga `GdB` para `GeB` em 47 armas do `MB-Equipamentos-v5.eqp`.
- **Completo (`c-`)**: biblioteca embutida atualizada a partir do ZIP, incluindo as Artes Marciais (193 perícias e 50 vantagens). Permaneceram os 80 equipamentos que não estão na biblioteca nova (por ST), a limitação Elétrico e a vantagem Ataques Naturais. 12 vantagens antigas (versões anteriores das que o ZIP traz com outro nome e os mesmos pontos) saíram do embutido.
- **Básico (`b-`)**: deixa de trazer a biblioteca. Importe o ZIP da biblioteca e toque em **Incorporar**.
- **Correção de classificação**: modificador sem custo definido (Pacto, Glamour, Efeito Incômodo, Duração Máxima, Gatilho Incontrolável, Grupo de Concedentes e as duas Limitações de Instrumentos - Frágil) ia sempre para Ampliações. Agora segue o tipo do arquivo. Vale na importação de .adm e no embutido.

---

## Atualização e segurança dos dados

Extraia os arquivos antes de abrir o básico. Para ativar o avançado, use
Importar / Exportar → Importar módulo avançado (.html) e selecione o arquivo `a-`.
O módulo fica armazenado no navegador; em outro navegador ou após limpar os dados,
pode ser necessário importá-lo novamente. O módulo não é uma ficha independente.

Antes de trocar arquivos, limpar o navegador ou remover o módulo, exporte os
personagens em JSON como backup. O kit não incorpora o personagem Tubarão-Rei,
utilizado nos testes. A importação de um personagem substitui a ficha aberta.

## Consolidação documental — v0.9.2

Este documento parte do LEIA-ME v0.5.5 fornecido pelo usuário. As seções históricas da v0.5.5 em diante, abaixo destas novas notas, foram preservadas integralmente, sem substituir o histórico por um resumo.

As notas de v0.6.0 a v0.9.1 foram recuperadas dos comentários de versão e trechos de implementação presentes no HTML v0.9.1 recebido nesta conversa. Não constituem um histórico exaustivo nem comprovam testes de execução dessas versões. Não foram inventadas versões intermediárias para preencher lacunas.

## Atualização — v0.9.2: rolagem no construtor de técnicas e nomes do kit

- No Construtor de técnicas, a busca de perícia-base em **Outras perícias** deixa de restringir o acesso aos primeiros 60 resultados da biblioteca.
- Os resultados são acrescentados em lotes de até 60 conforme a lista se aproxima do final da rolagem, até alcançar todos os resultados disponíveis. O lote de 60 é uma unidade de carregamento, não um limite total.
- A busca continua filtrando a lista completa antes do carregamento dos lotes; perícias da ficha continuam aparecendo primeiro.
- O contador da biblioteca informa quantos resultados foram carregados em relação ao total filtrado.
- Título, identificação na barra e metadado `app-version` atualizados para **0.9.2**.
- Removido o sufixo `limpo_com_biblioteca` dos nomes de entrega. Isso não significa remover a biblioteca: ela continua no básico e no completo.
- Mantidos os prefixos `a-`, `b-`, `c-` e `z-`, com a versão no nome de cada arquivo.
- O módulo avançado foi extraído dos seis scripts avançados embutidos no HTML recebido, preservando o conteúdo JavaScript e a ordem; não houve alteração funcional nesses scripts nesta entrega.

### Verificações e limites desta entrega

- Conferidas a geração dos arquivos e a integridade do ZIP por CRC e comparação byte a byte de seus membros com os arquivos usados no empacotamento.
- Conferidas a presença da biblioteca no básico e a separação dos seis scripts avançados.
- **Não houve teste de execução em navegador nem teste visual no celular.** As verificações históricas descritas nas seções antigas pertencem às respectivas entregas; não foram repetidas nesta versão.
- Este LEIA-ME consolidado substitui a documentação resumida gerada anteriormente nesta conversa. Um ZIP montado antes desta correção documental ainda contém o LEIA-ME resumido e não é atualizado retroativamente pela entrega deste documento.

---

## Atualização — v0.9.1: controles da mágica ritualística sem sobrepor o NH

Nota recuperada do HTML v0.9.1:

- Corrigido o posicionamento do bloco de controles da mágica ritualística, incluindo seletor de escola, PF, tempo de operação e tipo.
- O bloco começava na coluna do NH e podia cobrir seu valor quando o texto era longo; a correção separa a área desses controles da área do NH.

---

## Atualização — v0.9.0: seletor de mágicas ritualísticas e ciclos de pré-requisitos

Notas recuperadas do HTML v0.9.1:

- O botão **+ MR** passa a usar o seletor padrão de mágicas, com busca, filtros, grupos de variantes e rolagem em blocos.
- Variantes da mesma mágica passam a ficar agrupadas também na seleção de mágicas comuns.
- Corrigido o travamento por recursão sem fim quando mágicas exigem umas às outras em um ciclo de pré-requisitos; o código cita Anular Possessão como exemplo.
- Acrescentados caches reutilizados entre chamadas no processamento da biblioteca de mágicas.

---

## Atualização — v0.8.0: perícias de luta e escola automática

Notas recuperadas do HTML v0.9.1:

- O menu de perícia-base do Construtor de técnicas reúne as seis perícias de combate desarmado e as perícias de arma já presentes na ficha.
- A opção **Outras perícias** oferece busca, apresentando primeiro as perícias da ficha e depois as da biblioteca.
- Na adição de mágica ritualística, a escola correspondente pode ser adicionada automaticamente com 1 ponto quando a opção automática de pré-requisitos está ligada.

---

## Atualização — v0.7.0: busca na biblioteca e filtro por escola

Notas recuperadas do HTML v0.9.1:

- Adicionada busca de perícias da biblioteca ao Construtor de técnicas.
- Ajustadas as cores do construtor para não serem substituídas pela regra geral de coloração dos valores.
- A identificação do colégio da mágica passa a aceitar `college[]`, usado pelo formato nativo do GCS, além do campo textual `col`.
- Corrigidos a lista e o filtro por escola na seleção de mágicas ritualísticas; a leitura exclusiva de `col` deixava o filtro vazio com a biblioteca nativa.
- A procura de mágicas usa as mesmas fontes da seleção comum: biblioteca, personalizadas e geradas.

---

## Novo recurso — v0.6.0: Construtor de técnicas

Notas recuperadas do HTML v0.9.1:

- Introduzido o **Construtor de técnicas**, acessível pelo botão de construção de técnica na seção de Perícias.
- O código identifica como referência GURPS Artes Marciais, capítulo 3, páginas 89–95. Esta nota registra a referência declarada na implementação, sem certificar aderência integral às regras do suplemento.
- Adicionado suporte ao pré-definido baseado em Esquiva nas técnicas.

---

## Atualização — v0.5.5: grupo de temas Retrô e tema Terminal

- **Menu de temas:** novo grupo **Retrô** com Terminal, Windows 95, Sépia (antes "Retrô sépia") e Máquina de escrever (o antigo tema "Retro" preto e branco; o identificador interno continua o mesmo, então a preferência salva é mantida). Windows 95, Sépia e Terminal saíram dos grupos "Mais temas" e "Coloridos / experimentais".
- **Terminal:** sem o brilho borrado no texto (`text-shadow` removido); fonte de monitor CRT **VT323 embutida no arquivo** (licença OFL, subconjunto latino com acentos), aplicada também a abas, botões e campos — antes dependia de internet e, sem ela, caía em Courier; tamanho geral da letra aumentado em 14% porque a VT323 é pequena.
- **Cantos retos** em todos os temas do grupo Retrô (Terminal, Windows 95, Sépia e Máquina de escrever).
- **Menu:** o item ativo agora é marcado pelo identificador do tema (antes por ícone/posição, o que errava com ícones repetidos como ⭐ de Rosalina e PT e com a ordem do menu); a ordem do botão "Tema" (alternar) segue a ordem do menu.
- O contraste foi remedido nos quatro temas retrô (0 falhas fora dos controles desabilitados). Nenhum cálculo, filtro, impressão ou dado foi alterado.
- **Limitação:** o arquivo cresce cerca de 24 KB pela fonte embutida.

---

## Atualização — v0.5.4: barras de título dos temas Luigi e Pastel

- **Luigi:** a letra da barra de título (e seus botões) agora é clara (branco) sobre o verde, que foi escurecido levemente (`#168a3a` → `#12772f`) para manter o contraste de 5,7:1.
- **Pastel:** a barra de título agora tem fundo claro (lilás `#b781c9` → `#e2cdee`), mantendo a letra escura (contraste 14:1).
- Foi repetida a medição de contraste nos 32 temas (34.304 medições): 0 falhas fora dos controles desabilitados. Nenhum cálculo, filtro, impressão ou dado foi alterado.

---

## Atualização — v0.5.3: contraste em todos os temas

- **Método.** Foi medido o contraste (texto × fundo efetivo, considerando opacidade e gradientes) de cada texto visível nas abas Principal, Traços, Perícias, Equipamentos e Modelos, na ajuda e no seletor de itens, em todos os 32 temas (34.304 medições). Meta: 4,5:1 para texto (3:1 para texto grande, símbolo de moeda e controles desabilitados). Resultado final: 0 falhas fora dos controles desabilitados.
- **Cores fixas trocadas por cores do tema:** botões FA / Mo e "⊞ Rec" / "⊞ ✎" (antes verde/roxo fixos sobre a barra de título), cabeçalho, faixa lateral, rótulo e botões "+ ITEM / ✎ / ⊞ Rec" dos recipientes de equipamento (antes verde fixo `#7ec8a0`), etiquetas de raça/metacaracterística, botão do Modo Mesa e botão "+ moeda". Foram usadas as variáveis que os temas já tinham (`--fg-fa-color`, `--fg-mo-color`, `--gold`, `--sec-title-btn`); a faixa lateral dos itens em recipiente agora é sólida (4 px) na cor do tema.
- **Paleta por tema:** em 21 temas, as cores de destaque (`--gold`, `--grey`, `--neg`, `--fg-fa-color`, `--fg-mo-color`, `--sec-title-sub`, e a barra vermelha do tema comunista) receberam o menor ajuste de luminosidade necessário (mesmo matiz) para atingir o contraste; os demais temas não mudaram.
- **Opacidade:** texto que ficava apagado por opacidade baixa (referências no seletor a 35%, rótulos de Superforça/Superesforço a 75%, botões a 90% etc.) ganhou piso de legibilidade; botões FA/Mo desabilitados passaram de 40% para 65% e os "−" desabilitados de 10% para 50%.
- **Moedas:** a cor escolhida pelo usuário continua guardada como está; só a cor exibida do símbolo é ajustada (mesmo matiz) para ter ≥ 3,4:1 com o fundo do tema atual, e é reaplicada quando o tema muda.
- **Não alterado:** cálculos, filtros, impressão/PDF, dados e salvamento. As mudanças são CSS e três pontos de JavaScript (cor do símbolo da moeda, opacidade dos botões FA/Mo, estilo do botão de recipiente).
- **Limitações:** não foram medidos numericamente os demais diálogos (condições, menus de configuração, outros seletores de biblioteca) nem a impressão; bordas e faixas decorativas seguem as mesmas cores de tema, sem medição própria; controles desabilitados são isentos pela WCAG e só tiveram a opacidade aumentada.

---

## Atualização — v0.5.2: ajustes visuais do painel de auditoria

- Textos secundários do painel (detalhe do ajuste e efeitos condicionais) apareciam em vermelho quando continham número negativo, por uma regra de cor do próprio app; agora seguem a cor cinza do tema.
- O detalhe de "Ajuste por pontos e dificuldade" passou para a linha de baixo (melhor leitura no celular).
- Origem de equipamento e de condição deixou de repetir o nome ("equipamento equipado" em vez de "equipamento equipado: Nome").
- Nenhum cálculo, filtro, impressão ou dado foi alterado.

---

## Atualização — v0.5.1: desempenho e painel de auditoria compacto

- A v0.5.1 corrige a lentidão da ficha e deixa o painel de auditoria mais compacto; nenhum cálculo foi alterado.


- **Causa:** a ficha (desde a v0.1.7) tinha um laço de atualização: um observador da lista de perícias chamava `updateAll`, que regravava atributos/NH na própria lista, o que disparava o observador de novo; além disso, `recalcNH` agendava outro `updateAll` a cada recálculo. Resultado: dezenas de atualizações por segundo mesmo com a ficha parada (medido: ~70/s), deixando a tela lenta e atrasando qualquer toque.
- **Correção:** o observador agora agrupa pedidos, ignora regravações idênticas (mesmo atributo/texto com o mesmo valor), roda 2 passes e descarta as mutações causadas pelo próprio recálculo; o agendamento de `recalcNH` também descarta essas mutações; e as quatro funções de NH só regravam o NH quando o texto muda. Nenhuma fórmula foi alterada.
- **Medição:** com a ficha parada, 0 atualizações por segundo (antes ~70/s). Edição do NH, reação a pontos e a traços e as listas continuaram respondendo nos testes.
- **Auditoria:** o painel foi compactado (uma linha de resumo + tabela enxuta; avisos e condicionais só aparecem quando existem) e a linha é realçada no mesmo instante do toque. A abertura continua aguardando a janela de duplo toque (~0,3 s) para não conflitar com a exclusão.

---

## Novo recurso — v0.5.0: auditoria de valores nas perícias

- Um toque na alça de uma perícia, técnica ou magia abre a auditoria do NH.
- O painel mostra a origem do NH sem alterar o cálculo.
- Mostra atributo-base, pontos, dificuldade, ajuste de nível, bônus de traços, ajustes manuais e efeitos condicionais.
- Explica casos de zero pontos, valor sem treino, ausência de pré-definido e teto ritualístico.
- O toque no NH continua permitindo editar o valor desejado.
- A alça de equipamentos e armas mantém o comportamento atual.
- A auditoria é somente de leitura e não altera filtros, impressão, PDF ou dados do personagem.

### Detalhes técnicos da auditoria (v0.5.0)

- **Sem segunda fórmula.** As próprias funções que calculam e gravam o NH (`recalcNH`, `recalcTechniqueNH`, `recalcRitualSchoolNH`, `recalcRitualMagicNH`) registram as parcelas que usaram no mesmo instante em que escrevem o NH na linha. O painel apenas lê esse registro (em memória; nunca vai para a ficha salva, a impressão ou o PDF). Os auxiliares de bônus (traços, magias, equipamentos, condições, pacotes) ganharam um parâmetro opcional que também informa a origem de cada parcela; os totais continuam saindo do mesmo caminho de antes.
- **Só o básico mudou.** O módulo avançado não calcula NH; o `a-` recebeu apenas a troca de versão. O `c-` é o `b-` v0.5.0 com os seis scripts do módulo avançado inseridos no mesmo ponto em que o `c-` v0.4.27 já os trazia (scripts idênticos aos do `a-`).
- **Origem não identificada.** Quando uma parcela não traz origem, o painel mostra “Origem não identificada” em vez de supor uma.
- **Efeitos condicionais.** Aparecem separados dos efeitos sempre ativos. Condições ativas que somam ao NH ficam num grupo próprio dentro da tabela; efeitos situacionais (que não entram no NH) ficam numa lista à parte e só aparecem quando o texto da situação cita o nome da perícia ou magia.
- **Escolas de Magia.** O NH exibido na linha de uma Escola é o do cálculo de perícia comum (é ele que grava por último). O painel mostra exatamente as parcelas desse cálculo e, como referência, o NH da perícia-núcleo (teto ritualístico), informando se o valor exibido está dentro dele. O cálculo não foi alterado.
- **Modo Mesa.** No Modo Mesa as alças ficam inertes por CSS. Na v0.5.0 as alças de perícias, técnicas e magias ficam tocáveis para abrir a auditoria, mas o duplo toque **não exclui** nessas linhas enquanto o Modo Mesa estiver ativo (trava em `delRow`). Alças de outras listas continuam inertes.
- **Perícias ocultas.** Linhas ocultas pelos filtros de perícias automáticas não podem ser tocadas e a função de abertura recusa linhas ocultas; os filtros não foram alterados.
- **Duplo toque.** Continua excluindo a linha (Modo Criação). O painel só abre depois da janela de duplo toque, como já ocorre nos traços e ataques.

### Limitações conhecidas (v0.5.0)

- Se o NH de uma linha estiver sendo digitado no momento do recálculo, o registro da auditoria só é atualizado quando a edição termina; o painel avisa quando o NH da linha mudou depois do último registro.
- Linhas que acabaram de ser carregadas só têm auditoria depois do primeiro recálculo da ficha (automático ao abrir/editar).

---

## Novidades da v0.4.27 — Proezas Físicas recolhidas

- A seção Proezas Físicas e seus painéis internos começam recolhidos por padrão.
- Toque no título da seção ou do painel para expandir.
- Atualizar os cálculos não recolhe novamente uma seção que você abriu.
- Fichas existentes recebem a adaptação uma vez; depois, o estado pode acompanhar
  o salvamento do personagem.

## Novidades da v0.4.26 — Ocultação respeitada na impressão

- Impressão comum e modelo oficial de duas páginas excluem as perícias ocultadas
  pelos filtros global e por traço.
- O mesmo se aplica ao salvar em PDF pelo diálogo de impressão.
- Botões dos filtros não aparecem no papel.
- A exclusão é apenas do conteúdo impresso: as perícias não são apagadas da ficha.
  Para imprimi-las, mostre-as antes de iniciar a impressão.

## Novidades da v0.4.25 — Remoção de botões 0/0

- O botão por traço só aparece se houver ao menos uma perícia automática elegível.
- Botões antigos restaurados de fichas salvas são removidos se ficarem sem perícias.
- O botão reaparece quando volta a existir uma perícia elegível.
- No Tubarão-Rei, Olfato Discriminatório não exibe o botão: Rastreamento já está
  comprado com 1 ponto, portanto não é uma linha automática de custo zero.

## Novidades da v0.4.24 — Filtro por traço corrigido

- Associação direta entre os nomes das perícias automáticas e os efeitos dos traços.
- Funciona também com perícias já existentes, sem depender de marcas de origem
  criadas somente nas linhas novas.
- Manipuladores de clique são reaplicados a botões restaurados do HTML salvo.
- Perícias manuais e perícias com pontos investidos ficam fora do filtro.

### Uso dos filtros de perícias

- Global: botão Auto no cabeçalho de Perícias ou seletor em Texto e exibição.
  A preferência global fica salva no navegador.
- Por traço: botão Auto ao lado do traço, somente quando há perícias elegíveis.
- Contagem: ocultas/afetadas. O número de afetadas não é necessariamente exclusivo.
- Perícias compartilhadas podem constar em mais de um traço; qualquer filtro
  correspondente ativo pode mantê-las ocultas.
- O global tem prioridade: para revelar perícias usando um filtro individual,
  desative primeiro o global. Mostrar globalmente não desfaz filtros individuais.
- A elegibilidade atual é origem automática + 0 pontos; uma especialização
  preenchida, sozinha, não impede o filtro.
- Ocultar não apaga dados nem desativa bônus ou penalidades do traço.

No teste com o Tubarão-Rei, são 31 perícias automáticas únicas, além das 12 entradas
compradas (perícias/técnicas). As contagens de Daltonismo (5), Atrapalhado (12) e
Pouca Empatia (16) não devem ser somadas como se fossem todas exclusivas.

## v0.4.22–v0.4.23 — Ocultação e controles

- Corrigido conflito de especificidade de CSS: a regra de ocultação passa a vencer
  o `display:grid !important` das linhas de perícia.
- Mantidos botão global, seletor em Texto e exibição e contadores.
- Botões por traço foram reintroduzidos na v0.4.23; a correspondência com as
  perícias foi corrigida na v0.4.24.

## v0.4.14–v0.4.21 — Iterações intermediárias

Versões de implementação e diagnóstico dos filtros, substituídas pelas correções
acima. Não constituem marcos estáveis adicionais do histórico.

## Consolidação documental da v0.4.27

Este documento preserva as seções do leia-me original v0.4.13 enviado pelo usuário,
com atualização do título e dos nomes dos arquivos para o kit atual, e acrescenta
as notas recentes acima. As seções antigas abaixo são histórico: comportamentos
e limites antigos devem ser lidos no contexto da versão correspondente.
Não houve incremento da versão funcional apenas pelo reempacotamento.

### Verificações registradas nesta conversa

- Chromium: importação do Tubarão-Rei, filtros global e individual e remoção de 0/0.
- Impressão: coleta do modelo oficial e preparação do conteúdo da impressão comum.
- Proezas: estado inicial recolhido, expansão e manutenção durante os cálculos.
- Kit modular: básico sem módulo e ativação das cinco seções avançadas.

São verificações específicas, não uma certificação de todos os navegadores,
regras GURPS, aparelhos ou históricos antigos documentados abaixo.

---

## Histórico anterior — conteúdo preservado do leia-me v0.4.13

## Novidades da v0.4.13 (sobre a v0.4.12)

### Recipientes de equipamento: o conteúdo herda o estado do recipiente
- **Recipiente não carregado (○):** tudo que está dentro fica não carregado e, portanto, nunca equipado. O botão do item fica apagado e, ao tocar, aparece o aviso para carregar o recipiente primeiro.
- **Recipiente carregado ou equipado:** o conteúdo fica carregado. Dentro dele, o botão do item só alterna entre **carregado ↔ equipado**.
- **Fora de recipiente** nada mudou: não carregado → carregado → equipado.
- **Recipiente dentro de recipiente** segue a mesma regra do item.
- A regra antiga, em que o recipiente só aparecia como carregado se todos os itens estivessem, foi removida. Ela fazia o recipiente virar "não carregado" ao descarregar um único item.
- A regra é reaplicada a cada atualização da ficha, então vale também ao **mover item (⤵)**, adicionar item, importar `.gcs` e desfazer. Item equipado movido para um recipiente descarregado vira não carregado. Item movido para um recipiente carregado entra como carregado.
- **Exportação para o GCS** agora bate exatamente com a ficha: recipiente carregado vai com os itens dentro (os equipados marcados); recipiente não carregado vai para "outros equipamentos" com tudo dentro. O limite que existia (item dentro de recipiente carregado contar como carregado no GCS) deixou de causar diferença.
- **Fichas antigas:** recipiente ○ com itens ●/✓ dentro ficam com os itens ○. O peso não muda, porque esses itens já não contavam. Se algum deles estava equipado, o bônus dele deixa de valer, conforme a regra.
- Ajuda e lupa 🔍 atualizadas com a regra.
- O módulo avançado (`a-`) não mudou; só o nome do arquivo acompanha a versão do kit.

---

## Novidades da v0.4.12 (sobre a v0.4.11)

### Seção "Módulo avançado" duplicada corrigida
- Em Importar/Exportar aparecia o bloco "Módulo avançado" duas vezes (a segunda cópia só com o texto e o botão de importar).
- Causa: o HTML do arquivo trazia uma cópia desse painel escrita à mão, e a limpeza do carregador não a reconhecia. Ela comparava "M[ÓO]dulo" com "Módulo" e, como este motor não lida bem com classes de letras acentuadas dentro de regex, a cópia antiga nunca era removida.
- Correção: a cópia foi removida do HTML e a limpeza agora ignora acento e maiúscula. Páginas exportadas que já carregam o painel "assado" também abrem com uma seção só.
- Verificado com e sem o módulo instalado: status, botão de importar e botão de remover seguem funcionando.
- O módulo avançado (`a-`) não mudou; só o nome do arquivo acompanha a versão do kit.
- O arquivo completo (`c-`) precisa ser gerado de novo a partir destes arquivos para receber a correção.

---

## Novidades da v0.4.11 (sobre a v0.4.10)

### Linha de Visão — ordem definitiva dentro dos grupos
- Causa raiz descoberta: este motor JavaScript tem comportamento instável com **classes de caracteres acentuados dentro de regexes** (`[aá]`, `[oó]`…), devolvendo resultado vazio sem avisar. Era por isso que o desempate por distância (“10 metros antes de 100 metros”) não disparava nos grupos “Alcance Ampliado, Linha de Visão”.
- Correção: a comparação agora normaliza o texto (NFD, removendo acentos) ANTES de casar — mesma técnica usada no resto do produto — e é verificada direto no motor embutido. Ordem final garantida: +70%/+35% (10 m) antes de +40%/+20% (100 m).

## Novidades da v0.4.10 (sobre a v0.4.9)

### Botões de importar/remover o pacote avançado corrigidos
- Causa raiz: arquivos salvos/exportados carregavam uma cópia “assada” do painel “Módulo avançado” dentro do próprio HTML. Ao abrir, o carregador encontrava o painel pronto e desistia de se inicializar — deixando os botões de colocar/tirar sem função alguma e exibindo um estado congelado (“já tem o avançado”).
- Correção: o painel agora é sempre reconstruído ao carregar (qualquer cópia antiga é removida antes) e os comandos ficam registrados mesmo em páginas exportadas.
- Resiliência: falhas silenciosas de armazenamento/recarga passaram a avisar com clareza. Falhas são informadas com mensagens claras indicando o próximo passo.
- Remoção verificada: após apagar, confere-se que nada ficou guardado; se a recarga automática não ocorrer, há instrução clara na tela.

## Novidades da v0.4.9 (sobre a v0.4.8)

### Linha de Visão — ordem e confirmação contra o acervo real
- Conferência rodando a **biblioteca completa real** pelo funil de modificadores: nenhuma duplicata remanescente nas famílias de alcance (as duas grafias "2x"/"x2" seguem canonizadas em uma só; nome+valor idênticos colapsam).
- Variantes de "Alcance Ampliado, Linha de Visão" ordenadas pela distância do alcance básico citado na nota: 10 m (+70%) antes de 100 m (+40%).
- Nota catalográfica: oficialmente existem APENAS duas versões de Linha de Visão — alcance básico de 10 metros (+70%) e de 100 metros (+40%); a versão genérica é "Alcance Ampliado, LDV" (+10%, consulte o livro), ambas com metades "só 1/2D"/"só Max" derivadas automaticamente.

## Novidades da v0.4.8 (sobre a v0.4.7)

### Famílias de Alcance Ampliado/Reduzido — duplicação eliminada e ordem numérica
- A biblioteca registra o mesmo multiplicador em duas grafias ("2x" e "x2", "10x" e "x10"...). Tudo passa a ser canonizado para uma única forma ANTES de gerar as variantes derivadas — nenhuma opção aparece duas vezes no seletor.
- Deduplicação das famílias de alcance passou a considerar nome + valor (a referência muda entre fontes da mesma opção, ex. B102 e B106).
- Ordem crescente por multiplicador (2 → 5 → 10 → 20 → 50 → 100) dentro dos grupos.
- Variantes escopadas nativas ("Máximo...", "1/2D...") são descartadas quando existe a versão completa correspondente; as metades "só 1/2D"/"só Max" continuam geradas, com metade do custo.

## Novidades da v0.4.7 (sobre a v0.4.6)

- **Valores em "%" corrigidos**: alguns modificadores exibiam "%%" e vários não eram aplicáveis porque certas bibliotecas trazem o custo como texto ("+5%", "-10%"). Agora todo custo é normalizado para número já na origem (com suporte a multiplicador "x4" e pontos fixos via `cost_type`): rótulos limpos e valores efetivamente aplicados ao selecionar.
- **Duplicatas de alcance eliminadas**: entradas nativas escopadas ("só 1/2D", "só Max", "Máximo…") que duplicavam as variantes geradas pelo programa deixam de aparecer quando existe a versão completa — sobram só as novas derivações, sempre com metade do custo calculada corretamente (sem NaN).
- **Agrupamento à prova de acentos**: "Alcance Máximo Ampliado"/"Alcance 1/2D…" passaram a agrupar corretamente no seletor. Causa raiz: comparação direta de acentos em regex era instável no motor embutido; passou a usar nomes normalizados (NFD), como no resto do produto.


## Novidades da v0.4.6 (sobre a v0.4.5)

- **"Por nível" dos modificadores agora sai na exportação `.gcs`**: os modificadores em % por nível saem com o **valor por nível + níveis**, então tanto o GCS quanto o próprio Singular recalculam e o total fecha igual ao da ficha. Ida-e-volta completa para esse caso.
- No arquivo, os nomes de modificador chegam sem o sufixo `[Nv:x]` (que é só da interface); os níveis vão no campo próprio (`levels`).


## Novidades da v0.4.5 (sobre a v0.4.4)

- **Traços com modificadores na exportação `.gcs`**: as vantagens/limitações aplicadas a um traço (% , pontos ou multiplicativo) passam a sair como modificadores nativos, com nome, custo e tipo. Antes ia apenas o total de pontos.
- **Magias completas**: a exportação passa a gravar o **custo de conjuração (PF)** e o **tempo (TO)** das mágicas; a duração também vai quando estiver preenchida. Antes iam só nome, dificuldade e pontos.
- **Ida-e-volta fechada** para esses campos: importar um `.gcs` reconstrói os dados equivalentes na ficha.


## Novidades da v0.4.4 (sobre a v0.4.3)

- **Idiomas no .gcs:** o nível volta a se chamar **Rudimentar** (a v0.4.3 exportava "Corrompido" por engano). A importação reconhece Rudimentar e continua aceitando arquivos antigos.
- **Importar idiomas de arquivos sem o bloco de cálculo** (como os que o Singular exporta): agora os pontos são calculados pelos modificadores. Antes, todo idioma era tratado como nativo e só o primeiro aparecia.
- O módulo avançado (`a-`) não mudou; só o número da versão.

---

## Novidades da v0.4.3 (sobre a v0.4.2)

- **Exportar .gcs agora usa o formato atual do GCS** (arquivo versão 5): estrutura, IDs, tags, notas, modificadores e equipamento no padrão que o GCS 5 grava. O GCS recalcula os totais ao abrir.
- **Equipamento exportado com a estrutura da ficha:** recipientes com os itens dentro, item Equipado marcado e itens **não carregados** em "outros equipamentos". Pesos saem com unidade (kg).
- **PV e PF perdidos agora são exportados** (antes o dano nunca saía) e voltam ao importar.
- **Pontos por nível dos traços** (ex.: Aptidão Mágica Nv.2) agora são exportados; antes se perdiam.
- **Importar .gcs:** os recipientes do equipamento são mantidos (antes viravam itens soltos), o estado Equipado é lido, "outros equipamentos" entram como não carregados e arquivos sem o bloco de cálculo são lidos corretamente.
- **Idiomas:** o nível (Nativo, Com Sotaque, Rudimentar) agora vai no nome dos modificadores e volta certo ao importar.
- Limite conhecido: um item dentro de um recipiente carregado conta como carregado no GCS (o GCS não guarda isso por item).
- O módulo avançado (`a-`) não mudou; só o número da versão.

---

## Novidades da v0.4.1 (sobre a v0.4.0)

- **Itens dentro de recipientes perfeitamente alinhados.** As colunas de dentro do recipiente agora têm exatamente a mesma largura e posição das colunas da lista principal (inclusive em recipientes dentro de recipientes), em qualquer tamanho de tela. Elas se ajustam sozinhas quando o conteúdo ou a tela mudam.
- **Novo indicativo de "dentro do recipiente":** em vez de recuo, cada item de dentro tem uma **faixa verde na lateral** e o fundo do recipiente é levemente esverdeado.
- **Painel da alça com abas de verdade.** ⚙ Modificadores, 🗡 Perícias e ✎ Bônus e armas agora abrem **dentro do próprio painel**, e dá para alternar entre as abas pela barra a qualquer momento. Ao aplicar ou cancelar, o painel volta para **Detalhes**, já atualizado.
- **⭐ muda na hora:** ao tocar em "Salvar na biblioteca", o texto troca na hora para "Remover da biblioteca" (e vice-versa), sem fechar o painel.
- O painel de **ataques** ganhou o mesmo comportamento (🗡 dentro do painel e ⭐ que alterna na hora).

## Novidades da v0.4.0 (sobre a v0.3.3)

**Botões da linha de equipamento passaram para a alça.** Na linha de cada item ficam só o **●** (carregado/equipado) e o **⤵** (mover). Um **toque na alça ⋮⋮** abre o painel do item, com abas (cada aba abre dentro do próprio painel):

| Aba | O que faz |
|---|---|
| **Detalhes** | resumo do item: quantidade, local, peso, valor, modificadores e ataques ligados |
| **⚙ Modificadores** | o painel de modificadores do item (antes o botão ⚙) |
| **🗡 Perícias** | escolher as perícias da arma (só aparece em armas com mais de uma perícia principal; antes o botão 🗡) |
| **✎ Bônus e armas** | bônus de RD/atributos e armas do item (antes o botão ✎) |
| **⭐ Salvar na biblioteca** | salva ou remove o item da biblioteca (antes o botão ⭐) |

- Duplo toque na alça continua excluindo o item.
- O **⤵** é o único botão de mover. Dentro de um recipiente ele oferece **↑ Lista principal** e os outros recipientes (não mostra o recipiente onde o item já está). O botão ↑ antigo foi retirado.
- Corrigido: depois de mover um item entre a lista principal e um recipiente, a linha perdia os botões. Agora a linha fica sempre igual.
- Fichas salvas na v0.3.3 ou antes são ajustadas sozinhas ao abrir: os botões antigos somem da linha.
- A Ajuda e a lupa 🔍 foram atualizadas com a nova alça e o ⤵.

---

## O que mudou em relação à v0.0.365

Esta lista vem da comparação direta entre o HTML completo da v0.0.365 e o da v0.3.3. Quando a versão em que a mudança entrou é conhecida, ela aparece entre parênteses.

### Equipamentos e armas
- Cada item de equipamento tem identidade própria. Excluir o item remove os ataques vinculados a ele (corpo a corpo e à distância), inclusive em recipientes aninhados. Fichas antigas são migradas sozinhas, uma vez (v0.0.367).
- Itens de dentro de recipientes também geram seus ataques (v0.0.367).
- Corrigida a duplicação de armas ao adicionar equipamento. Fichas que já tinham ataques repetidos do mesmo item ficam com um só (v0.0.371).
- Armas com mais de uma perícia apropriada: dá para escolher quais perícias principais usar (ex.: Bordão = Bastão / Espada de Duas Mãos). Só as linhas das perícias escolhidas entram em Combate. A escolha pode ser reaberta a qualquer momento pela aba 🗡 Perícias da alça do item (v0.0.372 a v0.0.375).
- O cálculo do NH da arma entende perícias com especialização no formato "Nome (Especialização)".
- Itens com o mesmo nome na biblioteca (ex.: duas entradas "Bastão Curto") não se misturam mais. Vale a entrada que foi escolhida. Corrigida também a perícia principal da Espada Bastarda (v0.0.371 e v0.0.375).
- Botão ⤵ para mover um item de equipamento entre recipientes (na v0.4.0 passou a levar também de volta à lista principal).
- Recipientes aninhados ficam sem o recuo e a borda lateral que tinham antes.
- Seletor de equipamento: nome e selo de RD quebram de forma equilibrada, sem o selo espremido (v0.0.372).
- O seletor mostra o dano das armas em dados e não grava mais os resultados da busca no HTML salvo (v0.0.370).

### Combate
- Os ataques mostram o dano em dados (ex.: 1d+2) em vez de thr/sw/GdP/GeB. Aceita também a grafia antiga "GdB" (v0.0.367).
- O NH e o Aparar de combate ligados à perícia são calculados no módulo **básico**, sem depender do avançado (v0.0.373 e v0.3.3).
- O Bônus de Defesa (escudo, broquel, capa equipados) entra na Esquiva e no Aparar. Ele é somado uma única vez e some ao desequipar. Antes contava em dobro nas armas ligadas a perícia e sobrava ao desequipar (v0.0.370 e v0.3.3).
- Mudar o nível de uma perícia recalcula a BD/atributos e também o NH de combate ligado a ela (v0.1.7).

### Vantagens e desvantagens
- A aba e os botões "Traços/T" passaram a se chamar **Vantagens e Desvantagens / V/D**.
- Filtro por suplemento (B, M, PSI etc., a partir do código da Referência) no seletor de itens e nos seletores de modificadores. Aceita marcar vários suplementos (v0.0.366).
- O aviso ⚠ de pré-requisito (traços, perícias, mágicas) abre um painel de verdade em vez de um alerta simples.

### Ataques e traços (toque na alça)
- **Toque na alça** de um ataque ou traço abre o painel de detalhes, com abas (Detalhes / Perícias da arma / Salvar na biblioteca). Isso substitui vários botões soltos na linha. Duplo toque continua excluindo (v0.1.0).
- Salvar e remover ataque da biblioteca não corrompe mais a linha (v0.1.1).
- O painel de mágica mostra dano, uso e alcance organizados, em vez de campos internos crus (v0.1.1).

### Ajuda
- **Ajuda por toque:** o botão "?" da barra superior virou uma lupa 🔍. Toque na lupa para ativar e depois toque em qualquer elemento da ficha para ver uma dica. Segure a lupa para ver todas as dicas da tela. Os modais têm sua própria lupa.
- A janela de Ajuda continua disponível em **⋯ › Ajuda**.

### Tradução
- O que ainda aparecia em inglês foi para o português: nomes de armas, 1 mão/2 mãos, tipos de golpe, tipos de dano e referências como "ver B411". Os IDs e valores internos do motor não foram traduzidos (v0.0.367).
- Os ataques naturais da biblioteca (Bico Afiado, Cascos, Dentes Afiados, Espinhos, Garras Afiadas etc.) e o Judô agora têm o tipo de uso em português (ex.: Bicada, Mordida, Arremesso).

### Impressão
- Nova opção **🖨 Imprimir — modelo oficial (2 páginas + Grimório)**, na estrutura do JCSP: A4, 2 páginas, com continuações e o retrato na segunda página. A impressão original continua disponível (v0.0.367 e v0.0.371).
- O Grimório entra como página extra somente quando a ficha tem mágicas (v0.0.367).
- A impressão é montada a partir dos dados da ficha, não grava nada nela e não abre janela extra.

### Biblioteca embutida
- Entraram 300 itens de alquimia, em cinco grupos: Gemas de Energia, Poções, Unguentos, Pós e Pastilhas.
- As 877 mágicas passaram a constar também em uma segunda cópia, no formato nativo do GCS (a biblioteca crua passou de 877 para 1.754 mágicas).
- Registros repetidos (mesmo id) são tratados como um só (v0.0.371).

### Módulos e kit
- A limpeza automática não desliga mais Poderes e Habilidades Modulares quando o módulo avançado já vem embutido (v0.1.1).
- O HTML completo sempre traz tudo embutido. Só no kit o básico e o avançado são separados (v0.1.1).
- A rolagem infinita dos seletores voltou a funcionar (v0.0.368 e v0.0.370).
- O kit passou a incluir este Leia-me em todas as entregas (v0.1.1).

### Versionamento
- A numeração segue o SemVer (semver.org/lang/pt-BR) desde a v0.1.0.

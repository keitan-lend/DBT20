# executado por build.py (usa make, p, use, E, sk, load, nid)
def pw(n,pg,desc,fold,tipo,sub,fx=()): make('poder',n,pg,fold,desc,fx,tipo=tipo,subtipo=sub)
def U(n,c,types=(),ch=()): return use(n,c,'',types,ch)
# ===== 232
ED='232'
def lic(n,pg,desc,fx=()): pw(n,pg,desc,'Licantropia','ability','Licantropo',fx)
lic('Aversão a Mitral',14,p('Sofre +1 de dano por dado de armas de mitral e perde 1d6 PV por rodada se empunhar ou vestir mitral.'))
lic('Empatia com Feras',14,p('+5 em Adestramento com a espécie do seu tipo de licantropia (inclusive primitivas, reais e gigantes) e pode usar a perícia para mudar atitude e persuasão com elas.'))
lic('Maldição da Licantropia',14,p('Humanoide que sofra dano da sua mordida contrai licantropia (Fort CD Con evita).'))
lic('Sentidos Aguçados (Licantropo)',14,p('Você recebe faro e visão na penumbra.'))
lic('Transformação Incontrolável',14,p('Ao presenciar dano letal, transforma-se na próxima noite até o amanhecer, sob controle do mestre, e não lembra de nada.','Se souber da condição, Vontade CD 25 (+5 por teste anterior bem-sucedido) evita; −5 se participou da violência. Falhar zera a CD para 25.','Cura: Purificação (aprimoramento contra encantamento, necromancia e transmutação) ou remoção de maldição.'))
NAT='Forma híbrida: mordida 1d6 (perfuração) e duas garras 1d6 (corte); 1/rodada, ao agredir com outra arma, 1 PM para um ataque extra de mordida e 1 PM para um de garra livre.'
for bicho,hib,fera,fx in (
 ('Lobo','+2 em Força.','Médio, 15m, +2 Força, mordida 1d6; 1 PM para mordida extra; ao acertar a mordida, 1 PM para derrubar.',[U('Mordida extra',1,['attack']),U('Derrubar com a mordida',1)]),
 ('Onça','Usa Emboscar (se já tiver, −1 PM).','Médio, 15m (natação 6m), mordida e duas garras, usa Emboscar.',[U('Mordida extra',1,['attack']),U('Garra extra',1,['attack'])]),
 ('Rato','Escalada igual a metade do deslocamento; crítico na mordida avaria a armadura (sem armadura, +1 no multiplicador).','Minúsculo, 12m, escalada 6m, mordida; mesmo efeito de crítico.',[U('Mordida extra',1,['attack'])]),
 ('Selako','Natação igual ao deslocamento; crítico na mordida deixa sangrando.','Natação igual ao deslocamento, mordida; crítico deixa sangrando.',[U('Mordida extra',1,['attack'])]),
 ('Texugo','Usa Durão (se já tiver, −1 PM).','Pequeno, 12m (escavar 3m), Durão, mordida 1d6; 1 PM para mordida extra.',[U('Mordida extra',1,['attack'])])):
    lic(f'Licantropia: {bicho}',15,p(NAT,f'<strong>Híbrida ({bicho}):</strong> {hib}',f'<strong>Fera:</strong> {fera}','Na forma de fera não fala, empunha itens nem lança magias; Enganação +10 para passar por animal comum. O equipamento vestido some, mas os efeitos continuam.'),fx)
pw('Controlar Licantropia',17,p('<strong>Pré-requisito:</strong> saber que contraiu licantropia.','No teste para evitar a transformação, rola dois dados e usa o melhor. Fora da maldição, ação completa e 3 PM para assumir a forma híbrida ou de fera com controle, pelo tempo que quiser. Efeitos de Forma Selvagem afetam essas formas.'),'Poderes','geral','Destino',[U('Assumir forma',3)])
D='Andarilho do Ocaso'
def dist(n,pg,desc,d,fx=()): pw(n,pg,desc,f'Distinção: {d}','distincao',d,fx)
dist('Transformação Indolor (Marca)',32,p('<strong>Admissão:</strong> ser licantropo, devoto de Tenebra, e cumprir o ritual no templo de Kriegger.','Assumir a forma híbrida ou de fera custa −1 PM.'),D)
dist('Licantropo Verdadeiro',33,p('<strong>Pré-requisitos:</strong> Controlar Licantropia, treinado em Percepção e Sobrevivência.','Na forma híbrida ou de fera: +1 em ataque, Percepção, Sobrevivência e Defesa, +1 a cada dois outros poderes da distinção.'),D,[U('Bônus na forma (+1, base)',0,['attack'],[('ataque','1','add')])])
dist('Caçador Noturno',33,p('<strong>Pré-requisito:</strong> Licantropo Verdadeiro.','Recebe Marca da Presa como caçador de nível igual a 4 x seus poderes da distinção (se já tiver, −1 PM).'),D)
dist('Noite Imortal',33,p('<strong>Pré-requisitos:</strong> Licantropo Verdadeiro e outro poder da distinção.','Ao assumir a forma, 2 PM para receber PV temporários iguais a 10 x poderes da distinção.'),D,[U('Noite Imortal',2)])
dist('Presas de Sombras',33,p('<strong>Pré-requisito:</strong> Caçador Noturno.','Na forma, 1 PM por arma natural: +1d6 de trevas até o fim da cena; o dado sobe um passo a cada dois outros poderes.'),D,[U('Presas de Sombras (por arma)',1,['damage'],[('dano','1d6','add')])])
dist('Sentidos do Predador',33,p('<strong>Pré-requisito:</strong> dois outros poderes da distinção.','Na forma, 2 PM para percepção às cegas (médio) até o fim da cena.'),D,[U('Percepção às cegas',2)])
# ===== 233
ED='233'
RQ='Raça Qareen Ubaneri'
def lin(el,txt,fx=()): pw(f'Linhagem Kipane: {el}',17,p(txt),RQ,'racial','Qareen Ubaneri',fx)
lin('Água','+2 em Acrobacia; 1/rodada, 1 PM para mover 6m como ação livre.',[E('Linhagem (Água)',sk(('acro',),2)),U('Mover 6m',1)])
lin('Ar','+2 em Percepção, +2 em testes em que escolhe 10 e +5 para manter concentração.',[E('Linhagem (Ar)',sk(('perc',),2))])
lin('Fogo','+2 em Diplomacia e +1 de dano por dado de dano psíquico.',[E('Linhagem (Fogo)',sk(('dipl',),2))])
lin('Luz','+2 em Cavalgar e aumenta em 1 um dos bônus do seu parceiro.',[E('Linhagem (Luz)',sk(('cava',),2))])
lin('Terra','+2 em Atletismo e manobras de combate.',[E('Linhagem (Terra)',sk(('atle',),2))])
lin('Trevas','+2 em Furtividade e em resistência contra venenos.',[E('Linhagem (Trevas)',sk(('furt',),2))])
qa=load('racas/race_Qareen*.json')
nomes={json.load(open(f)).get('_id'):json.load(open(f)).get('name') for f in glob.glob(SYS+'/poderes/**/*.json',recursive=True)}
gr=copy.deepcopy(qa['system']['grants'])
for g in gr: g['choices']=[c for c in g['choices'] if not str(nomes.get(c['uuid'].split('.')[-1],'')).startswith('Desejos')]
print('grants Qareen:',[nomes.get(c['uuid'].split('.')[-1]) for g in gr for c in g['choices']])
gr.append({'title':'Linhagem Kipane','desc':'Escolha uma','type':'multi','choices':[{'uuid':f'Compendium.dragao-brasil-t20.itens-db.Item.{nid("233Linhagem Kipane: "+e)}'} for e in ('Água','Ar','Fogo','Luz','Terra','Trevas')]})
make(qa,'Qareen Ubaneri',17,RQ,p('Variante de qareen. Modificadores: Sabedoria +1 e +1 em outros dois atributos. Troca Desejos por uma Linhagem Kipane (escolha só uma).'),grants=gr,
  atributos={'for':0,'des':0,'con':0,'int':0,'sab':1,'car':0},atributosDinamicos={'value':[],'description':'+1 em dois atributos'})
def ori(n,desc,fx=()): make('poder',n,20,'Origens de Ubani',desc,fx,tipo='origem',subtipo=n)
ORG='Origem regional de Ubani. Se já for treinado em uma perícia concedida, treine outra de classe.'
ori('Ajudante Nato',p(ORG,'<strong>Benefício:</strong> +10 em testes para ajudar (mesmo sem treino), treinamento em uma perícia e um alikunhá.','<strong>Itens:</strong> 2 essências de mana, pergaminho de 1º círculo, lança.'))
ori('Bori Enredado',p(ORG,'<strong>Benefício:</strong> +3 PM, +2 em Misticismo e +1 na CD das magias; porém 2 ou 3 no d20 também é falha automática.','<strong>Itens:</strong> essência de mana e um esotérico (até T$ 500) ou uma zipana.'),[E('Bori Enredado',[('system.attributes.pm.bonus.total',3,'add')]+sk(('mist',),2))])
ori('Celebrante da Vida',p(ORG,'<strong>Benefício:</strong> treinado em Diplomacia e Religião; de traje da corte, +5 em Diplomacia para mudar atitude de ubaneris.','<strong>Itens:</strong> pergaminho de Bênção, poção de Santuário, símbolo sagrado, traje da corte.'))
ori('Verdugo da Morte',p(ORG,'<strong>Benefício:</strong> treinado em Religião, proficiência com cimitarra e espada longa; 1/rodada, ao acertar com corte um alvo sangrando ou morto-vivo, 1 PM para um dado de dano extra.','<strong>Itens:</strong> 2 águas bentas, cimitarra ou espada longa, símbolo sagrado, T$ 50.'),[U('Dado de dano extra',1,['attack'])])
zp=copy.deepcopy(load('equipamentos/**/arma_Adaga_*.json'))
r=zp['system']['rolls'][1]['parts']; r[0]=['1d4','corte','']
make(zp,'Zipana',21,'Armas',p('Arma marcial leve, 1d4 corte, crítico 19, 1 espaço. Fabricada com Ofício (alquimia); não recebe material especial.','Com magias arcanas e redução de ácido, eletricidade, fogo, frio, luz ou trevas, 1 PM para borir até o fim da cena: causa 1d8 do elemento da sua redução.'),
  [U('Borir zipana',1)],keep_rolls=True,preco=500,criticoM=19,criticoX=2,proficiencia='marcial')
CLS='Místico'; FC='Classe Místico'
cl=load('classes/classe_Arcanista_*.json')
make(cl,CLS,24,FC,idname='Místico (Oficial)',desc=p('16 PV iniciais (+Con) e 4 por nível; 4 PM por nível, somando Sabedoria no total; armas marciais.','<strong>Perícias:</strong> Misticismo e Vontade, mais 4 entre Atletismo, Conhecimento, Fortitude, Iniciativa, Luta, Ofício, Percepção, Pontaria e Reflexos.','<strong>Magias:</strong> arcanas de evocação, da escola do elemento e de uma terceira à escolha; 1º círculo, 2º no 6º nível, 3º no 10º, 4º no 14º. Começa com Criar Elementos e duas de 1º círculo, mais uma a cada nível par. Atributo-chave Sabedoria; armadura leve sem teste.','<strong>Níveis:</strong> 1º Afinidade, magias, Combate Elemental; 2º Língua Primordial e poder de místico (em todos os seguintes); 3º Moldar Elemento, Tradição Oral; 4º Sexto Sentido; 6º Afinidade Evoluída; 20º Comunhão Suprema.'),
  pvPorNivel=4,pmPorNivel=4,pericias={'numero':4,'inatas':'Misticismo (Int), Vontade (Sab), mais 4 à sua escolha.'})
def hab(n,pg,txt,fx=()): pw(n,pg,p(*txt),FC,'ability',CLS,fx)
hab('Afinidade Elemental',24,['Escolha permanente de água, ar, fogo, luz, terra ou trevas. RD 5 contra o dano do elemento por círculo de magia que lança; ganha a perícia dele como de classe.','Água: frio, encantamento, Diplomacia, deixa lento. Ar: eletricidade, ilusão, Enganação, ofuscado. Fogo: fogo, transmutação, Acrobacia, em chamas (sem limite de 1 rodada). Luz: luz, abjuração, Cura, ofuscado. Terra: ácido, convocação, Investigação, vulnerável. Trevas: trevas, necromancia, Intimidação, não cura PV.'])
hab('Combate Elemental',24,['Em ataque corpo a corpo, cada PM (até seu círculo máximo) dá +1d6 do elemento; se causar dano, aplica a condição do elemento por 1 rodada. Se lançou magia do elemento no turno, bônus no ataque igual ao dobro do círculo.'],[U(f'Combate Elemental +{n}d6 ({n} PM)',n,['attack','damage'],[('dano',f'{n}d6','add')]) for n in (1,2,3,4)])
hab('Língua Primordial',25,['2º nível. Comunica-se com espíritos do seu elemento e tem +5 em Carisma e perícias de Carisma com eles.'])
hab('Moldar Elemento',29,['3º nível. Em contato com expressão natural do elemento, movimento para +1 no limite de PM de magias dele (Grande); 8º: Médio, +2; 15º: Pequeno, +3.'])
hab('Tradição Oral',29,['3º nível. Testa Conhecimento sem treino; 1 PM para rolar de novo Conhecimento ou Misticismo.'],[U('Rolar novamente',1,['skill'])])
hab('Sexto Sentido (Místico)',29,['4º nível. Soma Sabedoria (limitada pelo nível) à Defesa.'])
hab('Afinidade Concentrada',29,['Afinidade Evoluída (6º nível): CD das magias +2 e magias de dano causam um dado extra.'])
hab('Afinidade Expandida',29,['Afinidade Evoluída (6º nível): segundo elemento, com todos os benefícios de Afinidade.'])
hab('Comunhão Suprema (Místico)',29,['20º nível. Imune ao dano do elemento; Moldar Elemento livre com expressão Minúscula (+4); 1/cena, movimento para receber três poderes de magia (1 PM cada para ignorar pré-requisitos); pode gastar o dobro de PM em Combate Elemental.'])
AE=lambda x:f'<strong>Pré-requisito:</strong> {x}.'
P=[('Absorver Elemento',25,'1/cena, tocando expressão natural Média ou maior, movimento: PM temporários iguais ao círculo máximo.'),
('Afinidade Maior',25,AE('12º nível, Afinidade Expandida')+' Terceiro elemento, com todos os benefícios.'),
('Andar pelas Paredes',25,AE('Afinidade (terra)')+' Escalada igual ao deslocamento, sem ficar desprevenido.'),
('Armadura Rochosa',25,AE('4º nível, Afinidade (terra)')+' Movimento e 1 PM: couraça ou meia armadura de rocha por uma cena, sem atrapalhar magias; em contato com terra Grande, penalidade −1.',[U('Armadura Rochosa',1)]),
('Aumento de Atributo (Místico)',26,'+1 em um atributo; uma vez por patamar para o mesmo atributo.'),
('Auréola Celeste',26,AE('Afinidade (luz)')+' Ao usar abjuração ou dano de luz, movimento: aliado em alcance curto recebe 5 PV temporários por PM e +1 em resistência.',[U('Auréola (por PM)',1)]),
('Busca Mágica',26,AE('Pacto Elemental')+' O guia busca uma magia de círculo acessível, que você lança por um dia. Ausência: 1h por círculo, +1h se for de outra escola e +1h se divina.'),
('Ditame Absoluto',26,AE('17º nível, dois ditames')+' Acesso ao 5º círculo com uma única magia de escola da Afinidade.'),
('Ditame do Breu',26,AE('Afinidade (trevas)')+' Escuridão; no 10º, Anular a Luz e Manto de Sombras.'),
('Ditame das Brumas',26,AE('Afinidade (água ou ar)')+' Névoa; no 6º, Camuflagem Ilusória e Miasma Mefítico.'),
('Ditame das Chamas',26,AE('Afinidade (fogo)')+' Explosão de Chamas; 6º, Controlar Fogo; 10º, Muralha Elemental (fogo).'),
('Contramágica Elemental',26,'Contramágica contra magias do seu elemento com qualquer magia do mesmo círculo; com magia do elemento, como reação.'),
('Ditame da Chuva',26,AE('Afinidade (água)')+' Área Escorregadia; 6º, Tempestade Divina; 10º, Controlar Água.'),
('Contramágica Poderosa',26,AE('Contramágica Elemental')+' Com magias do elemento, anula usando um círculo abaixo.'),
('Ditame do Crepúsculo',26,AE('Afinidade (luz ou trevas)')+' Consagrar e Profanar; 6º, Crânio Voador de Vladislav.'),
('Ditame da Cura',26,AE('Afinidade (luz)')+' Curar Ferimentos; 6º, Purificação; 10º, Sopro da Salvação.'),
('Ditame do Espadachim',27,AE('treinado em Luta')+' Concentração de Combate; 6º, Velocidade; 10º, Transformação de Guerra.'),
('Ditame da Manhã',27,AE('Afinidade (fogo ou luz)')+' Luz com todos os aprimoramentos; 6º, Raio Solar; 10º, Coluna de Chamas.'),
('Ditame da Montanha',27,AE('Afinidade (terra)')+' Primor Atlético; 10º, Controlar Terra; 14º, Terremoto.'),
('Ditame dos Portais',27,AE('6º nível')+' Salto Dimensional; 10º, Teletransporte; 14º, Viagem Planar.'),
('Ditame da Profecia',27,AE('6º nível')+' Augúrio; 10º, Lendas e Histórias e Vidência. Augúrio tocando o elemento (Grande) não falha.'),
('Ditame dos Ventos',27,AE('Afinidade (ar)')+' Queda Suave; 6º, Controlar Ar; 14º, Controlar o Clima.'),
('Disparo Elemental',27,AE('treinado em Pontaria')+' Combate Elemental com armas à distância.'),
('Disparo em Linha',27,AE('Disparo Elemental')+' 2 PM: um ataque contra cada inimigo em linha de 9m.',[U('Disparo em Linha',2,['attack'])]),
('Elemento Penetrante',27,'Ao causar dano do elemento, cada PM ignora até 10 de redução de dano.',[U('Penetrante (por PM)',1,['damage'])]),
('Elemento Indomável',27,AE('17º nível')+' Gastando 5 PM em Elemento Penetrante, ignora imunidade.'),
('Elemento Poderoso',27,AE('6º nível')+' Ao lançar magia do elemento, cada PM dá +1 na CD.',[U('Poderoso (+1 CD)',1,['spell'],[('cd','1','add')])]),
('Empuxo',27,AE('Afinidade (água ou ar)')+' Flutua em líquidos e tem natação igual ao deslocamento.'),
('Escavador',27,AE('Afinidade (terra)')+' Escavação igual ao deslocamento.'),
('Estabilidade Terrena',27,AE('Afinidade (terra)')+' Bônus em manobras de defesa igual ao círculo máximo.'),
('Escudo Elemental',28,'Ao usar Combate Elemental, bônus na Defesa e resistência igual aos PM gastos por 1 rodada; com magia do elemento no turno, RD igual ao dobro do círculo.'),
('Pacto Cooperativo',28,AE('Pacto Elemental')+' 1/rodada, ordena o guia como ação livre; o guia flanqueia um inimigo por rodada.'),
('Familiar Elemental',28,'Recebe um familiar arcano elemental da sua Afinidade.'),
('Pacto Elemental',28,AE('6º nível')+' Vínculo com um guia elemental (parceiro). Invocar: expressão natural, movimento e 2 PM, até o fim da cena; +1 PM veterano (7º), +2 PM mestre (15º). Ordens: movimento. Teste do guia: Sab + círculo máximo (+2 por patamar do guia no que é da natureza dele).',[U('Invocar iniciante',2),U('Invocar veterano',3),U('Invocar mestre',4)]),
('Flagelo Elemental',28,'Em crítico, o dado extra do Combate Elemental multiplica; com magia de 4º ou 5º círculo do elemento no turno, +1 no multiplicador.'),
('Frenesi Elemental',28,'1/rodada, em crítico corpo a corpo, 2 PM para lançar magia do elemento sem aprimoramentos.',[U('Frenesi Elemental',2)]),
('Hidratação',28,AE('Afinidade (água)')+' Ao lançar encantamento ou dano de frio, cada PM cura 5 PV.',[U('Hidratação (por PM)',1,['spell'])]),
('Oito Nuvens',28,AE('Afinidade (ar)')+' Ao lançar ilusão ou eletricidade, movimento: cada PM cria uma nuvem (+1 Defesa, máx. 8); com 5 ou mais, camuflagem. Um ataque errado desfaz uma.',[U('Nuvem (+1 Defesa)',1,(),[('system.attributes.defesa.bonus',1,'add')])]),
('Pacto Hábil',28,AE('Pacto Elemental')+' Guia +2 nos testes (+1 por patamar acima de iniciante).'),
('Perícia Mística',28,'+2 na perícia da Afinidade (+1 por patamar acima de iniciante).'),
('Propulsão',28,AE('Afinidade (ar ou fogo)')+' 1 PM: voo 12m, caindo se não terminar apoiado. No 10º, aprende Voo.',[U('Propulsão',1)]),
('Resistência Tenebrosa',28,AE('Afinidade (trevas)')+' 1 PM: bônus em teste de resistência igual ao círculo máximo.',[U('Resistência Tenebrosa',1,['skill'])]),
('Supernova',29,AE('Afinidade (fogo)')+' Em magia instantânea de fogo, perca PV (até 5 x círculo máximo): +1d12 por 5 PV.'),
('Sustento Primordial',29,'Descansando junto do elemento (Grande), descanso um passo melhor.'),
('Visão Noturna',29,AE('Afinidade (trevas)')+' Visão na penumbra; se já tiver, no escuro; se já tiver ambas, camuflagem contra você falha 10 pontos percentuais menos.'),
('Corpo Elemental',26,'1/cena, movimento: PV temporários = 5 x círculo máximo (dobro tocando o elemento).')]
for x in P: pw(x[0],x[1],p(x[2]),FC+' — Poderes','classe',CLS,x[3] if len(x)>3 else ())
def guia(el,ini,pg,ordens,fx): make('parc',f'Guia Elemental: {el} (Parceiro)',pg,'Guias Elementais',p(f'Guia de Pacto Elemental: atua como parceiro iniciante ({ini}), ou veterano e mestre conforme a invocação.',*ordens,'Ordens usam ação de movimento; bônus acumulam com os do guia.'),fx,tipo='geral',subtipo='Parceiros')
guia('Água','assassino, perseguidor ou vigilante',31,['Bolha: raio Sab x3 m com ar, até o fim da cena; move 9m de natação (+3m por PM).','Escudo Hídrico: +2 na Defesa; 1 PM para empurrar quem acertar corpo a corpo.','Jato (1 PM): 3d6 de impacto (+1d6 por patamar) e caído (Fort), ou empurra voluntário 6m.'],[U('Jato Hidráulico',1),U('Escudo Hídrico',0,(),[('system.attributes.defesa.bonus',2,'add')])])
guia('Ar','ajudante, guardião ou médico',31,['Barreira Eólica: camuflagem contra ataques à distância e +2 em Reflexos.','Bons Ventos: reação, Queda Suave em você.','Planar (2 PM): voo 12m por uma rodada.'],[U('Planar',2),U('Barreira Eólica',0,(),sk(('refl',),2))])
guia('Fogo','atirador, combatente ou fortão',31,['Aura de Calor: inimigos que terminem o turno adjacentes sofrem 2d6+2 de fogo.','Chicote (2 PM): 4d6 de fogo em alcance curto (Ref metade).','Labareda Propulsora: +10 em Atletismo para correr e saltar.'],[U('Chicote de Chamas',2)])
guia('Luz','guardião, médico ou vigilante',32,['Brilhar: ilumina e ofusca uma criatura (Von evita).','Curar (2 PM): 4d8 PV.','Cegar: cego por 1 rodada, 1/cena (Von evita).'],[U('Curar 4d8',2)])
guia('Terra','combatente, guardião ou montaria',32,['Arremesso de Rocha (2 PM): 5d6 de impacto em alcance médio (Ref evita).','Muralha: RD 10 contra corte, impacto e perfuração.','Tunelar: escalada 12m ou escavar 9m.'],[U('Arremesso de Rocha',2)])
guia('Trevas','assassino, magivocador ou perseguidor',32,['Manto Sombrio: +10 em Furtividade para se esconder.','Tentáculo Obscuro (2 PM): agarra em alcance médio.','Apavorar: abalado (Von evita).'],[U('Tentáculo Obscuro',2)])
make('magia','Controlar Ar',33,'Magias',p('Divina 2 (transmutação). Padrão; alcance médio; cena.','<strong>Ascender:</strong> ergue alvo Médio (movimento: até 6m por rodada, máx. 30m), que fica vulnerável e −2 em ataque; Fort evita. Pode derrubar voadores.','<strong>Sopro:</strong> cone de 4,5m, empurrar com atributo-chave em criaturas Médias ou menores.','<strong>Vento:</strong> cria, aumenta ou reduz área de vento forte.'),
  [U('+2 PM: tamanho maior',2,['spell'])],tipo='div',escola='tra',circulo=2,alcance='medium',alvo='',area='veja texto',efeito='',ativacao={'execucao':'action','custo':3,'qtd':'','condicao':'','special':''},duracao={'value':0,'units':'scene','special':''},resistencia={'pericia':'','atributo':'sab','bonus':0,'txt':'veja texto'})
G='Gêmeo do Trovão'
dist('Comunhão Elétrica (Marca)',35,p('<strong>Admissão:</strong> elo profundo com um elemental.','RD de eletricidade 10 (+5 por poder da distinção) e vulnerabilidade a ácido. CD pode usar o atributo-chave de magias.'),G,[E('Comunhão Elétrica',[('system.tracos.resistencias.eletricidade.bonus',10,'add')])])
dist('Dínamo Vivo',35,p('<strong>Requisitos:</strong> treinado em Reflexos e Vontade.','Movimento: cada PM gera uma carga (máx. poderes + Con). Armas naturais ou de metal: +1 de eletricidade por carga. Ação padrão: raio em linha de 30m, 1d6 por carga e ofuscado 1d4 rodadas (Ref metade).'),G,[U('Gerar carga (por PM)',1)])
dist('Atração e Repulsão',37,p('<strong>Requisito:</strong> Dínamo Vivo.','Com carga, movimento e 1 PM: move metal ou criatura com metal em alcance curto (+1 PM para quem tem ferro no sangue). Padrão e cargas: onda de 1d6 e 1,5m de empurrão por carga (Ref).'),G,[U('Atrair ou repelir',1)])
dist('Escudo Cintilante',37,p('<strong>Requisito:</strong> Dínamo Vivo.','+1 PM em Dínamo Vivo: +1 na Defesa por carga; quem o acerta fica ofuscado 1d4 rodadas (Fort) e você ganha uma carga. Livre: cada carga vira 5 PV temporários.'),G,[U('Campo de força',1)])
dist('Salto Trovejante',37,p('<strong>Requisito:</strong> Atração e Repulsão.','+1,5m de deslocamento por carga; 1 PM para voar 9m como ação livre. Uma carga na decolagem ou pouso atordoa a 1,5m (Fort, 1/cena).'),G,[U('Voar 9m',1)])
dist('Super Choque',37,p('<strong>Requisitos:</strong> Escudo Cintilante e Salto Trovejante.','Raios causam 1d12 por carga (+1 PM ignora redução); críticos atordoam (Fort, 1/cena); gera cargas como ação livre 1/rodada.'),G)
R='Retalhador Panzajiri'
dist('Instinto Assassino (Marca)',40,p('<strong>Admissão:</strong> treino com um retalhador e ritual de meditação.','+2 em Furtividade e no dano corpo a corpo de corte, +1 a cada dois poderes.'),R,[E('Instinto Assassino',sk(('furt',),2))])
dist('Talho Tenebroso',40,p('<strong>Requisitos:</strong> arma de corte marcial, treinado em Furtividade e Luta.','1 PM: +1d8 de trevas (multiplica em crítico; sobe um passo a cada dois poderes); o alvo não cura PV por 1 rodada.'),R,[U('Talho Tenebroso',1,['attack'],[('dano','1d8','add')])])
dist('Ardil da Lâmina',40,p('<strong>Requisito:</strong> Talho Tenebroso.','Crítico ou acerto em desprevenido com corte: camuflagem leve contra o alvo até seu próximo turno.'),R)
dist('Cortar Almas',40,p('<strong>Requisito:</strong> Talho Tenebroso.','O talho ignora redução e imunidade a corte e trevas (salvo alvo imune a ambos); crítico ou abate dá 1 PM temporário por poder.'),R)
dist('Mortalha Afiada',40,p('<strong>Requisito:</strong> Talho Tenebroso.','Alvo de ataque, 1 PM: camuflagem leve (ou total). Se errar, sofre o dano extra do talho.'),R,[U('Mortalha',1)])
dist('Passo Instantâneo',40,p('<strong>Requisitos:</strong> treinado em Acrobacia, Ardil da Lâmina.','+3m e +2 em Acrobacia; ao mover mais de 6m, 1 PM para fintar livre com Furtividade um inimigo em raio de 9m.'),R,[E('Passo Instantâneo',sk(('acro',),2)),U('Finta livre',1)])
S='Senhor das Chamas'
dist('Abraço da Chama (Marca)',41,p('<strong>Admissão:</strong> treino em clima extremo e provações em Pyra.','RD de fogo 10 (+5 por poder) e vulnerabilidade a frio. CD pode usar o atributo-chave de magias.'),S,[E('Abraço da Chama',[('system.tracos.resistencias.fogo.bonus',10,'add')])])
dist('Labaredas',43,p('<strong>Requisitos:</strong> treinado em Fortitude e Sobrevivência.','1 PM: encanto flamejante em armas e desarmado na cena; o dado de labareda (d6) sobe um passo a cada dois outros poderes. Ao agredir, 1 PM para rajadas (alcance curto, dois dados). Movimento: cauteriza sangramento.'),S,[U('Armas flamejantes',1,['damage'],[('dano','1d6','add')]),U('Rajadas de fogo',1,['attack'])])
dist('Contos nas Cinzas',43,p('<strong>Requisito:</strong> Labaredas.','Augúrio como magia simulada; com cinco poderes, Lendas e Histórias. Se já as conhecer, −1 PM.'),S)
dist('Em Chamas',43,p('<strong>Requisito:</strong> Labaredas.','Movimento e 2 PM: envolto em chamas na cena, voo igual ao deslocamento, rerrola 1 e 2 no dado de labareda; quem começa o turno a 1,5m sofre o dado e fica em chamas (Ref).'),S,[U('Imolar',2)])
dist('Moldar Fogo',43,p('<strong>Requisito:</strong> Labaredas.','Explosão de Chamas e Bola de Fogo como magias simuladas; com cinco poderes, Muralha Elemental (fogo). Se já as conhecer, −1 PM.'),S)
dist('Obliterar',43,p('<strong>Requisito:</strong> Labaredas.','Cada PM dá um dado extra de fogo (máx. poderes da distinção); +1 PM ignora redução e +3 PM ignora imunidade.'),S,[U('Obliterar (por PM)',1,['damage'])])

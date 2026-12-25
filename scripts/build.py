import json,glob,copy,hashlib,os,shutil
SYS=os.environ.get('T20_PACKS','/tmp/sys')
OUT='packs-src/itens-db'; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
def nid(s):
    n=int(hashlib.sha256(s.encode()).hexdigest(),16); a='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
    r=''
    for _ in range(16): n,m=divmod(n,62); r+=a[m]
    return r
def load(pat,**flt):
    for f in sorted(glob.glob(SYS+'/'+pat,recursive=True)):
        d=json.load(open(f))
        if all(d.get('system',{}).get(k)==v for k,v in flt.items()) and d.get('type') not in (None,'Item'): return d
    raise SystemExit('sem modelo '+pat+str(flt))
T={'poder':load('poderes/**/poder_Sortudo_*.json'),
   'acess':load('equipamentos-magicos/**/equipamento_Anel_Refletor_*.json'),
   'ferr':load('equipamentos/**/equipamento_Sela_*.json'),
   'esot':load('equipamentos/**/equipamento_Costela_de_Lich_*.json'),
   'cons':load('equipamentos/**/consumivel_Couro_de_Dragao_*.json'),
   'magia':load('magias/Universal*/**/magia_*.json'),
   'parc':load('parceiros/*.json')}
folders={}
ED='228'
def mkf(key,name,parent,sort):
    if key not in folders:
        i=nid('f'+key); folders[key]={'_id':i,'name':name,'type':'Item','folder':parent,'sorting':'m','sort':sort,'color':None,'flags':{},'_key':'!folders!'+i}
    return folders[key]['_id']
def folder(cat,i=0):
    top=mkf(ED,f'Dragão Brasil {ED}',None,int(ED))
    return mkf(ED+cat,cat,top,len(folders))
def effect(item,name,changes,desc='',onuse=False,cost=0,aumenta=False,types=None,off=False):
    e=nid(item+name)
    if onuse and types is not None: types=list(dict.fromkeys('attack' if t=='damage' else t for t in types)) or ['self']
    return {'_id':e,'name':name,'type':'base','img':'icons/svg/upgrade.svg','transfer':not onuse,'disabled':onuse or off,
      'system':{'changes':[{'key':k,'value':v,'type':t,'phase':'initial','priority':None} for k,v,t in changes],'onuse':onuse,
      'abilityUse':{'description':'','automatic':False,'aumenta':aumenta,'custo':cost,'names':[],'types':types if types is not None else (['self'] if onuse else [])}},
      'description':desc,'statuses':[],'flags':{},'_key':f'!items.effects!{item}.{e}'}
def make(tpl,name,page,fold,desc,effects=(),img=None,keep_rolls=False,idname=None,**system):
    d=copy.deepcopy(T[tpl] if isinstance(tpl,str) else tpl); i=nid(ED+(idname or {'Comunhão Suprema (Místico)':'Comunhão Suprema'}.get(name,name)))
    for k in ('_stats','ownership','prototypeToken'): d.pop(k,None)
    d.update(_id=i,name=name,folder=folder(fold),_key='!items!'+i,flags={})
    if img: d['img']=img
    s=d['system']; s['description']={'value':desc,'unidentified':''}; s['source']=f'Dragão Brasil {ED}, p. {page}'
    if not keep_rolls: s['rolls']=[]
    for k,v in system.items(): s[k]=v
    d['effects']=[effect(i,*e[0],**e[1]) for e in effects]
    json.dump(d,open(f'{OUT}/{i}.json','w'),ensure_ascii=False,indent=1)
def p(*t): return ''.join(f'<p>{x}</p>' for x in t)
def E(name,changes,**kw): return ((name,changes),kw)
MAG='Itens mágicos'; GER='Itens gerais'; POD='Poderes'; PAR='Parceiros'; MGC='Magias'; ARM='Arma Silente'
def acc(n,pg,preco,desc,fx=()): make('acess',n,pg,MAG,desc,fx,preco=preco,tipo='acessorio')

acc('Chave Mestra',15,25500,p('Acessório médio. Abre fechaduras com sucesso automático em Ladinagem.','Nas mãos de quem não é do Claviculário nem devoto de Sszzaas, vira pó depois do primeiro uso.'))
acc('Bilhete de Valluk Delsori',16,300,p('Item mágico de uso único, obtido ao assistir cinco apresentações seguidas da companhia.','Ao rasgar o bilhete, você assume a aparência de uma grande figura de Arton, com um detalhe diferente do original. Funciona como Disfarce Ilusório com o aprimoramento de +20 em Enganação e duração de 1 dia.'))
acc('Máscara do Sol Dourado',17,9000,p('Acessório menor. Enquanto seguir as Obrigações &amp; Restrições de Azgher, você recebe +10 em Ladinagem.','A máscara é chamativa: −2 em Furtividade.'),
 [E('Máscara do Sol Dourado',[('system.pericias.ladi.outros',10,'add'),('system.pericias.furt.outros',-2,'add')])])
acc('Pingente Rubro',18,3000,p('Acessório menor. Enquanto seguir as Obrigações &amp; Restrições de Aharadak (sendo devoto ou não), a perda de PM por efeitos lefeu e da Tormenta diminui em 1 PM por patamar.'))
acc('Âncora Naufragista',22,3000,p('Acessório menor. Enquanto seguir as Obrigações &amp; Restrições de Oceano, ofereça à água do mar um item de T$ 100 ou mais e escolha um benefício por 1 dia:','• deslocamento de natação igual ao terrestre;<br>• +5 em Pilotagem;<br>• resistência a frio e eletricidade 10.','Se recuperar o tributo, o item perde os efeitos e evapora como água do mar.'))
acc('Bússola das Lágrimas',28,3500,p('Acessório menor. Empunhada em uma mão, dá sucesso automático em Misticismo para detectar magia, mesmo sem treinamento na perícia.'))
acc('Corso Sombrio',29,2500,p('Acessório menor. Enquanto seguir as Obrigações &amp; Restrições de Tenebra, vale como carta de corso comum: permite usar armas de fogo no Reinado.','Se as obrigações forem violadas, vira um corvo mágico que denuncia você à autoridade do Reinado mais próxima.'))

make('esot','Alma de Dragão',20,GER,p('Item esotérico: pedra translúcida em forma de escama.','Ao sofrer dano de luz, ácido, trevas, fogo, frio ou eletricidade, você pode usar uma reação para reduzir o dano em um dado. A pedra armazena a energia.','Ao lançar uma magia do mesmo tipo de dano, pode descarregar a energia (ação livre) para aumentar o dano em um dado. Depois precisa armazenar de novo.'),preco=250)
make('ferr','Cítola da Paz',25,GER,p('Instrumento musical (ferramenta). Enquanto seguir as Obrigações &amp; Restrições de Marah, Inspiração e músicas de bardo custam −1 PM, e você recebe +5 em testes de perícia para mudar atitude.'),preco=175)
make('esot','Rosário da Vida',27,GER,p('Item esotérico. Empunhado por quem segue as Obrigações &amp; Restrições de Lena, aumenta a cura mágica de luz em um dado do mesmo tipo por patamar de personagem.'),preco=750)
make('cons','Bomba de Tinta',31,GER,p('Preparado alquímico. Segue as regras da bomba (Tormenta20, p. 180), mas não causa dano.','Cria uma esfera de 6m de raio com o efeito de Área Escorregadia até o fim da cena.','Quem estiver na área na explosão também fica lento (Reflexos CD Des evita). Uma ação de movimento e um teste de Força (CD Des) recuperam da condição.'),preco=35,tipo='alchemy')

def poder(n,pg,tipo,sub,desc,fx=()): make('poder',n,pg,POD,desc,fx,tipo=tipo,subtipo=sub)
poder('Certificado de Conclusão',13,'geral','Destino',p('<strong>Pré-requisito:</strong> passar um mês estudando na Caravana das Três Chamas (única forma de obter).','Você recebe +1 PM e pode lançar uma magia à escolha (Inteligência): Alarme, Aviso, Criar Elementos ou Luz, sem aprimoramentos.','Se aprender essa magia de novo, o custo diminui em 1 PM e você pode aplicar aprimoramentos.'),
 [E('Certificado de Conclusão (+1 PM)',[('system.attributes.pm.bonus.total',1,'add')])])
poder('Percepção de Masmorra',26,'concedido','Trapaça',p('Poder concedido de Hyninn. Uma vez por cena, sucesso automático em um teste de Investigação para encontrar armadilhas no subterrâneo ou em masmorras.'))
poder('Previdência da Vigília',30,'geral','Destino',p('<strong>Pré-requisito:</strong> contribuir com a Vigília das Segundas Chances ou jurar a Thyatis (seguindo suas Obrigações &amp; Restrições).','Você recebe Dom da Imortalidade (Tormenta20, p. 133), mas só pode usá-lo na primeira vez que morrer na campanha.'))

def use(name,cost,desc,types=(),changes=()):
    a=E(name,list(changes),onuse=True,cost=cost,desc=desc)
    a[1]['types']=list(types); return a
def lvl(name,changes,desc):
    return E(name,changes,desc=desc,off=True)
def parc(n,pg,sub,desc,fx=()): make('parc',n,pg,PAR,desc,fx,tipo='geral',subtipo='Parceiros')
parc('Reabilitador (Parceiro)',14,'',p('Parceiro especial, contratado na Casa dos Desgarrados por T$ 1.000; acompanha o grupo até o fim da aventura.','Em uma cena escolhida pelos jogadores, todos os modificadores passam a ser iguais à média dos modificadores das criaturas presentes. Ao fim da cena, ele vai embora.'))
parc('Allihennali (Parceiro)',19,'',p('<strong>Iniciante:</strong> uma vez por rodada, gaste 1 PM para curar 2d6 PV de uma criatura em alcance curto.','<strong>Veterano:</strong> também reduz em 2 PM o custo de magias que geram efeitos mágicos de cura.','<strong>Mestre:</strong> também pode gastar 3 PM para curar 6d6 PV.'),[use('Iniciante — curar 2d6 PV',1,'<p>Uma vez por rodada, cura 2d6 PV de uma criatura em alcance curto.</p>'),
 use('Veterano — magia de cura (−2 PM)',-2,'<p>Reduz em 2 PM o custo de magias que geram cura.</p>',['spell']),
 use('Mestre — curar 6d6 PV',3,'<p>Cura 6d6 PV de uma criatura em alcance curto.</p>')])
parc('Guaxininjas (Parceiro)',21,'',p('Parceiro capanga especial. Uma vez por aventura, gaste uma ação de movimento e 2 PM para chamar 1d4+1 guaxininjas em espaços desocupados em alcance curto.','Deslocamento 9m, Defesa 17, dano 1d4 de corte, Ataque Furtivo +1d6. Somem ao morrer ou no fim da cena (capangas: Heróis de Arton, p. 240).'),[use('Chamar guaxininjas',2,'<p>Ação de movimento: chama 1d4+1 guaxininjas em alcance curto. Uma vez por aventura.</p>')])

make('magia','Memorizar Conhecimento',24,MGC,p('Universal 2 (adivinhação). Execução padrão; alcance pessoal; alvo você; duração permanente até ser descarregada.','Grava na mente os detalhes de uma cena: +5 em testes ligados a informações dela (o mestre decide se o bônus se aplica).','Máximo de memórias: 1 por patamar + atributo-chave. No limite, é preciso esquecer uma antes de gravar outra.'),
 [E('Memorizar Conhecimento (+10)',[],onuse=True,cost=3,desc='<p>Muda o bônus em testes para +10. Requer 4º círculo.</p>')],
 tipo='uni',escola='adv',circulo=2,alcance='self',alvo='você',area='',efeito='',
 ativacao={'execucao':'action','custo':3,'qtd':'','condicao':'','special':''},
 duracao={'value':0,'units':'perm','special':'até ser descarregada'},
 resistencia={'pericia':'','atributo':'int','bonus':0,'txt':''})

arco=load('equipamentos/**/arma_Arco_longo_*.json')
make(arco,'Arco dos Arautos',12,MAG,p('Arma específica média: arco longo cruel preciso caçador.','Você recebe Marca da Presa (caçador), usável só com esta arma. Se já a possui, o custo com esta arma diminui em 1 PM.','<em>Aplique os encantos arrastando-os do compêndio de efeitos do sistema.</em>'),keep_rolls=True,preco=39100)
for arq,nome in [('Alabarda','Alabarda'),('Azagaia','Azagaia'),('Lanca','Lança'),('Lanca_montada','Lança montada'),('Pique','Pique')]:
    f=glob.glob(SYS+f'/equipamentos/Armas*/**/arma_{arq}_{"?"*16}.json',recursive=True)[0]
    make(json.load(open(f)),f'Arma Silente ({nome})',23,ARM,p('Arma específica menor: certeira, equilibrada, formidável, de adamante.','+5 em Conhecimento, Guerra e Nobreza em testes para perpetuar a guerra.','<em>Aplique material e encantos arrastando-os do compêndio de efeitos do sistema.</em>'),keep_rolls=True,preco=31000)
for arq in ('fvtt-Item-lanca-de-falange-ql6ec9joLZVfa9v9','fvtt-Item-machado-de-haste-4SQG5z1jwGLDROaP'):
    b=json.load(open(f'scripts/{arq}.json'))
    make(b,f'Arma Silente ({b["name"]})',23,ARM,p('Arma específica menor: certeira, equilibrada, formidável, de adamante.','+5 em Conhecimento, Guerra e Nobreza em testes para perpetuar a guerra.','<em>Aplique material e encantos arrastando-os do compêndio de efeitos do sistema.</em>'),keep_rolls=True,preco=31000)

ED='229'
def sk(keys,v): return [(f'system.pericias.{k}.outros',v,'add') for k in keys]
RES=('fort','refl','vont'); NIV=('Iniciante','Veterano','Mestre')
def esp(*t): return p('Parceiro especial.',*[f'<strong>{n}:</strong> {x}' for n,x in zip(NIV,t)],'<em>Ative na ficha apenas o efeito do nível atual do parceiro.</em>')
parc('Arius Gorgonius (Parceiro)',25,'',esp('+2 em Conhecimento, Nobreza, Misticismo e Religião.','o bônus passa a +3 e vale também para testes de resistência.','o bônus passa a +4 e vale também para rolagens de dano.'),
 [lvl('Iniciante',sk(('conh','nobr','mist','reli'),2),''),lvl('Veterano',sk(('conh','nobr','mist','reli')+RES,3),''),
  lvl('Mestre',sk(('conh','nobr','mist','reli')+RES,4),''),use('Mestre — +4 no dano',0,'',['attack'],[('dano','4','add')])])
parc('Ayla (Parceira)',26,'',esp('+2 em Enganação e Ladinagem; uma vez por aventura, um preparado alquímico de até T$ 150.','o bônus passa a +3; pode receber também uma poção de até T$ 300.','o bônus passa a +4; magias de ilusão custam −1 PM (acumula); preparados e poções mudam 20% de preço a seu favor (30% para itens do encarte Empório Purpúrea).'),
 [lvl('Iniciante',sk(('enga','ladi'),2),''),lvl('Veterano',sk(('enga','ladi'),3),''),lvl('Mestre',sk(('enga','ladi'),4),'')])
def ign(v,rd): return [('system.attributes.defesa.bonus',v,'add'),('system.tracos.resistencias.dano.bonus',rd,'add')]+sk(RES,v)
parc('Ignis (Parceiro)',27,'',esp('+2 na Defesa, testes de resistência e redução de dano.','o bônus passa a +3.','o bônus passa a +5 (RD +10) e um aliado adjacente também recebe os benefícios.'),
 [lvl('Iniciante',ign(2,2),''),lvl('Veterano',ign(3,3),''),lvl('Mestre',ign(5,10),'<p>Vale também para um aliado adjacente.</p>')])
parc('Kiki (Parceira)',28,'',esp('+2 em Atuação, Investigação e Ofício (cozinheiro).','o bônus passa a +3; pode usar Investigação no lugar de Percepção e Intuição.','o bônus passa a +4; usa Inspiração como um bardo do seu nível.'),
 [lvl(n,sk(('atua','inve'),v),'<p>Some o mesmo bônus em Ofício (cozinheiro).</p>') for n,v in zip(NIV,(2,3,4))])
rex=[lvl('Iniciante',sk(('luta',),2),''),lvl('Veterano',sk(('luta','furt','perc'),3),''),lvl('Mestre',sk(('luta','furt','perc'),4),'<p>Você não fica surpreendido nem pode ser flanqueado.</p>'),
     use('Dano extra +1d8',0,'<p>Uma vez por rodada.</p>',['attack'],[('dano','1d8','add')])]
parc('Rexthor (Parceiro)',29,'',esp('+2 em Luta; uma vez por rodada, +1d8 em uma rolagem de dano.','o bônus passa a +3 e vale também para Furtividade e Percepção.','o bônus passa a +4; você não fica surpreendido nem pode ser flanqueado.'),rex)
ED='231'
CLS='Miragem'
def pw(n,pg,desc,tipo='ability',sub=CLS,fx=(),fold='Classe variante Miragem'): make('poder',n,pg,fold,desc,fx,tipo=tipo,subtipo=sub)
cac=load('classes/classe_Cacador_*.json')
make(cac,CLS,13,'Classe variante Miragem',idname='Miragem (DB)',desc=p('Classe variante de caçador. PV como o caçador; 3 PM por nível; proficiências do caçador.','<strong>Perícias:</strong> Luta ou Pontaria, Sobrevivência, mais 4 entre Acrobacia, Atletismo, Fortitude, Furtividade, Guerra, Iniciativa, Intimidação, Luta, Ofício, Percepção, Pontaria e Reflexos.','<strong>Níveis:</strong> 1º Dança da Areia +1d4 e Rastreador; 2º Poder de caçador (e em todos os seguintes); 3º Explorador; 5º Caminho do Explorador e Dança +1d6; 7º Cortina de Poeira; 9º Dança +1d8 e Passo do Deserto; 13º Dança +1d10; 17º Dança +1d12; 20º Mestre do Deserto.','Rastreador, Explorador, Caminho do Explorador e os poderes de caçador vêm da classe Caçador (não pode escolher Escaramuça nem Escaramuça Superior).'),
     pvPorNivel=cac['system']['pvPorNivel'],pmPorNivel=3,pericias={'numero':4,'inatas':'Luta (For) ou Pontaria (Des), Sobrevivência, mais 4 à sua escolha.'})
pw('Dança da Areia',13,p('Gaste 1 PM para dançar: +1d4 no dano com armas contra alvos em alcance curto. A cada quatro níveis, pode gastar +1 PM para subir o dado em um passo.','Termina no fim da cena ou se passar uma rodada sem percorrer 6m sem repetir espaço. Não funciona com armadura pesada nem imóvel.'),
   fx=[use(f'Dança da Areia +{d} ({c} PM)',c,'',['damage'],[('dano',d,'add')]) for c,d in enumerate(('1d4','1d6','1d8','1d10','1d12'),1)])
pw('Cortina de Poeira',14,p('7º nível. Ao usar Dança da Areia, gaste +3 PM para ter camuflagem leve enquanto a dança durar.'),fx=[use('Cortina de Poeira',3,'<p>Camuflagem leve durante a dança.</p>')])
pw('Passo do Deserto',14,p('9º nível. Uma vez por rodada, gaste 3 PM para entrar no solo e sair em espaço desocupado em alcance curto. Os dois pontos precisam ser de solo macio (areia, terra) e conectados.'),fx=[use('Passo do Deserto',3,'')])
pw('Mestre do Deserto',14,p('20º nível. Durante a Dança da Areia, ao sofrer dano gaste 2 PM para ter RD 20 contra ele; ao usar agredir, gaste 2 PM para um ataque adicional.'),fx=[use('RD 20',2,''),use('Ataque adicional',2,'',['attack'])])
pw('Arsenal do Deserto',14,p('+2 no dano com azagaias, cimitarras e lanças, que passam a contar como armas leves.'),'classe',fx=[use('+2 no dano (azagaia, cimitarra, lança)',0,'',['damage'],[('dano','2','add')])])
pw('Escaramuça Distante',14,p('Escaramuça e Dança da Areia funcionam contra alvos em alcance médio.'),'classe')
pw('Passo Duplo',14,p('<strong>Pré-requisito:</strong> Dança da Areia ou Escaramuça, 5º nível de caçador.','Uma vez por rodada, durante uma delas, ao agredir corpo a corpo com arma leve, gaste 2 PM para um ataque adicional.'),'classe',fx=[use('Passo Duplo',2,'',['attack'])])
pw('Passos Precisos',14,p('Durante Escaramuça ou Dança da Areia, +2 na margem de ameaça.'),'classe')
pw('Tesouros da Natureza',14,p('Ao montar acampamento com sucesso em terreno natural, cada personagem acampado recupera 1 PM por patamar seu.'),'classe')
make('poder','Canção da Pedra',12,POD,p('Poder concedido de Allihanna e Megalokk. Apenas druidas.','Use Religião no lugar de Ofício em testes sobre grandes estruturas de pedra (veículos e construções) e no lugar de Pilotagem para conduzir veículos de pedra.','Aprende Transmutar Objetos (só objetos de pedra) e, se lançar magias divinas de 3º círculo, Controlar Terra. Se já as conhecer, o custo diminui em 1 PM.'),tipo='concedido',subtipo='Natureza')
def origem(n,desc,fx=()): make('poder',n,17,'Origens de Halak-Tûr',desc,fx,tipo='origem',subtipo=n)
ORG='Origem regional de Halak-Tûr. Se já for treinado em uma perícia concedida, treine outra perícia de classe.'
origem('Criança do Crepúsculo',p(ORG,'<strong>Benefício:</strong> escolha duas habilidades com custo em PM, uma de dia e outra de noite. Sob luz solar, a de dia custa −1 PM e a outra +1 PM; no escuro, o inverso; no crepúsculo, ambas −1 PM. Uma vez por patamar acima de iniciante, pode trocá-las. Não pode ser escolhida por construtos ou mortos-vivos.','<strong>Itens:</strong> poção de 1º círculo (1 PM).'))
origem('Nascido nas Estepes',p(ORG,'<strong>Benefício:</strong> +2 em Cavalgar e Vontade e no dano com arcos curtos e katanas.','<strong>Itens:</strong> arco curto, cavalo de guerra, 20 flechas, veste de seda.'),[E('Nascido nas Estepes',sk(('cava','vont'),2))])
origem('Nômade Ferani',p(ORG,'<strong>Benefício:</strong> +2 em Fortitude e Furtividade e no dano contra desprevenidos. Atravessa terreno difícil sem perder deslocamento (se já puder, +3m de deslocamento).','<strong>Itens:</strong> lança, manto camuflado (deserto), 10 rações de viagem.'),[E('Nômade Ferani',sk(('fort','furt'),2))])
RAC='Raça Sahiri'
make('poder','Animar Rochas',29,RAC,p('Funciona como Conjurar Monstro, mas exige porção de terra ou rocha equivalente a uma criatura Pequena. Se aprender a magia, o custo diminui em 1 PM.'),tipo='racial',subtipo='Sahiri')
make('poder','Proteção da Terra',29,RAC,p('Ao sofrer dano em contato com terra ou pedra, gaste 1 PM para reduzi-lo em 5.'),[use('Proteção da Terra',1,'<p>Reduz o dano em 5.</p>')],tipo='racial',subtipo='Sahiri')
dah=load('racas/race_Dahllan_*.json')
nomes={}
for f in glob.glob(SYS+'/poderes/**/*.json',recursive=True):
    x=json.load(open(f)); nomes[x.get('_id')]=x.get('name')
gr=copy.deepcopy(dah['system']['grants'])
gr[0]['choices']=[c for c in gr[0]['choices'] if nomes.get(c['uuid'].split('.')[-1]) not in ('Amiga das Plantas','Armadura de Allihanna','Armadura da Natureza')]
gr[0]['choices']+=[{'uuid':f'Compendium.dragao-brasil-t20.itens-db.Item.{nid(ED+n)}'} for n in ('Animar Rochas','Proteção da Terra')]
print('grants Sahiri:',[nomes.get(c['uuid'].split('.')[-1],c['uuid'][-16:]) for c in gr[0]['choices']])
make(dah,'Sahiri',29,RAC,p('Variante de dahllan, filha de anshira. Use as habilidades de dahllan, trocando Amiga das Plantas e Armadura de Allihanna por Animar Rochas e Proteção da Terra.'),grants=gr)
exec(open('scripts/ed232_233.py').read())
exec(open('scripts/ed234.py').read())
for f in glob.glob(OUT+'/*.json'):
    d=json.load(open(f))
    if d.get('type')=='poder' and d.get('system',{}).get('subtipo')=='Parceiros' and d.get('effects'):
        for e in d['effects']: e['flags']={'tormenta20':{'fonte':'parceiro'}}
        json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
for f in glob.glob(OUT+'/*.json'):
    d=json.load(open(f))
    for n in ('Arius','Ayla','Ignis','Kiki','Rexthor'):
        if d['name'].startswith(n) and d['name'].endswith(('(Parceiro)','(Parceira)')):
            d['img']=f'modules/dragao-brasil-t20/assets/parceiros/{n.lower()}.webp'
            json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
for f in folders.values(): json.dump(f,open(f'{OUT}/folder_{f["_id"]}.json','w'),ensure_ascii=False,indent=1)
print(len(glob.glob(OUT+'/*.json'))-len(folders),'itens;',len(folders),'pastas')

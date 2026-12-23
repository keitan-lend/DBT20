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
def folder(n,i):
    if n not in folders:
        folders[n]={'_id':nid('f'+n),'name':n,'type':'Item','folder':None,'sorting':'a','sort':i*100,'color':None,'flags':{},'_key':'!folders!'+nid('f'+n)}
    return folders[n]['_id']
def effect(item,name,changes,desc='',onuse=False,cost=0,aumenta=False):
    e=nid(item+name)
    return {'_id':e,'name':name,'type':'base','img':'icons/svg/upgrade.svg','transfer':not onuse,'disabled':onuse,
      'system':{'changes':[{'key':k,'value':v,'type':t,'phase':'initial','priority':None} for k,v,t in changes],'onuse':onuse,
      'abilityUse':{'description':'','automatic':False,'aumenta':aumenta,'custo':cost,'names':[],'types':['self'] if onuse else []}},
      'description':desc,'statuses':[],'flags':{},'_key':f'!items.effects!{item}.{e}'}
def make(tpl,name,page,fold,desc,effects=(),img=None,keep_rolls=False,**system):
    d=copy.deepcopy(T[tpl] if isinstance(tpl,str) else tpl); i=nid('228'+name)
    for k in ('_stats','ownership','prototypeToken'): d.pop(k,None)
    d.update(_id=i,name=name,folder=folder(fold,len(folders)),_key='!items!'+i,flags={})
    if img: d['img']=img
    s=d['system']; s['description']={'value':desc,'unidentified':''}; s['source']=f'Dragão Brasil 228, p. {page}'
    if not keep_rolls: s['rolls']=[]
    for k,v in system.items(): s[k]=v
    d['effects']=[effect(i,*e[0],**e[1]) for e in effects]
    json.dump(d,open(f'{OUT}/{i}.json','w'),ensure_ascii=False,indent=1)
def p(*t): return ''.join(f'<p>{x}</p>' for x in t)
def E(name,changes,**kw): return ((name,changes),kw)
MAG='DB 228 - Itens mágicos'; GER='DB 228 - Itens gerais'; POD='DB 228 - Poderes'; PAR='DB 228 - Parceiros'; MGC='DB 228 - Magias'; ARM='DB 228 - Arma Silente'
def acc(n,pg,preco,desc,fx=()): make('acess',n,pg,MAG,desc,fx,preco=preco,tipo='acessorio')

acc('Chave Mestra',15,25500,p('Acessório médio. Abre fechaduras com sucesso automático em Ladinagem.','Nas mãos de quem não é do Claviculário nem devoto de Sszzaas, vira pó depois do primeiro uso.'))
acc('Bilhete de Valluk Delsori',16,300,p('Item mágico de uso único, obtido ao assistir cinco apresentações seguidas da companhia.','Ao rasgar o bilhete, você assume a aparência de uma grande figura de Arton, com um detalhe diferente do original. Funciona como Disfarce Ilusório com o aprimoramento de +20 em Enganação e duração de 1 dia.'))
acc('Máscara do Sol Dourado',17,9000,p('Acessório menor. Enquanto seguir as Obrigações &amp; Restrições de Azgher, você recebe +10 em Ladinagem.','A máscara é chamativa: −2 em Furtividade.'),
 [E('Máscara do Sol Dourado',[('system.pericias.ladi.bonus',10,'add'),('system.pericias.furt.bonus',-2,'add')])])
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

def parc(n,pg,sub,desc): make('parc',n,pg,PAR,desc,tipo='geral',subtipo='Parceiros')
parc('Reabilitador (Parceiro)',14,'',p('Parceiro especial, contratado na Casa dos Desgarrados por T$ 1.000; acompanha o grupo até o fim da aventura.','Em uma cena escolhida pelos jogadores, todos os modificadores passam a ser iguais à média dos modificadores das criaturas presentes. Ao fim da cena, ele vai embora.'))
parc('Allihennali (Parceiro)',19,'',p('<strong>Iniciante:</strong> uma vez por rodada, gaste 1 PM para curar 2d6 PV de uma criatura em alcance curto.','<strong>Veterano:</strong> também reduz em 2 PM o custo de magias que geram efeitos mágicos de cura.','<strong>Mestre:</strong> também pode gastar 3 PM para curar 6d6 PV.'))
parc('Guaxininjas (Parceiro)',21,'',p('Parceiro capanga especial. Uma vez por aventura, gaste uma ação de movimento e 2 PM para chamar 1d4+1 guaxininjas em espaços desocupados em alcance curto.','Deslocamento 9m, Defesa 17, dano 1d4 de corte, Ataque Furtivo +1d6. Somem ao morrer ou no fim da cena (capangas: Heróis de Arton, p. 240).'))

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
for f in folders.values(): json.dump(f,open(f'{OUT}/folder_{f["_id"]}.json','w'),ensure_ascii=False,indent=1)
print(len(glob.glob(OUT+'/*.json'))-len(folders),'itens;',len(folders),'pastas')

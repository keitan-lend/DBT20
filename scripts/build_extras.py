import json,glob,copy,os,shutil,hashlib,subprocess,sys
from PIL import Image
SYS=os.environ.get('T20_PACKS','/tmp/sys'); UP=os.environ.get('DB_UPLOADS','/mnt/user-data/uploads')
exec(open('scripts/build.py').read().split("def load(")[0].split("OUT=")[0])
def nid(s):
    n=int(hashlib.sha256(s.encode()).hexdigest(),16); a='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'; r=''
    for _ in range(16): n,m=divmod(n,62); r+=a[m]
    return r
MOD='modules/dragao-brasil-t20'
STATS={'coreVersion':'14.370','systemId':'tormenta20','systemVersion':'1.6.7'}
def save(pack,d):
    os.makedirs(f'packs-src/{pack}',exist_ok=True)
    json.dump(d,open(f'packs-src/{pack}/{d["_id"]}.json','w'),ensure_ascii=False,indent=1)
for x in ('criaturas-db','diarios-db','mapas-db','edicoes-db'): shutil.rmtree('packs-src/'+x,ignore_errors=True)
os.makedirs('assets/capas',exist_ok=True); os.makedirs('assets/mapas',exist_ok=True)
for e in range(228,235):
    Image.open(f'{UP}/DB_{e}_-_Wallpaper_Desktop.jpg').convert('RGB').save(f'assets/capas/db-{e}.webp',quality=85)
# ---------- criaturas
T=json.load(open(glob.glob(SYS+'/ameacas/**/npc_LoboCrocodilo_*.json',recursive=True)[0]))
ARMA=next(i for i in T['items'] if i['type']=='arma'); HAB=next(i for i in T['items'] if i['type']=='poder')
SK={'acro':'des','atle':'for','furt':'des','inic':'des','inti':'car','perc':'sab','fort':'con','refl':'des','vont':'sab','luta':'for','pont':'des','cava':'des','guer':'int','ades':'car','dipl':'car','intu':'sab','mist':'int','reli':'sab','sobr':'sab','atua':'car','enga':'car','ladi':'des','pilo':'des','inve':'int','conh':'int','intu':'sab'}
ACT={'Livre':'free','Padrão':'action','Movimento':'move','Completa':'full','Reação':'reaction'}
def actor(ed,page,name,nd,tipo,tam,sk,defesa,pv,mov,attrs,atks,habs,tes,sentidos=(),imune=(),rd={},ic=''):
    d=copy.deepcopy(T); i=nid(ed+'npc'+name)
    for k in ('_stats','ownership','folder'): d.pop(k,None)
    d.update(_id=i,name=name,flags={},effects=[],_key='!actors!'+i,folder=None)
    s=d['system']; a=dict(zip(('for','des','con','int','sab','car'),attrs))
    for k,v in a.items(): s['atributos'][k]['base']=v or 0
    s['attributes']['pv'].update(value=pv,max=pv); s['attributes']['defesa']['base']=defesa; s['attributes']['defesa']['outros']=0
    s['attributes']['nd']=str(nd); s['attributes']['nivel']['value']=nd
    for k,m in s['attributes']['movement'].items():
        if isinstance(m,dict): m['base']=mov.get(k,0)
    s['attributes']['sentidos']={'value':list(sentidos),'custom':''}
    s['detalhes'].update(tipo=tipo,tesouro=tes,biography={'value':f'<p>Dragão Brasil {ed}, p. {page}.</p>','public':''},
        ataquescac=', '.join(f'{n} +{b} ({dm})' for n,b,dm,*_ in atks))
    s['tracos']['tamanho']=tam
    for r in s['tracos']['resistencias'].values(): r.update(value=0,base=0,imunidade=False)
    for k,v in rd.items(): s['tracos']['resistencias'][k].update(value=v,base=v)
    for k in imune: s['tracos']['resistencias'][k]['imunidade']=True
    s['tracos']['ic']={'value':[],'custom':ic}
    meio=nd//2; tr=6 if nd>14 else 4 if nd>6 else 2
    sk=dict(sk); 
    if atks: sk['luta']=atks[0][1]
    for k,v in s['pericias'].items(): v.update(outros=0,treinado=False)
    for k,val in sk.items():
        base=meio+(a[SK[k]] or 0); ct=base+tr; t=abs(ct-val)<abs(base-val) or val==ct
        s['pericias'][k].update(treinado=t,outros=val-(ct if t else base))
    mod={'min':5,'peq':2,'med':0,'gra':-2,'eno':-5,'col':-10}[tam]
    furt=s['pericias']['furt']; furt['size']=True
    if 'furt' in sk: furt['outros']-=mod
    items=[]
    for n,b,dm,tp,cm,cx in atks:
        w=copy.deepcopy(ARMA); w.update(name=n,_id=nid(i+n))
        w['system']['rolls'][0]['parts'][2][0]=str(b-atks[0][1])
        w['system']['rolls'][1]['parts']=[[dm,tp,''],['','','']]
        if name=='Ankthyr': w['system']['rolls'][1]['parts']=[['4d12+24',tp,''],['4d8','acido','']]
        w['system'].update(criticoM=cm,criticoX=cx); w['system'].pop('source',None)
        items.append(w)
    for n,ex,desc in habs:
        h=copy.deepcopy(HAB); h.update(name=n,_id=nid(i+n),img='icons/svg/aura.svg')
        h['system']['description']={'value':f'<p>{desc}</p>','unidentified':''}
        h['system']['ativacao']['execucao']=ACT.get(ex,''); h['system']['source']=f'Dragão Brasil {ed}, p. {page}'
        items.append(h)
    for it in items:
        it.pop('_stats',None); it.pop('ownership',None); it['folder']=None; it['effects']=[]
        it['_key']=f'!actors.items!{i}.{it["_id"]}'
    d['items']=items
    d.setdefault('prototypeToken',{}).update(name=name,width={'gra':2,'eno':3}.get(tam,1),height={'gra':2,'eno':3}.get(tam,1))
    save('criaturas-db',d); return ed,d
A=[
actor('228',46,'Slark',1,'hum','med',{'inic':7,'perc':4,'fort':10,'refl':1,'vont':5,'furt':8},15,9,{'walk':6,'climb':6},(-1,3,2,-1,1,-2),
 [('Garras',11,'2d6+9','corte',19,3)],[('Sensibilidade a Luz','','Sensível à luz.'),('Queda Livre','Completa','Em terreno elevado, cai sobre uma criatura e ataca com as garras (+2 no ataque); contra surpreendida, +2d6 de dano.'),('Saliva','Padrão','Cospe em uma criatura em alcance curto: cega por 1 rodada e apaga a fonte de luz mundana que empunha (Ref CD 14 evita).')],'Nenhum.',['escuro'],rd={'acido':5}),
actor('228',46,'Enxame Cáustico',4,'ani','gra',{'inic':3,'perc':2,'fort':16,'refl':4,'vont':10},23,140,{'walk':9,'burrow':6},(3,1,2,-5,-2,-4),[],
 [('Enxame','','Pode entrar no espaço de um personagem; no fim do turno causa 3d8 de ácido a quem estiver nele. Imune a manobras e a efeitos sem dano em um só alvo; sofre +50% de efeitos de área e metade do dano de armas. Dentro dele é condição ruim para lançar magias.'),('Gosma Corrosiva','','O dano de ácido persiste por 1 rodada depois que a criatura sai do enxame.'),('Sentido Sísmico','','Percepção às cegas em alcance médio para o que toca a mesma superfície.')],'Nenhum.',['escuro'],imune=['acido']),
actor('228',47,'Ankthyr',8,'ani','gra',{'inic':10,'perc':8,'fort':21,'refl':8,'vont':15},33,308,{'walk':12,'burrow':6},(5,2,4,-5,0,-3),
 [('Mordida',26,'4d12+24+4d8','perfuracao',20,2)],[('Agarrar Aprimorado','Livre','Com a mordida (teste +28).'),('Cuspe Ácido','Padrão','Alvo a até 9m sofre 6d8+6 de ácido e fica coberto de muco (Ref CD 26 reduz à metade e evita o muco). O muco causa 3d8+3 de ácido no início dos 2 próximos turnos. Recarga (movimento).'),('Espreitador Subterrâneo','Padrão','Totalmente soterrado, emerge e ataca alguém a até 4,5m: +2 no ataque e +1d12 de dano.'),('Sentido Sísmico','','Percepção às cegas em alcance médio para o que toca a mesma superfície.'),('Saliva Ácida','','A mordida soma 4d8 de ácido.')],'Metade.',['escuro'],rd={'acido':5,'dano':5}),
actor('229',42,'Defensor Rochoso Desperto',8,'con','med',{'inic':8,'perc':8,'fort':20,'refl':9,'vont':15},33,320,{'walk':6},(6,0,3,None,0,-5),
 [('Pancada',26,'4d8+19','impacto',20,3)],[('Duas Pancadas','','Faz dois ataques de pancada.'),('Imobilidade','','Imóvel, só Percepção CD 35 revela que não é uma estátua.'),('Natureza Abascanta','','50% de chance de ignorar um efeito mágico, exceto Despedaçar.'),('Pancada Atordoante','','Quem sofre dano da pancada fica atordoado (Fort CD 26 evita), uma vez por cena.'),('Parceiro','','Pode servir como parceiro guardião veterano.')],'Nenhum.',['escuro'],rd={'dano':10},ic='atordoado, petrificado'),
actor('229',43,'Revoada de Serpes',8,'mon','eno',{'inic':9,'perc':9,'fort':15,'refl':21,'vont':8},33,320,{'walk':9,'fly':18},(7,1,6,-2,1,-1),
 [('Mordida',26,'2d6+12','perfuracao',20,2),('Ferrão',26,'1d8+12','perfuracao',20,2)],[('Agarrar Aprimorado','Livre','Com a mordida (+31).'),('Veneno','','Ferrão aplica peçonha concentrada: 1d12 PV por rodada, 3 rodadas (Fort CD 26 reduz para 1).')],'8d4 doses de peçonha concentrada (CD 23 para extrair).',['faro','escuro'],ic='paralisia'),
actor('229',43,'Presa do Grande Basilisco',3,'hum','med',{'inic':5,'perc':5,'fort':9,'refl':4,'vont':14,'furt':3,'inti':2},20,21,{'walk':9},(3,2,3,1,2,-1),
 [('Machado de batalha',10,'1d8+5','corte',20,3)],[('Ódio Sórdido','','+2 no ataque e +1d6 de dano contra flanqueados ou sob alguma condição.'),('Vitalidade Peçonhenta','','Quando perderia PV por veneno, recupera 1d12 PV.'),('Veneno','','Peçonha concentrada no machado: 1d12 PV por 3 rodadas (Fort CD 19 reduz para 1).')],'Padrão.'),
actor('229',43,'Basilisco Ancestral',9,'mon','eno',{'inic':10,'perc':9,'fort':21,'refl':14,'vont':10,'furt':10},33,370,{'walk':9,'swim':9},(6,2,5,-4,3,0),
 [('Mordida',27,'4d8+25','perfuracao',20,2)],[('Veneno','','A mordida aplica peçonha potente: 2d12 PV por rodada, 3 rodadas (Fort CD 28 reduz para 1).'),('Olhar Petrificante','','No início do turno dele, quem está em alcance curto testa Reflexos CD 28: falha deixa lento; se já lento, petrificado permanentemente. Fechar os olhos (reação) dá imunidade, mas deixa cego por 1 rodada. Efeitos que removem paralisia revertem. Metamorfose.'),('Sopro','','Cone de 9m: 3d12 de perda de PV e envenenado (3d12 PV por 3 rodadas); Fort CD 28 reduz à metade e evita a condição. Recarga (movimento).')],'2d4 doses de peçonha potente (CD 24); couro de basilisco (CD 24; T$ 2.000 em matéria-prima para armadura superior).',['escuro'],rd={},ic='metamorfose; resistência a veneno +10'),
]
# machado de batalha / basilisco: RD 10
for ed,d in A:
    if d['name']=='Basilisco Ancestral':
        d['system']['tracos']['resistencias']['dano'].update(value=10,base=10); save('criaturas-db',d)

def R(*k,v=0): return {x:v for x in k}
IMP=['acido','eletricidade','trevas']
IC='efeitos mentais, encantamento'
MENTE=lambda d,cd:('Mente Alienígena','',f'Quem usar efeito mental ou de encantamento contra ele sofre {d} psíquico e fica atordoado por 1 rodada e abalado (Von CD {cd} reduz à metade e evita as condições).')
CURA=lambda n:(f'Cura Acelerada {n}','',f'Cura acelerada {n}. Redução de dano não vale contra ataques mágicos.')
NAT=('Natureza do Pesadelo','','Escolha ou role 1d4 (CD igual à da Mente Alienígena). 1 Desastre: a mordida deixa confuso (Von evita, 1/cena). 2 Fracasso: a mordida tira 1d6 PM e deixa esmorecido (Von evita). 3 Perseguição: falha em Von faz tratar aliados como inimigos até o fim da cena. 4 Morte: quem leva a mordida não recupera PV por 1 rodada.')
FOME=('Fome de Sonhos','','Ganha bônus no ataque e no dano igual aos PM que o alvo gastou desde seu turno anterior.')
NEGA=('Negação da Morte','Reação','Outro mercenário onírico em alcance médio que cairia a 0 PV fica com 1 PV (1/cena por mercenário).')
MEDO=('Estratégia do Medo','','Ele e outros mercenários em alcance médio rolam dois dados e usam o melhor no ataque contra quem não é imune a medo.')
def M(n,dm,t='perfuracao',cm=20,cx=2,b=0): return (n,b,dm,t,cm,cx)
def atk(b,*w): return [(x[0],b+x[1],*x[2:]) for x in w]
def tails(b,esp,fer,lam,ten): return atk(b,M('Cauda-espinho',esp),M('Cauda-ferrão',fer),M('Cauda-lâmina',lam,'corte',18,3),M('Cauda-tentáculo',ten,'impacto'))
P='230'
def c(page,name,nd,tipo,tam,sk,de,pv,mov,at,atks,habs,tes,sen=('escuro',),imune=(),rd={},ic=''):
    A.append(actor(P,page,name,nd,tipo,tam,sk,de,pv,mov,at,atks,habs,tes,list(sen),imune,rd,ic))
S=lambda i,pe,fo,re,vo,**k:dict(inic=i,perc=pe,fort=fo,refl=re,vont=vo,**k)
c(15,'Zangão do Pesadelo',5,'con','med',S(9,7,11,15,7,atle=8,furt=9,sobr=5),24,140,{'walk':15},(4,5,2,-2,1,-3),atk(17,M('Mordida','2d8+11'))+tails(17,'2d6+8','1d6+4','2d8+11','1d8+8'),
 [('Cauda Especializada','','Cada zangão tem só UM tipo de cauda: apague as outras da ficha. Espinho é à distância (alcance curto) junto com a mordida; ferrão aplica peçonha concentrada (1d12 PV por 3 rodadas, Fort CD 20); tentáculo tem agarrar aprimorado (+19).'),MENTE('6d6',20),CURA(5),NAT],'Nenhum.',('escuro','faro'),IMP,{'dano':5},IC+', medo')
c(15,'Coletor do Pesadelo',6,'con','med',S(9,9,6,18,12,atle=7,furt=9,sobr=7),25,160,{'walk':15},(2,4,2,-2,2,-2),atk(18,M('Mordida','4d8+10'),M('Cauda-tentáculo','1d8+10','impacto')),
 [('Psíquico na cauda','','A cauda soma 4d6 psíquico.'),('Agarrar Aprimorado','Livre','Cauda-tentáculo (+20).'),('Roubar Sonhos','Livre','No início do turno, quem ele agarra perde 1d4 PM (dobro se inconsciente) e fica alquebrado; se já estiver, perde um sonho (Von CD 24 reduz a perda e evita a condição ou o sonho). Sonho roubado gera pesadelos e penalidade: Amor (PM −nível; ao recuperar, +1 PM a cada 2 níveis), Aprendizado (−2 em três perícias; depois +2), Destruição (PV −nível; depois +1 PV por nível), nenhum sonho (recuperação um passo pior).'),MENTE('6d6',24),CURA(5),NAT],'Nenhum.',('escuro','faro'),IMP,{'dano':5},IC+', medo')
c(17,'Ceifador do Pesadelo',8,'con','med',S(14,11,15,21,8,atle=15,furt=16,sobr=11),33,280,{'walk':15},(5,6,3,-1,1,-3),atk(26,M('Mordida','3d8+20'),M('Cauda-lâmina','4d6+20','corte',18,3)),[MENTE('8d6',26),CURA(5),NAT],'Nenhum.',('escuro','faro'),IMP,{'dano':10},IC+', medo')
c(17,'Pesadelo Polivalente',10,'con','gra',S(15,12,16,22,10,atle=18,furt=17,sobr=12),36,370,{'walk':15},(7,6,5,-2,1,-3),atk(29,M('Mordida','3d8+10'))+tails(29,'2d4+10','2d4+5','2d6+10','1d6+5'),
 [('Múltiplas Caudas','','Ao agredir, ataca uma vez com cada cauda e com a mordida. Ferrão: peçonha 2d12 PV por 3 rodadas (Fort CD 30). Tentáculo: agarrar aprimorado (+33).'),MENTE('8d6',30),CURA(10),('Pesadelo Combinado','','Recebe duas habilidades de Natureza do Pesadelo.'),NAT],'Nenhum.',('escuro','faro'),IMP,{'dano':10},IC+', medo')
c(18,'Mestre do Pesadelo',15,'con','eno',S(16,18,22,28,15,atle=26,guer=19,inti=23,intu=18),48,780,{'walk':15},(11,3,6,4,3,5),atk(43,M('Mordida','4d8+20'),M('Garra','2d8+10','corte'))+tails(43,'3d4+20','3d4+10','3d6+20','1d6+10'),
 [('Ataques','','Mordida, duas garras e uma de cada cauda. Ferrão: peçonha anciã 3d12 PV por 3 rodadas, ignora imunidade (Fort CD 40). Tentáculo: agarrar aprimorado (+50).'),('Manifestar Pesadelo','','Lança Sonho e magias de ilusão como feiticeiro de 15º nível sem gastar PM (CD 40, limite 15 PM).'),('Natureza Onírica','','50% de chance de ignorar dano, condições e penalidades de fontes não mágicas.'),('Partilhar Pesadelo','','Aura de 30m: criaturas do pesadelo podem usar a Natureza do Mestre.'),('Pesadelo Primordial','','Tem a Natureza do tipo que representa (Arquean: desastre; Zulfahar: fracasso; Daennya: perseguição; Tolzir: morte) e a usa também com as garras.'),MENTE('12d6',40),CURA(20),NAT],'Centelha onírica (CD 30): permite lançar uma magia de ilusão de até 2º círculo (Carisma).',('escuro','faro'),IMP,{'dano':20},IC+', medo')
c(23,'Lanceiro Onírico',2,'con','med',S(4,3,12,3,7,atle=6),19,16,{'walk':6},(3,1,3,-2,0,-3),atk(14,M('Lança','2d6+4'),M('Cauda-lâmina','2d6+4','corte',18,3)),[('Assalto Assustador','','No primeiro turno, +2 no ataque e dano contra quem não é imune a medo.')],'Nenhum.',imune=IMP,ic=IC)
c(23,'Ginete Onírico',3,'con','med',S(4,3,14,4,9,atle=6,cava=6),21,24,{'walk':9},(3,1,3,-2,0,-3),atk(16,M('Lança','2d8+4','perfuracao',20,3),M('Cauda-lâmina','2d6+4','corte',18,3)),
 [('Ginete do Pesadelo','','Não cai da montaria ao sofrer dano, atira montado sem penalidade e continua se movendo após investida montada.'),('Investida Apavorante','','+2d8 de dano em investida contra quem não é imune a medo.'),('Montaria do Pesadelo','','Cavalo onírico Grande: deslocamento 12m, movimento extra e +1d6 no dano corpo a corpo.')],'Nenhum.',imune=IMP,ic=IC)
c(24,'Sargento Onírico',4,'con','med',S(5,4,16,4,10,atle=8,guer=4,inti=5),23,140,{'walk':6},(4,1,4,-2,0,-1),atk(16,M('Espada bastarda','2d6+5','corte',19,3),M('Cauda-lâmina','2d6+5','corte',18,3)),[FOME,('Golpe Amedrontador','','Quem sofre dano e não é imune a medo fica vulnerável.'),NEGA],'Nenhum.',imune=IMP,ic=IC)
c(24,'Tenente Onírico',6,'con','med',S(6,5,18,6,12,atle=9,guer=6,inti=8),27,220,{'walk':6},(4,1,4,-1,0,-1),atk(20,M('Espada bastarda','2d10+10','corte',19,3),M('Cauda-lâmina','2d10+10','corte',18,3)),[('Trevas','','Os ataques somam 2d6 de trevas.'),MEDO,FOME,('Partilhar Fome','','Aura de 30m: outros mercenários usam sua Fome de Sonhos.'),NEGA],'Padrão.',imune=IMP,rd={'dano':5},ic=IC+', medo')
c(25,'Nócnam Mur, o Pesadelo Amalgamado',18,'con','gra',S(16,15,32,18,26,atle=26,guer=19,inti=18),56,1080,{'walk':9},(9,1,6,-1,0,-1),atk(49,M('Espada bastarda','3d12+20','corte',19,3),M('Tentáculo-cauda','3d8+15','corte',18,3)),
 [('Ataques','','Espada e quatro tentáculos (alcance 6m), todos com +6d6 de trevas. Fortificação 50%.'),('Despertar Temor','Livre','Dois acertos de tentáculo no mesmo alvo implantam um pesadelo: a cada turno, Von CD 47 ou perde 1d4 PM e usa o pior de dois dados. Dois sucessos seguidos encerram.'),MEDO,FOME,('Força dos Titãs','','Cada resultado máximo no dado da espada rola um dado extra.'),('Partilhar Fome','','Aura de 30m.'),('Pesadelo Amalgamado','','Tem todas as Naturezas do Pesadelo (CD 47).'),NEGA,('Varrer','Livre','1/rodada, ao derrubar um alvo corpo a corpo, ataca outro no alcance.')],'Padrão.',imune=IMP,rd={'dano':10},ic=IC+', medo')
c(40,'Sacerdote Caído',5,'hum','med',S(6,6,11,6,16,furt=6,inti=7,reli=4),23,45,{'walk':6},(3,2,2,-1,2,-2),atk(20,M('Foice negra','2d8+13','corte',20,3)),
 [('Ataques','','Duas foices, +1d12 de trevas. 22 PM. +2 em resistência a medo.'),('Êxtase no Medo','','Metade do dano de criaturas com efeito de medo.'),('Refestelar-se em Sangue','Reação','Ao fazer crítico ou derrubar alguém, recupera 5 PM.'),('Foice Negra: Toque Vampírico','Padrão','5 PM: ataque corpo a corpo; soma 6d6 de trevas (Fort metade) e cura metade desse dano.'),('Foice Negra: Vitalidade Fantasma','Padrão','6 PM: esfera de 6m, 1d10 de trevas (Fort metade); ganha PV temporários iguais ao total.')],'Padrão.',('escuro','faro'))
c(40,'Três Goblins em um Gorlogg',7,'ani','gra',S(4,4,20,14,7,atle=13,cava=13),30,300,{'walk':12},(6,5,6,-4,2,-2),atk(24,M('Mordida','3d8+16','perfuracao',20,4),M('Funda','2d4+10','impacto',b=-4)),
 [('Ataques','','Duas mordidas ou três fundas.'),('Agarrar Aprimorado','Livre','Mordida (+26).'),('Lançamento de Bombas','Completa','Alcance curto, raio 3m: 12d6 de impacto (Ref CD 22 metade). Recarga (padrão).'),('Vai, Vai, Vai!','','Movimento extra se não usar a mordida.'),('Os Três Goblins','','Imunes a dano até o gorlogg cair; Von +5. Condição mental deixa o conjunto confuso e imóvel por 1d4 rodadas.')],'Metade.')
c(41,'Arzak',8,'hum','med',S(13,10,15,21,8,acro=13,atle=13,cava=13,furt=15,inti=10,ladi=13),31,250,{'walk':9},(5,5,5,2,2,0),atk(24,M("Kum'shrak",'1d8+10','corte',20,3),M('Adaga','1d4+8',b=-2)),
 [('Ataques','',"Três golpes de kum'shrak (causam sangramento) ou duas adagas."),('Ataque Furtivo','','+6d6; montado, +2d6 já incluídos.'),('Assassinar','Movimento','Analisa um alvo: o primeiro Ataque Furtivo até o fim do próximo turno dobra os dados.'),('Evasão Aprimorada','',''),('Manobras Evasivas','Reação','1/rodada, usa Cavalgar no lugar de um teste de resistência.'),('Sangrento','','Montado: deslocamento 12m e movimento extra.'),('Um com as Sombras','','Nunca surpreendido ou flanqueado; Furtividade sem penalidade ao andar.')],'Padrão.')
c(41,'Gaardak',8,'hum','med',S(12,9,15,20,10,acro=12,atle=13,inti=13),33,320,{'walk':12,'burrow':6,'swim':6},(5,4,3,-1,1,1),atk(24,M('Ataque desarmado','2d8+8','impacto'),M('Azagaia','3d6+10',b=2)),
 [('Ataques','','Três desarmados ou duas azagaias. +2 em resistência a medo.'),('Arremesso Devastador','Livre','Ao acertar azagaia, derruba ou empurra (+28).'),('Êxtase no Medo','','Metade do dano de criaturas com efeito de medo.'),('Fluxo de Movimento','','Divide o movimento antes e depois da ação padrão.'),('Lento Demais!','Reação','1/rodada, teste de ataque oposto: se vencer, evita o dano e contra-ataca.'),('Poderio Muscular','Padrão','+9m e +10 em Atletismo; fica fraco até o dia seguinte.')],'Padrão.',('escuro','faro'))
P='231'
c(28,'Arraia-seca',3,'mon','med',S(6,6,4,14,9,furt=6),19,24,{'walk':9,'burrow':9},(2,3,2,-4,1,-4),atk(16,M('Mordida','4d4+12','perfuracao',19,2)),
 [('Armadilha de Ferrão','','Imóvel sob a areia: quem entra no espaço sofre 4d8+6 de perfuração e fica sangrando (Ref CD 17).'),('Deslizamento Camuflado','','Camuflagem leve na areia.'),('Espreitadora das Areias','','CD 30 (ou Furtividade +10) para percebê-la parada sob a areia.')],'Nenhum.',(),rd={'fogo':5})
c(29,'Anshira',9,'esp','med',S(9,16,14,10,21,ades=16,dipl=16,furt=11,intu=14,mist=9,sobr=16),32,224,{'walk':9},(-1,1,3,1,6,6),[],
 [('Magias','','55 PM, CD 32, como conjuradora de 9º nível: Comando (4 PM, dois alvos), Controlar Terra (9 PM, parede RD 8 e 50 PV), Enfeitiçar (1 PM), Pele de Pedra (6 PM, RD 5), Tranquilidade (2 PM).'),('Refúgio Rochoso','','A caverna dá descanso confortável.'),('Sentidos da Caverna','','Percepção às cegas em toda a caverna.'),('Simbiose Rochosa','','Se a forma humanoide cai, outra surge em 2d4 dias. Longe mais de 2km, perde 8d6 PV por hora. Só morre se a caverna desmoronar com ela fora.'),('Redução de Dano','','5, exceto contra mitral. Furtividade +16 no deserto.')],'Padrão.',imune=['acido'],rd={'dano':5},ic='efeitos mentais')
c(30,'Caçador de Condenados',11,'mor','gra',S(10,9,24,18,11,inti=8,sobr=9),40,530,{'walk':9},(7,1,2,-2,0,-1),atk(34,M('Cimitarra','4d6+10','corte',18,2),M('Foice','4d4+10','corte',20,3),M('Maça','3d8+10','impacto'),M('Machadinha','4d6+10','corte',20,3),M('Cauda','2d12+10','corte')),
 [('Cauda Óssea','','Acertar por 5 ou mais deixa sangrando.'),('Condenação Corrupta','Movimento','Alcance curto: abalado e alquebrado (Von CD 31; imune por 24h). Recarga (movimento).'),('Sequência Mortal','','+1d6 de dano cumulativo no mesmo alvo a cada acerto no turno.'),('Obediência Eterna','','−5 em testes contra devotos de Sszzaas.')],'Padrão.',rd={'corte':5,'frio':5,'perfuracao':5})
c(31,'Constritora Arenosa',9,'mon','gra',S(10,10,15,21,9,furt=8),32,325,{'walk':9,'climb':6},(6,2,5,-5,2,-4),atk(26,M('Mordida','6d12+23')),
 [('Agarrar Aprimorado','Livre','Mordida (+28).'),('Constrição','Livre','No início do turno, 12d12+23 de impacto em quem agarra.'),('Escorrer','','Passa por onde um grão de areia passaria.'),('Forma de Areia','','Vira pilha de areia (Percepção CD 35; 40 na areia).'),('Vulnerabilidade Hídrica','','Uma rodada imersa: debilitada e lenta até 1 hora fora do líquido.'),('Fortificação 75%','','Imune também a metamorfose. Furtividade +13 no deserto.')],'Duas gemas negras (T$ 1.000 cada) e duas presas de ônix (T$ 300 cada).',('escuro','faro'),['acido','eletricidade','trevas'],ic='metamorfose')
RES_=[('Celeridade Odiosa','','Ação padrão adicional no primeiro turno.'),('Ódio aos Vivos','','Contra vivos, +2 em perícias e +2d4 de dano.'),('Visão Tumular','','Vê criaturas e objetos invisíveis.'),('Trevas, fogo e luz','','Ataques somam 2d8 de trevas. Vulnerável a fogo; sensibilidade a luz.')]
def ress(n,sk,de,pv,at,extra,tes):
    c(32,n,4,'mor','med',sk,de,pv,{'walk':9},at,atk(16 if 'Saqueador' in n else 24,M('Cimitarra','2d6+12','corte',18,2),M('Arco curto','2d6+12','perfuracao',20,3)),RES_+extra,tes,imune=['frio'],rd={'corte':5,'perfuracao':5})
ress('Ressecado Saqueador',S(5,5,10,15,5,cava=5,inti=4,sobr=5),22,30,(3,1,1,0,1,-1),[],'Metade.')
ress('Ressecado Líder',S(8,8,14,20,7,cava=8,guer=8,inti=7,sobr=8),31,280,(4,1,2,1,1,0),[('Ordens Letais','Movimento','Aliados ressecados em alcance médio: +1d4 no dano até o fim da cena (+2d4 contra vivos). Ele ataca duas vezes.')],'Padrão.')
c(46,'Bianco',2,'mor','med',S(7,6,2,12,8,acro=10,atua=6,enga=8,furt=10),15,45,{'walk':12},(-1,4,1,-1,3,2),atk(8,M('Pancada','1d6+4','impacto')),
 [('Ataque Furtivo','','+2d6.'),('Sombra Branca','','Furtividade sem penalidade ao andar; ações chamativas só −10.'),('Truque Circense','Padrão','8 PM, CD 18: Área Escorregadia (2), Hipnotismo (1), Imagem Espelhada (1), Primor Atlético (2).')],'Metade.')
c(46,'Rojo',2,'mor','med',S(2,1,12,8,2,acro=4,atle=8,atua=4),18,80,{'walk':9},(5,1,4,-3,0,1),atk(10,M('Pancada','1d8+5','impacto')),
 [('Ataques','','Duas pancadas.'),('Cascudo','','Metade do dano de corte, impacto e perfuração.'),('Violência Cômica','','Cada dano sofrido dá +1 em ataque e dano (máx. +5). Em +5 fica Grande (−2 Furtividade, +2 manobras, dano +1 passo) e soma 1d6 de trevas. Uma rodada sem dano encerra.')],'Metade.')
c(47,'Mantícora Zumbi',3,'mor','gra',S(4,3,14,4,9),20,27,{'walk':6,'fly':9},(6,0,4,None,-1,0),atk(16,M('Garra','1d8+8','corte')),
 [('Ataques','','Duas garras.'),('Espinhos Putrefatos','Padrão','1/cena: 1d4 espinhos em alcance médio, 1d6+3 perfuração +1d6 trevas cada (Ref CD 17 metade).'),('Fraqueza Zumbi','','Dobro de dano de críticos ou de ataques no cérebro (Defesa 30).')],'Nenhum.')
c(47,'Morrise',3,'hum','med',S(5,5,2,10,15,acro=3,ades=3,atua=3,mist=3,reli=3),20,70,{'walk':9},(1,2,0,3,2,5),atk(12,M('Chicote','1d4+8','corte')),
 [('Chicote sombrio','','Soma 2d6 de trevas. 23 PM.'),('Estalo do Chicote','Padrão','2 PM: ele e aliados em alcance curto, +2 em perícias na cena.'),('Passo Sombrio','Livre','2 PM: teletransporte em alcance curto.'),('Transferir Sofrimento','Reação','1/rodada, passa condição ou dano para a mantícora.'),('Magias','Padrão','CD 20, 3 PM cada: Amedrontar, Escuridão, Infligir Ferimentos (3d8+3), Raio do Enfraquecimento, Vitalidade Fantasma (3d10 PV temp.).')],'Dobro.')
exec(open('scripts/criaturas_232_233.py').read())
exec(open('scripts/criaturas_234.py').read())
for _,d in A:
    if d['system']['attributes']['nd'] in ('0.5',0.5): d['system']['attributes']['nd']='1/2'; d['system']['attributes']['nivel']['value']=1; save('criaturas-db',d)
# ---------- diários
G=json.load(open('scripts/gazetas.json'))
J={}
for ed,g in G.items():
    i=nid('gaz'+ed); pg=nid(i+'p')
    css="background:#f1e7cf;color:#231c12;padding:18px;font-family:Georgia,serif"
    h=f'<div style="{css}"><div style="text-align:center;border-top:4px double #231c12;border-bottom:4px double #231c12;padding:6px"><h1 style="color:#231c12;border:none;margin:0">GAZETA DO REINADO</h1><p style="margin:0"><em>Notícias do Mundo de Arton • Edição {g["n"]} • Goblins de Valkaria</em></p></div>'
    for t,x in g['noticias']:
        h+=f'<h2 style="color:#6b1410;border-bottom:1px solid #6b1410">{t}</h2><p style="text-align:justify">{x}</p>'
    h+=f'<p style="font-size:.85em"><em>Resumo da Gazeta publicada na Dragão Brasil {ed}.</em></p></div>'
    page={'_id':pg,'name':'Gazeta do Reinado','type':'text','title':{'show':False,'level':1},'text':{'content':h,'format':1},'sort':100000,'flags':{},'_key':f'!journal.pages!{i}.{pg}'}
    J[ed]={'_id':i,'name':f'DB {ed} — Gazeta do Reinado','pages':[page],'categories':[],'folder':None,'sort':int(ed),'flags':{},'_key':'!journal!'+i,'_stats':STATS}
    save('diarios-db',J[ed])
# ---------- mapas
Image.MAX_IMAGE_PIXELS=None
subprocess.run(['pdftoppm','-r','102','-png','-singlefile',glob.glob(UP+'/DB_234*Mapa*.pdf')[0],'/tmp/peregr'],check=True)
M={}
for ed,name,src,slug,grid,dist in (('229','Vectora, o Mercado nas Nuvens',UP+'/DB-229-Uma-vista-a-Vectora-Mapa.jpg','vectora',110,250),('234','Peregrinações — mapa numerado','/tmp/peregr.png','peregrinacoes',100,1)):
    im=Image.open(src).convert('RGB'); im.save(f'assets/mapas/{slug}.webp',quality=85); w,h=im.size
    i=nid('map'+slug); lv='defaultLevel0000'
    sc=json.load(open('scripts/scene-v14.json')); url=f'{MOD}/assets/mapas/{slug}.webp'
    L=sc['levels'][0]; L.update(name='Mapa',_key=f'!scenes.levels!{i}.{lv}'); L['background']['src']=url
    sc.update({'_id':i,'name':f'DB {ed} — {name}','thumb':url,'width':w,'height':h,'padding':0,'shiftX':0,'shiftY':0,'tokenVision':False,
      'initialLevel':lv,'folder':None,'sort':int(ed),'navigation':False,'_key':'!scenes!'+i})
    sc['grid'].update(type=0,size=grid,distance=dist,units='m' if ed=='229' else '',alpha=0)
    M[ed]=sc
    save('mapas-db',M[ed])
# ---------- aventuras (uma por edição, com a capa)
items=[json.load(open(f)) for f in glob.glob('packs-src/itens-db/*.json')]
fold={d['_id']:d for d in items if d['_key'].startswith('!folders')}
def clean(o):
    if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if k!='_key'}
    if isinstance(o,list): return [clean(v) for v in o]
    return o
def top(i): return top(fold[i]['folder']) if fold[i]['folder'] else fold[i]
for e in range(228,235):
    ed=str(e); i=nid('adv'+ed)
    its=[d for d in items if d['_key'].startswith('!items!') and top(d['folder'])['name'].endswith(ed)]
    fs=[f for f in fold.values() if top(f['_id'])['name'].endswith(ed)]
    ac=[d for x,d in A if x==ed]
    parts=[p for p,v in (('materiais',its),('criaturas',ac),('mapa',ed in M)) if v]
    save('edicoes-db',{'_id':i,'name':f'Dragão Brasil {ed}','img':f'{MOD}/assets/capas/db-{ed}.webp','caption':f'<p>Dragão Brasil, edição {ed}</p>',
      'description':'<p>Gazeta do Reinado'+(', '+', '.join(parts) if parts else '')+'.</p>','sort':e,'folder':None,'flags':{},
      'items':clean(its),'folders':clean(fs),'actors':clean(ac),'journal':clean([J[ed]]),'scenes':clean([M[ed]] if ed in M else []),
      'tables':[],'macros':[],'cards':[],'playlists':[],'combats':[],'_key':'!adventures!'+i,'_stats':STATS})
print(len(A),'criaturas',len(J),'diários',len(M),'mapas')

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
SK={'acro':'des','atle':'for','furt':'des','inic':'des','inti':'car','perc':'sab','fort':'con','refl':'des','vont':'sab','luta':'for','pont':'des'}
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

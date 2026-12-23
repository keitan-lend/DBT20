import {compilePack} from '@foundryvtt/foundryvtt-cli';
for (const p of ['itens-db','criaturas-db','diarios-db','mapas-db','edicoes-db'])
  await compilePack(`packs-src/${p}`,`packs/${p}`,{log:false});

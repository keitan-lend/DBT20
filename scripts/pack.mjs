import {compilePack} from '@foundryvtt/foundryvtt-cli';
import fs from 'fs';
// ignora pastas vazias (ex.: sobras de versões antigas copiadas por cima do repositório)
for (const p of ['itens-db','criaturas-db','diarios-db','mapas-db','edicoes-db']) {
  const dir = `packs-src/${p}`;
  const docs = fs.readdirSync(dir).filter(f => f.endsWith('.json')).map(f => JSON.parse(fs.readFileSync(`${dir}/${f}`)));
  const byId = new Map(docs.map(d => [d._id, d]));
  const usadas = new Set();
  for (const d of docs) {
    if (d._key.startsWith('!folders!')) continue;
    for (let id = d.folder; id && byId.has(id) && !usadas.has(id); id = byId.get(id).folder) usadas.add(id);
  }
  await compilePack(dir, `packs/${p}`, {log: false, transformEntry: d => d._key?.startsWith('!folders!') && !usadas.has(d._id) ? false : undefined});
}

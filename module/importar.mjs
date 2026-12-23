const MOD = "dragao-brasil-t20";
const CONJUNTOS = { Item: ["items", "Materiais"], Actor: ["actors", "Criaturas"], JournalEntry: ["journal", "Gazeta do Reinado"], Scene: ["scenes", "Mapas"] };
const desmarcados = new Map();

function adicionarOpcoes(app, element) {
  const adventure = app.document ?? app.adventure ?? app.object;
  if (!adventure?.pack?.startsWith(`${MOD}.`)) return;
  const root = element instanceof HTMLElement ? element : element[0];
  if (root.querySelector(`.${MOD}-conjuntos`)) return;

  const fora = desmarcados.get(adventure.uuid) ?? new Set();
  desmarcados.set(adventure.uuid, fora);
  const fieldset = document.createElement("fieldset");
  fieldset.className = `${MOD}-conjuntos`;
  fieldset.innerHTML = "<legend>Conteúdo a importar</legend>";
  for (const [tipo, [campo, nome]] of Object.entries(CONJUNTOS)) {
    const total = adventure[campo]?.size ?? 0;
    if (!total) continue;
    const label = document.createElement("label");
    label.style.display = "block";
    const input = document.createElement("input");
    input.type = "checkbox";
    input.checked = !fora.has(tipo);
    input.addEventListener("change", ev => {
      ev.stopPropagation();
      input.checked ? fora.delete(tipo) : fora.add(tipo);
    });
    label.append(input, ` ${nome} (${total})`);
    fieldset.append(label);
  }
  const rodape = root.querySelector("footer, button[type=submit]");
  if (rodape) rodape.before(fieldset);
  else (root.querySelector("form") ?? root).append(fieldset);
}

Hooks.on("renderAdventureImporter", adicionarOpcoes);
Hooks.on("renderAdventureImporterV2", adicionarOpcoes);

Hooks.on("preImportAdventure", (adventure, options, toCreate, toUpdate) => {
  const fora = desmarcados.get(adventure.uuid);
  if (!fora?.size) return;
  for (const dados of [toCreate, toUpdate]) {
    for (const tipo of fora) delete dados[tipo];
    if (fora.has("Item") && dados.Folder) dados.Folder = dados.Folder.filter(f => f.type !== "Item");
  }
});

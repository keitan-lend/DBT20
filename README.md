# Dragão Brasil — Regras de Tormenta20

> [!IMPORTANT]
> **Projeto de fã, sem fins lucrativos e sem vínculo com a editora.**
> Tormenta 20 é propriedade da [Jambô Editora](https://jamboeditora.com.br/).
> Este módulo não substitui as revistas — seja um apoiador em https://site.jamboeditora.com.br/dragao-brasil/.
>
> **Caso solicitado pela editora esse módulo será tirado do ar imediatamente!**

Pasta **Dragão Brasil** nos compêndios: Materiais (por edição), Criaturas, Gazeta do Reinado, Mapas e Edições (uma aventura por revista, com capa).

| Edição | Materiais e criaturas | Gazeta | Mapa |
|---|---|---|---|
| 228 | organizações e Breves Jornadas | sim | — |
| 229 | parceiros e Breves Jornadas | sim | Vectora |
| 230 | criaturas do Pesadelo e Breves Jornadas | sim | — |
| 231 | classe variante Miragem (Oficial), raça Sahiri, origens, poderes e criaturas | sim | — |
| 232 | licantropia, Andarilho do Ocaso e criaturas | sim | — |
| 233 | Místico (Oficial), qareen ubaneri, origens, zipana, magia, 3 distinções e criaturas | sim | — |
| 234 | peregrinações (60 sítios sagrados), itens e criaturas | sim | Peregrinações |

O Supremo Tribunal Regreiro (STR) e a narrativa das aventuras não entram.

Ao importar uma edição, desmarque em **Conteúdo a importar** o que não quiser.

**Com Suplementos de Arton:** as versões oficiais aparecem como **Miragem (Oficial)** e **Místico (Oficial)**, para não se misturar com a da DB 199.

## Instalação

No Foundry: **Add-on Modules → Install Module**, cole no campo **Manifest URL**:

```
https://github.com/keitan-lend/DBT20/releases/latest/download/module.json
```

Depois ative o módulo no mundo. Requer Foundry v14 e Tormenta20 1.6.7 ou superior.

## Publicar uma versão

```
git add -A
git commit -m "v0.5.0"
git push
git tag v0.5.0
git push origin v0.5.0
```

O GitHub Actions compila o compêndio e cria a release. A versão vem da tag.

## Desenvolvimento

As fontes ficam em `packs-src/`. Para compilar: `npm install && npm run pack`.
`scripts/build.py` e `scripts/build_extras.py` recriam os JSON (precisam dos packs do sistema em `T20_PACKS` e dos arquivos originais em `DB_UPLOADS`).

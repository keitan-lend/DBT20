# Dragão Brasil — Regras de Tormenta20

v0.1.0: mecânicas da matéria "Divinas Organizações" (DB 228). Descrições reescritas em resumo, com página.

## Instalação

No Foundry: **Add-on Modules → Install Module**, cole no campo **Manifest URL**:

```
https://github.com/keitan-lend/DBT20/releases/latest/download/module.json
```

Depois ative o módulo no mundo. Requer Foundry v14 e Tormenta20 1.6.7 ou superior.

## Publicar uma versão

```
git add -A
git commit -m "v0.1.0"
git push
git tag v0.1.0
git push origin v0.1.0
```

O GitHub Actions compila o compêndio e cria a release. A versão vem da tag.

## Desenvolvimento

Os itens ficam em `packs-src/itens-db/`. Para compilar localmente: `npm install && npm run pack`.
`scripts/build.py` recria os JSON e precisa de `T20_PACKS=<sistema>/src/packs`; ele sobrescreve edições manuais.

## A conferir
- Arco dos Arautos e Arma Silente: aplicar encantos/material pelo compêndio de efeitos do sistema.
- Arma Silente: faltam lança de falange e machado de haste (sem arma base no sistema).
- Faltam edições 229–234, além do Supremo Tribunal Regreiro e das Breves Jornadas da 228.

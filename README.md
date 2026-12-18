# personae

Dépôt canonique L0 pour les **âmes** et les **personae** de l'écosystème gerivdb.

## Structure

```text
personae/
├── souls/            5 âmes : canonical, conservative, critical, exploratory, pedagogical
├── personae/         designs de persona, dont business, kg, research
├── sections/         9 axes transversaux
├── teams/            méta-designs d'équipe
├── ux-cognitive/
│   ├── profile.yaml          template draft 2026-09-20
│   ├── schema-v2.yaml        schéma v2 proposed 2026-12-18, ADR dédié
│   ├── profiles/             9 profils dont arbitrator-shard proposed
│   └── scenarios/            4 scénarios dont arbitration-gate proposed
├── docs/adr/         décisions d'architecture proposées ou acceptées
├── design.yaml
└── README.md
```

## Usage

```bash
hermes generate --soul souls/canonical.md --team teams/horizontal-team-v2.yaml
```

## Règles

- Ce dépôt est en `L0-CANON`.
- Toute modification de structure nécessite un ADR.
- `design.yaml` doit rester valide pour `connard-design`.
- Repo public : aucun profil privé ou personnel copié ici, pointeurs déclarés seulement.

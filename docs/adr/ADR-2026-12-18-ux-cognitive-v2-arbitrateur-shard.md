# ADR-2026-12-18 — ux-cognitive v2, profil arbitrateur-shard
Statut : proposed. Auteur : muse-env7[bot] ENV7, arbitrage Geri 2026-12-18 GO hybride. ENV2 vérifie, rien figé par cette PR.
## Contexte
Audit ENV0 HEAD 13a03cd5 : ux-cognitive draft 2026-09-20, 8 profils, 3 scénarios, deux schémas concurrents, profils centrés écran, aucun modèle décision arbitrage gates preuves shard. README annonce 5 profils et 1 soul, réel 8 et 5. docs/README encodage cassé.
## Décision proposée
Ajouter schéma v2 additif, profil générique arbitrateur-shard public-safe, scénario arbitration-gate, corriger compteurs README et encodage docs. Aucune donnée privée, aucun profil personnel dans ce repo public, pointeurs déclarés seulement. Anciens profils inchangés, migration après vérification ENV2.
## Conséquences
Consommateurs : agents ENV7, skills méta-gestion, registre shards, espaces dérivés. Test négatif : un profil sans manifeste, critère de clôture, gates et preuves est invalide v2. Rollback : revert PR, additif.

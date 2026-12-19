# ADR-2026-12-18 — ux-cognitive v2.1, manifeste instancié

Statut : proposed. Rien figé, ENV2 vérifie, propriétaire arbitre publication.

## Contexte
La v2.0.0-proposed publiée déclare les champs requis du manifeste, mais le
profil ne contient que la liste `required` : aucune instance, aucun critère
de clôture observable. Les signaux sont des chaînes libres, un seul scénario
existe, et les fichiers legacy mélangent YAML et Markdown, donc illisibles
par un parseur YAML sur le fichier entier.

## Décision proposée
v2.1 additive : manifeste instancié avec critère de clôture, signaux
structurés interprétation/action/encodage, quatre scénarios avec gate,
preuve, échec et reprise, carte de migration legacy sans réécriture
silencieuse, validateur avec tests positifs et négatifs. Aucune donnée
privée, pointeur privé structuré seulement, anciens profils inchangés.

## Conséquences
Test négatif : profil sans instance de manifeste, sans critère de clôture,
gates divergentes, pointeur privé avec chemin ou identité, scénario
introuvable = invalide. Rollback : revert, additif.

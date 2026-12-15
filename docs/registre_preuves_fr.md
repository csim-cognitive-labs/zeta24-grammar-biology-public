# Registre des preuves — brouillon préparé le 2026-12-15

But, suite à l'analyse ChatGPT transmise par Charles : une seule page qui dit, pour chaque résultat, ce qui est prouvé / répliqué / préliminaire / ouvert, où est le rapport, et s'il est poussé dans un dépôt. À valider par Charles avant tout push.

## Protéines — grammaire des transitions
- Jonction : métrique 0,292 sur 1 991 protéines nouvelles, robuste aux variantes d'états 0,21–0,37. Statut : répliqué, contrôlé.
- PDB expérimental dédupliqué : 0,54 en domaines structurés ; écart avec 0,29 = effet de sélection, AlphaFold apparié identique à 0,533. Ne pas revendiquer un ×1,8 expérimental.
- Frontières : pas de claim causal DML, spectrale fermée, ClinVar négatif.
- Deux entités, réplication v2 pré-enregistrée : 627 assemblages biologiques frais plafonnés (≤8 chaînes, ≤400 kDa), M1 +0,0277 contre contrôles 5,5 à 9,4 fois plus bas, M2 +0,0041, M4 +0,0650. Portée : hétérocomplexes de taille ordinaire, ni prédicteur de paire, ni causal, ni virus-hôte établis. Rapport local : docs/two_entities_replication_v2_resultats.md — push à confirmer.
- Point break : pas de seuil ni plafond, érosion quasi linéaire protéines/interfaces, loi (1-p)² côté premiers. Rapport local : docs/point_break_plafond.md — push à confirmer.

## Gènes
- PSI d'inclusion globale des exons faiblement amélioré par la dynamique, sans spécificité tissulaire ; résultat initial dominé par la composition GC. Statut : préliminaire.
- Rapport local : docs/psi_tissu_resultats.md — c'est celui que ChatGPT n'a pas retrouvé dans les dépôts, push à confirmer.

## Zeta24 Lean
- Ne prouve pas RH : théorème terminal conditionnel à une hypothèse équivalente à RH. Q475/E526 ouverts.
- Prédicteur de premiers : ne bat pas les baselines connues (roue des petits facteurs, Markov modulo 6). E466 : à relire dans le privé avant toute conclusion, rien du privé publié. Rapport local : docs/predicteur_premiers_prive_analyse.md.

## KVM8 teacher/govern
- Teacher utile quand la règle est observable et imparfaitement apprise (protéines, violations 0,0397 → 0,0208, govern 0 à l'inférence), redondant si déjà apprise, non démontré sur proxy gènes. Seul NASA C-MAPSS FD001 certifié, aucun gain d'efficacité d'échantillon observé.

## À faire sur accord de Charles
1. Pousser les rapports manquants et ce registre dans les dépôts concernés, puis vérifier chaque push.
2. Ou vérifier E466 d'abord, dans le privé, hors échantillon contre baselines.

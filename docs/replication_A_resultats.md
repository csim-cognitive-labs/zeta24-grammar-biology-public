# Réplication A — résultats (12 décembre 2026)

Échantillon : 1 991 protéines humaines AlphaFold récupérées sur 2 000 candidates
(longueur 120–800, disjointes des 249 du pilote, graine 2027), 796 413 résidus.
Script : `replication_A.py` ; journal brut : `replication_A.log`.

## Métrique pré-enregistrée

Δ degré d'interaction à la jonction, S→H moins H→S :

- S→H : +0,091 (n = 140 166 jonctions, naissance d'interaction 30,9 %)
- H→S : −0,201 (n = 140 643 jonctions, naissance 25,9 %)
- **Métrique : 0,292**, contre 0,323 sur les 249 protéines du pilote (v5)
  et un résultat attendu « proche de 0,3 » dans le protocole.
- Bootstrap par protéine (1 000 tirages, calculé le 12 décembre 2026 à partir
  de `results_replication.json`) : intervalle de confiance 95 % **[0,280 ; 0,304]**.
- Médiane par protéine : 0,246 ; 84,7 % des protéines ont une métrique positive.

## Prédiction (AUC, hors échantillon)

- Degré d'interaction élevé : composition 0,694, dynamique 0,624, combiné **0,701**
  (gain modeste de la dynamique, comme attendu).
- Faible confiance AlphaFold (pLDDT < 50) : composition 0,762, dynamique 0,608,
  combiné 0,761 (aucun gain, comme attendu : la dynamique parle des interactions,
  pas de la confiance du modèle).

## Limites honnêtes

- Les contrôles par permutation / shuffle / markovien n'ont pas été relancés sur
  cet échantillon élargi ; ils datent de la validation v5 sur 249 protéines
  (contrôles ≈ 0,000). Les relancer ici est l'étape de durcissement suivante.
- Symétrie S→H→S, degré par longueur de séjour et stratification par famille /
  désordre, prévus au protocole, ne sont pas encore calculés sur la réplication.
- Biais AlphaFold inchangé : structures prédites, pas expérimentales.

## Verdict

L'effet de jonction se réplique à grande échelle, à la taille attendue.
On peut construire dessus ; avant publication, relancer les contrôles v5
sur les 1 991 protéines et calculer symétrie + persistance sur la réplication.

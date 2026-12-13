# Rapport du matin — gènes, nuit du 12 au 13 décembre 2026

## Bonne nouvelle, avec prudence
Le signal de jonction existe aussi dans les gènes, mais il est plus faible et
plus dépendant de la composition que dans les protéines. Ce n'est pas un échec :
c'est une frontière nette de la méthode, et elle est mesurée proprement.

## Expérience élargie
Chromosomes 17, 19, 21, 22 et X ; annotations GENCODE protéiques ;
**144 253 jonctions exon/intron** et autant de positions de contrôle.
Script : `genes_large.py`, appariement GC : `genes_matched.py`.

- Changement absolu de régime GC à la jonction : **0,093 contre 0,0875** contrôle.
- Permutation à composition constante : 0,072 à 0,080 selon le chromosome,
  donc l'ordre de la séquence porte bien quelque chose.
- Bootstrap par gène (4 192 gènes) : écart moyen 0,0052, IC95 [0,0045 ; 0,0059].
- Mais hétérogénéité : chr21 0,097 contre 0,074 et chr22 0,092 contre 0,069,
  alors que chr19 est négatif (0,091 contre 0,094) et chr17 presque nul.
- Patterns : HHHHH enrichi ×2,99 à la jonction, HHSHH ×1,62, HSHSH présent ;
  SSSSS appauvri (3,86 % contre 10,4 % contrôle).
- Composition GC fenêtre : 0,533 jonction contre 0,434 contrôle. C'est le
  moteur principal, il faut le dire.

## Prédiction, validation par chromosome
Distinguer vraie jonction contre position de contrôle, leave-one-chromosome-out :
- composition seule : AUC **0,722**
- dynamique seule : **0,560**
- combiné : **0,726**, gain +0,004 seulement.
Après appariement GC, le changement absolu de régime garde un AUC univarié de
0,525 ; transitions et alternance tombent sous 0,5. La dynamique génique, avec
ces états grossiers GC/AT, ajoute très peu au-delà de la composition.

## Hypothèses
Sept hypothèses falsifiables dans `docs/genes_hypotheses.md` (G1 à G7).
G1 soutenue faiblement, G2 largement portée par la composition, G3 non établie
au sens fort, G4 à G7 à tester (donneur/accepteur séparés, PSI, ClinVar, MPRA).

## Lean
`lean/GeneJunction.lean` créé et **compilé sans erreur, sans sorry**
(Lean 4.15.0) : orientation des transitions, naissance/rupture de régime,
identité télescopique de trajectoire d'exon, annulation naissance/rupture,
symétrie du défaut, balance alternante, défaut de jonction borné par les dwells.
Lean prouve les identités ; la biologie reste mesurée, pas prouvée.

## Conclusions
Ce qui tient : la jonction génique est un lieu de changement de régime,
au-dessus de la permutation, avec bootstrap par gène positif.
Ce qui ne tient pas encore : un gain prédictif fort de la dynamique au-delà de
la composition, contrairement aux protéines où le gain était net et répliqué.
Prochaine étape recommandée : séparer donneur et accepteur par brin, états plus
riches que GC/AT (motifs d'épissage), puis tester G5 sur données PSI.
Ne rien publier sur les gènes avant cette étape ; les protéines restent le
résultat fort.

# Expériences proposées — variantes concrètes

Quatre variantes principales, plus une variante de formalisation. Chacune :
protocole, données, métriques pré-enregistrées, contrôles, résultat attendu,
risque principal. Cadre constant : on classe les transitions et la dynamique,
pas l'objet connu.

Base : 249 protéines AlphaFold, 98 926 résidus, métrique de jonction 0,323
validée par contrôles (permutation, runs, markovien ≈ 0), AUC degré combiné
0,688 contre composition 0,674.

---

## Variante A — Protéines élargi : réplication indépendante à grande échelle

**Question.** L'effet de jonction (H1–H5) se réplique-t-il sur des protéines
jamais utilisées, et à quelle échelle ?

**Protocole.**
1. Échantillonner 2 000 protéines humaines AlphaFold (longueur 120–800),
   disjointes des 249 du pilote, graine fixée et publiée avant analyse.
2. Calculer états H/S/B, transitions, trajectoires, degré d'interaction
   (CB < 8 Å, séparation ≥ 12), pLDDT, PAE pour un sous-échantillon.
3. Métriques pré-enregistrées : métrique de jonction, symétrie S→H→S, degré
   par longueur de séjour, gain d'AUC degré et pLDDT.
4. Stratifier par famille de protéines et par niveau de désordre pour tester
   l'homogénéité de l'effet.

**Données.** AlphaFold DB (structures, pLDDT, PAE), protéome humain de
référence UniProt. Aucune donnée privée.

**Contrôles.** Permutation à composition constante, shuffle à longueurs de
runs constantes, shuffle markovien, bootstrap par protéine, contrôle négatif
runs S.

**Résultat attendu.** Métrique de jonction proche de 0,3, contrôles ≈ 0, gain
d'AUC degré positif, gain pLDDT ≈ 0. Si l'effet s'effondre, H1/H4 sont
réfutées proprement.

**Risque.** Biais AlphaFold : les structures prédites lissent les zones
désordonnées. Mitigation : sous-échantillon de structures expérimentales PDB
pour comparaison.

## Variante B — Gènes : jonctions d'épissage

**Question.** Le défaut de jonction prédit-il l'inclusion d'exon au-delà de la
composition en motifs (H6) ?

**Protocole.**
1. États : classes de motifs d'épissage (sites donneur/accepteur, enhancers et
   silencers d'épissage, composition GC) le long des transcrits.
2. Transitions et jonctions exon/intron comme analogues du premier partagé ;
   défaut local défini sur le changement de régime à la jonction.
3. Prédire le taux d'inclusion d'exon (PSI) avec modèle composition seule
   contre composition + dynamique, validation croisée par gène.

**Données.** Annotations GENCODE, mesures PSI publiques (ex. VastDB ou
équivalent), séquences de référence.

**Métriques.** Gain d'AUC / corrélation PSI hors échantillon, métrique de
jonction analogue, contrôles par permutation à composition constante.

**Résultat attendu.** Gain modeste mais positif si le formalisme transfère ;
nul si l'épissage est dominé par des motifs ponctuels sans dynamique.

**Risque.** Confusion par la conservation et la force des sites canoniques.
Mitigation : inclure ces variables dans le modèle de base.

## Variante C — Enhancers : syntaxe des motifs régulateurs

**Question.** L'ordre, l'orientation et l'espacement des motifs — la grammaire
— prédisent-ils l'activité d'enhancer au-delà de l'inventaire des motifs ?

**Protocole.**
1. États : motifs de facteurs de transcription présents, orientation,
   espacement ; transitions entre motifs comme mouvements.
2. Méta-patterns de motifs (triplets, formes naissance/rupture d'activité).
3. Prédire l'activité mesurée (MPRA) : modèle inventaire de motifs contre
   inventaire + grammaire des transitions, validation par chromosome.

**Données.** Jeux MPRA publics, catalogues de motifs, annotations
d'accessibilité chromatine.

**Métriques.** Gain de corrélation hors échantillon, effet des réarrangements
synthétiques à composition constante (test direct de la grammaire).

**Résultat attendu.** La littérature montre déjà que la syntaxe compte ; le
test est de savoir si notre formalisme précis capture ce signal mieux qu'un
modèle d'inventaire.

**Risque.** Spécificité cellulaire : la grammaire peut dépendre du type
cellulaire. Mitigation : stratifier par type cellulaire, ne pas moyenner.

## Variante D — Mutations : défaut de jonction et pathogénicité

**Question.** Les mutations qui changent le régime de transition à une jonction
sont-elles enrichies en pathogénicité (H7) ?

**Protocole.**
1. Pour chaque variant faux-sens annoté, calculer le changement de régime
   induit : création/destruction d'entrée S→H, modification du dwell,
   défaut de jonction avant/après.
2. Comparer variants pathogènes et bénins, à composition et conservation
   contrôlées (appariement ou régression).
3. Tester si le défaut induit ajoute à un score de pathogénicité de référence.

**Données.** ClinVar (pathogène/bénin), scores de conservation publics,
structures AlphaFold pour le degré d'interaction du résidu muté.

**Métriques.** Enrichissement aux jonctions, gain d'AUC de classification
pathogène/bénin hors échantillon, contrôles par permutation des positions.

**Résultat attendu.** Enrichissement modéré si la jonction est un lieu
fonctionnel ; nul si la pathogénicité est dominée par la conservation locale.

**Risque.** Biais d'annotation ClinVar. Mitigation : restreindre aux gènes
bien annotés, rapporter les résultats par classe de gène.

## Variante E — Formalisation Lean des identités de trajectoire

**Question.** Les identités naissance/rupture et la balance d'orientation
peuvent-elles être énoncées et prouvées formellement, comme la grammaire des
premiers dans Zeta24 ?

**Protocole.**
1. Définir en Lean 4 : états, transitions pondérées, trajectoires, défaut de
   jonction, naissance et rupture.
2. Prouver l'identité télescopique de balance et ses conséquences
   (symétrie sous hypothèses explicites, bornes en variation totale).
3. Séparer clairement théorèmes inconditionnels, hypothèses empiriques et
   résultats statistiques : Lean prouve les identités, pas la biologie.

**Données.** Aucune ; travail formel, réutilisant l'infrastructure Zeta24.

**Métriques.** Compilation sans `sorry`, axiomes standard seulement, énoncés
lisibles par un mathématicien et un biologiste.

**Résultat attendu.** Un noyau formel propre qui rend les hypothèses H2 et H5
précises et falsifiables.

**Risque.** Formaliser une identité triviale. Mitigation : faire relire les
énoncés avant de prouver, viser les identités qui contraignent réellement les
trajectoires.

---

## Ordre recommandé

A d'abord (réplication, peu coûteuse, décisive pour H1–H5), puis D ou B selon
l'accès aux données, C ensuite, E en parallèle dès que les énoncés sont
stabilisés. Chaque variante a un critère d'arrêt : si le gain hors échantillon
est nul après contrôles, on publie le résultat négatif et on reformule.

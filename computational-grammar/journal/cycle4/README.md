# Journal CG01–37 · cycle 4 · 15 décembre 2026

[Journal initial](../Journal_CG01_CG37.md) · [Protocole](Plan.md) · [37 fiches préalables](axes.txt) · [Résultats détaillés](results.json) · [520 cas](cases.csv)

Chaque numéro ci-dessous reprend la fiche correspondante dans axes.txt, dans l’ordre question, hypothèse, acquis, méthode, prévision et contrôle. Les attentes sont des critères de test. Aucune prévision numérique rétrospective. Étude de machines abstraites, sans identification de mécanisme biologique. Les priorités restent inchangées.

## CG07-T04 · Coût minimal après la première perte

Prédiction du [protocole antérieur au calcul](https://github.com/csim-cognitive-labs/zeta24-grammar-biology-public/blob/d2a5fb5d9042e2ba091226873b71ab4a12d65e1e/computational-grammar/journal/cycle4/Plan.md) confirmée. Un changement peut resynchroniser la trajectoire, mais certaines boucles exigent des choix distincts répétés. Le coût compte uniquement les positions où les entrées diffèrent après la première divergence amont invisible en aval. Le minimum porte sur tous les préfixes admissibles et toutes les continuations qui maintiennent indéfiniment l’égalité aval.

| Classe exclusive | Cascades |
|---|---:|
| Aucune perte possible | 32 848 |
| Perte toujours temporaire | 3 120 |
| Coût nul | 29 048 |
| Coût minimal égal à un | 432 |
| Coût fini supérieur à un | 0 |
| Coût infini | 88 |

Les 65 536 classifications libres et communes sont comparées individuellement à T03. Les deux calculs utilisent des encodages de sommets différents. Sur les 520 cas restants, la recherche par budgets croissants et les distances à coûts 0 ou 1 concordent. Un coût fini équivaut à rejoindre une région où une suite commune est possible indéfiniment. Un chemin de coût minimum peut être simplifié en retirant ses cycles, donc 15 arêtes suffisent entre 16 sommets. Dans cases.csv, f et g sont les indices à partir de zéro des tables triées lexicographiquement sur quatre chiffres en base quatre. Chaque chiffre vaut deux fois l’état suivant plus la sortie. Les lignes suivent l’ordre état puis entrée.

## CG07-T05 · Analyse exploratoire après T04

Une infinité de différences pouvait encore laisser des pauses. Recherche de transitions communes sur les cycles accessibles, puis de toute transition commune vers un sommet autorisant une continuation infinie libre. Aucun cycle de ce type. Dans 16 cascades sur 88 aucune transition commune accessible ne conserve l’égalité. Dans 72 elle existe mais mène toujours à une impasse à terme. Le compteur « live common » de delay.py est donc absent de delay.log, ce qui signifie zéro. **Dans les 88 cascades, toute exécution qui maintient la perte indéfiniment exige des entrées différentes à chaque pas après la perte.** Les chemins finis expliquent pourquoi la seule présence d’une arête commune induirait en erreur. Aucune généralisation au-delà de deux états. Prochaine attaque, certifier la génération des premières pertes et la vérification des ensembles de sommets vivants pour chaque table.

## Lean 4.19.0

Exécuter `bash verify.sh` dans ce dossier. Le script recompile les cinq modules, génère les obligations de CG01, contrôle les axiomes et compare les calculs aux fichiers enregistrés. Les journaux CG27.log, causal.log, H10.log et Energy.log documentent la relance séparée de 59 + 5 + 7 + 6 théorèmes historiques. Le nouvel audit couvre 512 vérifications concrètes positives et négatives, une contradiction arithmétique et sept théorèmes dans Delay.lean. Axiomes autorisés uniquement propext, Classical.choice et Quot.sound.

exactBudget relie un préfixe de longueur fixée et budget borné à un test fini de survie commune. inclusion justifie la restriction des choix. repeated traite l’absence de continuation commune depuis chaque point du trajet. tailBound et eventualDifference excluent les retours sur une transition commune. everyDifference exclut toute entrée identique si chaque arête commune mène hors du noyau de survie libre. residual justifie la substitution à continuation déterministe identique. Les graphes concrets, les dénombrements CG07 et le calcul des minimums restent vérifiés par programmes. L’audit Lean ne certifie pas ces effectifs.

## Journal des autres fronts

| Axe | Test, attente et résultat | Interprétation et suite |
|---|---|---|
| 01 | Vérifier les 512 témoins et rejeter les inversions. 230 réalisations et 282 croisements acceptés, 512 contrôles rejetés. | Les inégalités croisées sont contradictoires. Le premier lancement a échoué sur un chemin de fichier, corrigé en restaurant la hiérarchie. Reste à prouver la complétude du générateur. |
| 02 | Comparer raffinement et mots séparateurs sur 46 656 tables à trois états. Accord sur 139 968 paires, dont 18 144 exigent deux lettres. | Les réponses immédiates peuvent cacher une différence de successeurs. Certifier le raffinement. |
| 03 | Deux recherches exhaustives de couvertures. Premier résultat de 478 gains au lieu de 444. | Le premier calcul fixait le défaut à zéro. En minimisant sur les deux défauts gratuits, 444 gains retrouvés. Conserver les deux conventions séparées puis certifier la minimalité dans Lean. |
| 04 | Pour ε=1, construire les deux potentiels opposés de distance à l’ancre. Sur 205 graphes connexes, diamètres maximaux 4, 6, 8, 10 dans 49, 108, 36, 12 cas. | Chaque arête ajoute au plus 2 entre solutions ancrées. Les distances atteignent la borne à mesures nulles. Les 307 graphes déconnectés laissent une translation libre. Reste à traiter les mesures non nulles. |
| 05 | Vérifier les quatre départs. Accord des deux critères. Chacun donne 7 536 produits irréductibles à quatre états. | Une distribution identique ne garantit aucune égalité individuelle. Comparer les changements par paire. |
| 06 | Tester tous les suffixes et leurs témoins de collision. 65 280 des 65 536 étiquetages exigent quatre lettres. | Une tâche arbitraire conserve rarement une symétrie de suffixe. Restreindre aux tâches structurées. |
| 08 | Sur 16 tâches, paire ordonnée, somme et OU permettent respectivement 16, 8 et 4 décisions. | Les collisions de l’agrégat réduisent le choix. Refaire avec mémoire. |
| 09 | Sur 4 096 couples de lectures à vocabulaire identique inclus vide, 2 800 désaccords. | Le vocabulaire ne contraint pas les étiquettes. Séparer accord imposé et acquis. |
| 10 | Parmi 256 codes, 2, 4 puis 16 restituent le premier attribut avec zéro, un ou deux autres attributs connus. | Le contexte réduit les collisions. Mesurer son coût. |
| 11 | Sur 81 matrices ternaires, 19 additives donnent 10 décisions distinctes au seuil zéro. | Le seuil fusionne des scores. Contrôler plusieurs seuils. |
| 12 | Sur 81 tâches et 15 partitions, 31 tâches demandent une seule classe et 50 en demandent deux. | Une action partagée économise la reconstruction des quatre situations. Étendre le nombre d’actions. |
| 13 | Sur 4 096 triplets, 392 conservent une tâche commune malgré la perte du code initial. | Une tâche peut ignorer les distinctions perdues. Tester plusieurs tâches simultanées. |
| 14 | Comparer 32 640 paires par parcours. 216 exigent trois lettres, 1 512 sont équivalentes. | Les préfixes courts laissent des états inexplorés. Certifier la borne et contrôler indépendamment les partitions. |
| 15 | Sur 256 générateurs, 228 dépendent des deux arguments, 12 de chacun seul et 4 sont constants. | La dépendance conjointe laisse ouverte la forme de l’interaction. Mesurer les contrastes. |
| 16 | Une sonde laisse deux paires de règles confondues, les deux sondes lèvent toutes les ambiguïtés. | Chaque point non observé reste libre. Chercher des familles contraintes. |
| 17 | Parmi 144 machines sensibles au passé, 120 distinguent des contenus à durée égale et 24 dépendent seulement de la durée. | La longueur peut expliquer une mémoire apparente du contenu. Poursuivre avec permutations à composition fixe. |
| 18 | Tous les sous-ensembles de requêtes vérifiés. k observations donnent exactement 2 puissance k profils. | Chaque bit libre double la famille. Tester une structure partagée. |
| 19 | Parmi 512 commutations, 256 règles diffèrent au déclencheur, 128 uniquement sur l’autre lettre, 128 jamais. | La comparaison aux deux lettres reproduit le constat précédent. Le déroulement dynamique complet avec nouvelle commutation reste ouvert. |
| 20 | De 1 à 10 lettres, le nombre de cardinalités de sortie distinctes passe de 2 à 13 avec un maximum de 14 à neuf. | Cette diversité ne croît pas strictement. Conserver les trajectoires individuelles avant toute extrapolation. |
| 21 | Les contrastes donnent 6 effets stables, 8 modulations et 2 inversions. | La dépendance conjointe de dix portes recouvre deux régimes. Tester la stabilité au bruit. |
| 22 | À chaque initialisation, 224 transitions silencieuses accessibles changent l’état et 224 le conservent. | Le filtre d’accessibilité retire 64 transitions par départ. Relier chaque changement à son futur. |
| 23 | Reconnaissance et silence distinguent le blocage de l’absence de reconnaissance sous ET. Deux réserves de 1 et 2 produisent 10 et 11 pour deux demandes unitaires. | La permission reste inconnue sans reconnaissance. Le premier succès ne révèle pas la réserve. Tester recharge et coûts cachés. |
| 24 | Après effacement de tout canal individuel, 0 paire sur 256 et 48 triplets sur 4 096 restent injectifs. | Deux bits doivent subsister pour distinguer quatre lettres. Calculer le coût de redondance. |
| 25 | À trois états, 12 312 changements silencieux restent équivalents, 69 984 se révèlent en une lettre et 11 016 en deux. | Le délai découle des futurs distincts. Restreindre aux transitions accessibles. |
| 26 | Sur quatre scores fixes, 0, 3 et 4 sont sensibles au concurrent pour le seuil, la victoire stricte et le verdict à trois valeurs. | Lire l’abstention change l’observation des égalités. Aligner les alphabets de verdict. |
| 27 | Les 256 couples de facteurs donnent 16 profils bruts, 81 avec un facteur lu, 256 avec les deux. | Fixer l’autre porte à vrai révèle un facteur dans le modèle ET. Tester une autre famille. |
| 28 | 604 classes non triviales de segments de longueur 1 à 4, à trace et état final identiques depuis chaque état accessible. Contrôle par toutes les suites de longueur trois. | L’état final suffit à poursuivre la lecture. Chercher des classes plus larges par quotient comportemental. |
| 29 | Les permutations changent les coïncidences dans 196 des 256 couples, à comptes constants. | L’alignement ajoute une information. Comparer à CG36. |
| 30 | Sur 448 couples machine–état accessible, AB et BA diffèrent 188 fois sur la trace seule, 120 sur les deux critères et 24 sur le futur seul. | Une permutation peut laisser une mémoire invisible. Chercher les suites séparatrices minimales. |
| 31 | Entre deux événements, 0 à 4 pauses. Aucun effet avec identité, 192 machines sensibles à la bascule et 144 à chacune des constantes. | Le temps discret agit par transition autonome. Distinguer durée et nombre de transitions. |
| 32 | Sur 256 transitions, 64 préservent les deux états actifs. 4 096 paires les préservent ensemble. | Depuis l’ensemble actif entier, toute rupture possède un témoin en un pas. Étudier un départ fixé. |
| 33 | Sur 65 536 couples, 25 600 changent le second message avec retour effectif. 15 360 autres réagissent seulement au retour forcé. | Une sensibilité potentielle peut ne jamais être sollicitée au premier échange. Dérouler plusieurs tours. |
| 34 | Une source copiée et deux sources parfaitement liées produisent la même table diagonale uniforme. La dissociation donne la table opposée. | Le lien parfait explique la confusion. Tester des dépendances partielles. |
| 35 | Parmi les 604 classes de CG28, 548 mêlent les parités et 404 les dernières lettres. | Les critères de lecture ne garantissent pas la décision externe. Calculer le raffinement minimal par tâche. |
| 36 | Les rotations relatives changent les coïncidences pour 180 couples. Aucune rotation commune ne les change. | Les rotations ne couvrent pas toutes les permutations. Les 16 cas supplémentaires de CG29 exigent une autre réorganisation. |
| 37 | Témoin binaire à deux instants. Copier directement la sortie, passer par un relais caché ou recopier la cause donne les mêmes traces. Forcer la première sortie sépare la cause commune des deux autres. | Le relais caché reste indiscernable. Une identification générale du dialogue reste ouverte. |

## Recoupements et décisions

1. CG07, CG17, CG25 et CG30 imposent de séparer égalité des émissions, égalité des futurs et liberté des entrées. Les unités comptées diffèrent. On ne peut additionner leurs effectifs.
2. CG08, CG12, CG13, CG28 et CG35 distinguent conservation d’une trace et conservation d’une tâche. Les segments de CG28 sont équivalents pour la machine étudiée. La parité et la dernière lettre sont des critères externes sur les entrées. Aucun sens biologique ne leur est attribué.
3. CG23, CG27, CG33 et CG37 montrent pourquoi l’observation passive seule peut confondre plusieurs mécanismes. Les tests de budget et de relais sont des témoins mathématiques limités. Aucun coût cellulaire mesuré.

Les fichiers de résultats suivent l’ordre des tests dans scan.py. Pour les distances, zéro désigne l’équivalence. CG04 utilise −1 pour les graphes déconnectés. CG03 fournit d’abord la convention à défaut libre puis le contrôle à zéro. Les comparaisons CG30 sont dans l’ordre différence de trace puis différence de futur. CG33 compare retour naturel puis sensibilité au forçage.

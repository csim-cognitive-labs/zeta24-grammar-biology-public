# Grammaires computationnelles · Registre des 27 axes
15 décembre 2026 · Cycle 2 · [Protocole](Plan27.md) · [Preuves](Cycle27.lean) · [Calculs](results27.json) · [Audit](audit27.log)

**Priorités inchangées.** P1 couvre CG07.2, CG07.3 et CG04.2. P2 couvre CG03.2, CG05.2 et CG06.2. P3 couvre CG02.2 et CG01.2. Les axes complémentaires restent actifs. Les décisions ci-dessous concernent des systèmes abstraits et déterministes. Une hypothèse réfutée dans ce cadre reste inscrite au registre.

## P1 · Délai et identifiabilité

**CG07.2 · Une différence masquée finit-elle toujours par réapparaître ?** Non. On compare deux entrées de même longueur, potentiellement différentes, dans une même cascade de deux machines binaires de Mealy initialisées à zéro. On attend le premier instant où les sorties amont diffèrent alors que les traces aval restent égales. Les deux entrées peuvent ensuite varier indépendamment. Le délai mesure le nombre de symboles supplémentaires avant que les sorties aval diffèrent. On examine toutes les premières collisions accessibles et le pire délai.

| Classe exclusive | Cascades sur 65 536 |
|---|---:|
| Aucune différence amont ne peut être masquée | 32 848 |
| Masquage possible, toujours levé au symbole suivant | 3 096 |
| Deux symboles supplémentaires suffisent toujours et sont parfois nécessaires | 24 |
| Au moins une paire de continuations infinies entretient le masquage | 29 568 |

Dans la dernière classe, une ambiguïté peut durer indéfiniment. D’autres continuations peuvent la lever. Ce résultat porte sur l’existence d’une trajectoire et ne mesure aucune fréquence naturelle. L’ancienne limite de cinq symboles concernait la première apparition d’une perte. Le délai étudié ici commence après cette apparition.

**CG07.3 · Pourquoi seize pas suffisent-ils pour tester la persistance ?** Chaque cascade possède quatre états internes combinés. Deux exécutions donnent seize couples. Après divergence amont, on garde les transitions ayant la même sortie aval. CG.finiteHorizon démontre, pour un graphe couvert par une liste de N sommets, qu’une marche de N arêtes depuis un sommet existe exactement quand une marche infinie y commence. CG.core élimine les sommets sans successeur restant. Cette procédure termine par récursion sur N. La recherche de cycle Python concorde avec le test de survie à seize pas. La construction du graphe à partir des deux machines, la recherche avant la première divergence et les effectifs restent à certifier de bout en bout.

**CG04.2 · Un ancrage suffit-il quand les données sont partielles ?** Chaque composante connexe non ancrée conserve sa propre constante libre. CG.componentFreedom donne les deux implications sur les différences de potentiels entiers. Pour une table additive, les potentiels sont les poids des lignes et les opposés des poids des colonnes. Vérification indépendante par rang rationnel. Sur 512 masques 3×3, les nombres de masques à 0, 1, 2, 3, 4 et 5 constantes libres sont respectivement 205, 168, 93, 36, 9 et 1. La compatibilité des scores avec le modèle est supposée. Les sorties seuillées restent ambiguës.

## P2 et P3 · Coût, contexte et certification

| Axe | Hypothèse attaquée et conséquence | Verdict et résultat | Suite décidée |
|---|---|---|---|
| CG03.2 | Des portes ponctuelles seraient déjà optimales même si des rectangles sont autorisés. | Réfuté. Sur 512 masques binaires 3×3, économie de 0, 1, 2, 3 portes dans 68, 252, 174, 18 cas. | Certifier les couvertures minimales, défaut gratuit et unité de coût identique. |
| CG05.2 | Les quatre états du produit seraient indispensables au départ fixé. | 7 536 paires sur 65 536 exigent les quatre. 47 616 n’atteignent jamais au moins un état. | Séparer accessibilité et fusion dans une preuve Lean. |
| CG06.2 | Le dernier symbole suffirait à reconnaître une classe d’histoires. | Seulement 4 des 16 étiquetages binaires sur deux lettres binaires. | Calculer la profondeur minimale quand la longueur augmente. |
| CG02.2 | Deux états aux mêmes réponses immédiates seraient fusionnables. | Vrai sur les 256 tables à deux états, 64 fusions. Avec seulement deux états, l’accord des deux lignes couvre tous les successeurs. | Étendre au-delà de deux états. Le raffinement Python reste à certifier. |
| CG01.2 | Tout masque cible 3×3 admettrait des poids additifs directs. | 230 jeux de poids et 282 certificats d’obstruction croisée, tous relus par un vérificateur séparé. | Porter le vérificateur en Lean. |

Les états accessibles des cascades CG05 sont au nombre de 1, 2, 3, 4 pour 6 144, 26 624, 14 848 et 17 920 paires respectivement. Parmi celles qui atteignent les quatre états, 10 384 permettent une fusion. CG03 autorise des rectangles arbitraires de lignes et colonnes, avec chevauchement. Trois rectangles suffisent toujours en traitant les lignes séparément.

## Axes complémentaires · Communication et pertinence

| Axe | Hypothèse et conséquence attendue | Résultat du test | Limite ou prochaine question |
|---|---|---|---|
| CG08 | Deux lecteurs individuellement insuffisants peuvent se compléter. | 1 248 succès conjoints sur 65 536 paires, confirmés par retrait de chaque canal. | Mesurer le coût d’une agrégation sans identité des canaux. |
| CG09 | Des vocabulaires disjoints permettraient une réception directe. | Sur 256 couples de sous-ensembles de quatre lettres, 16 émetteurs vides, 65 réceptions nulles, 110 partielles, 65 complètes. | Le recouvrement est une condition syntaxique. La signification reste ouverte. |
| CG10 | Lire le contenu impliquerait de connaître l’émetteur. | Sur 16 observations binaires d’un couple binaire, 2 identifient le contenu seul, 2 la source seule, 12 aucun des deux. | Étudier l’adressage avec un canal supplémentaire. |
| CG11 | Un seuil affine représenterait toutes les fonctions de deux entrées binaires. | 14 sur 16, deux obstructions. | Étendre la classe d’opérateurs. Aucune identité physique inférée. |
| CG12 | Une action possible par contexte suffirait après compression. | 716 succès sur 1 296. Dans 580 cas, le code fusionne des situations incompatibles. | CG.admissible exige une action commune par classe de code. Rechercher la séparation minimale nécessaire. |
| CG13 | Toute traduction exacte serait réversible. | Sur 256 couples de codes, 168 sans direction possible, 56 avec une seule et 32 avec les deux. | CG.translate caractérise la conservation de la cible. La sémantique doit être fixée. |
| CG14 | Les réponses jusqu’à deux lettres suffiraient pour prédire toutes les suivantes. | 36 des 40 groupes observés se scindent. 148 comportements futurs distincts sur 256 tables au départ zéro. | Calculer des suites séparatrices minimales. |

## Configuration, spécialisation et métagrammaire

Un générateur abstrait choisit une des quatre fonctions booléennes unaires pour chaque couple configuration–contexte binaire. Les 256 générateurs sont équipondérés par construction. Aucun rôle moléculaire ne découle de cet espace de fonctions.

| Axe | Hypothèse et conséquence attendue | Résultat du test | Limite ou prochaine question |
|---|---|---|---|
| CG15 | Une configuration commune imposerait la même règle dans tous les contextes. | À configuration zéro, 192 générateurs changent de règle. | CG.contextFree caractérise quand supprimer le contexte. |
| CG16 | Tout changement de règle serait visible sur une stimulation fixée. | Sur ces 192, 128 visibles et 64 silencieux pour l’entrée zéro. | Déterminer le nombre minimal d’entrées discriminantes. |
| CG17 | La réponse serait déterminée par l’entrée courante seule. | 144 machines sur 256 ont des réponses différentes à entrée égale selon l’histoire accessible. | Distinguer mémoire accessible et mémoire uniquement théorique. |
| CG18 | Observer chaque configuration sur une seule entrée identifierait le générateur. | 16 profils observés, chacun partagé par 16 générateurs. | Déterminer les observations nécessaires à l’identification. |
| CG19 | Un changement de règle active se verrait sur la lettre déclenchante. | Sur 512 changements d’indice, 128 règles identiques, 256 différences immédiates et 128 sur l’autre lettre seulement. | Séparer changement d’indice et modification fonctionnelle. |
| CG20 | Une mémoire finie ne pourrait produire qu’un nombre fini de traces. | Réfuté pour une entrée non vide. CG.traceSize et CG.unboundedLengths séparent toutes les longueurs. | Cette propriété faible ne démontre ni nouveauté ni richesse sémantique. |

## Sélection, inertie et mémoire silencieuse

| Axe | Hypothèse et conséquence attendue | Résultat du test | Limite ou prochaine question |
|---|---|---|---|
| CG21 | Sensibilité au contexte et au message seraient équivalentes. | 16 portes. 2 constantes, 2 sensibles uniquement au contexte, 2 uniquement au message, 10 aux deux. | Distinguer dépendance conjointe et sélection relative. |
| CG22 | Une sortie zéro garantirait l’absence de changement interne. | 256 changements sur 512 transitions silencieuses, parmi 1 024 transitions étiquetées. | Distinguer l’état de son effet futur. |
| CG23 | Toute sortie zéro prouverait un rejet après reconnaissance. | 768 sorties nulles dans le modèle reconnaissance ET permission. 512 sans reconnaissance et 256 avec blocage après reconnaissance. | L’observation externe seule ne tranche pas. |
| CG24 | Deux lecteurs binaires seraient incapables de distinguer quatre symboles. | 24 paires sur 256 y parviennent ensemble. | Étudier la perte d’un canal. |
| CG25 | Un changement silencieux ne modifierait jamais le comportement futur. | 192 des 256 changements silencieux mènent à un comportement futur différent, 64 restent indiscernables. | CG.latentChange caractérise l’existence d’une suite témoin. |
| CG26 | Une priorité individuelle fixe garantirait une sélection indépendante des concurrents. | Pour 3 des 4 scores fixés, varier le concurrent modifie la sélection stricte. Égalité = abstention. | Résultat relatif à la règle imposée, aucune identification d’une attention neuronale. |
| CG27 | La table de réponses complète identifierait la sélection interne. | Les 16 tables directes sont reproductibles par deux portes en série logique. 15 ont plusieurs décompositions, la table nulle en a 81. | CG.gateAmbiguity prouve la non-unicité dès qu’il existe une sortie nulle. |

## Reproduction et portée

Exécuter `bash verify27.sh` avec Lean 4.19.0, Lake, Python 3.9+, Bash et GNU coreutils. Le contrôle reconstruit CG01–08, examine les axiomes des nouveaux théorèmes, reproduit les calculs et compare les fichiers. Les résultats Python ne constituent pas des effectifs certifiés par Lean. Le protocole est versionné avant les nouvelles expériences. Ce cycle réutilise des univers déjà étudiés.

Aucune hypothèse concernant l’ADN, le décodage cellulaire, un mécanisme pathologique ou une architecture Transformer biologique n’est validée par ces calculs. La distinction entre réception, reconnaissance, pertinence et réponse reste une question d’interprétation empirique indépendante.

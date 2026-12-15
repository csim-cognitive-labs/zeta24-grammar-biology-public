# CG01 · Quand une grammaire admet-elle un calcul neuronal exact ?

**15 décembre 2026 · Rapport de recherche · Systèmes abstraits**

## Conclusion

L’intuition conduit à deux questions séparables. La représentation conserve-t-elle l’information nécessaire au prochain calcul ? Si oui, quelle architecture suffit pour l’exécuter ? Le théorème CG.observedNetwork donne une condition nécessaire et suffisante pour une classe précise. Il porte sur le comportement observable, sans identifier le mécanisme physique.

## Modèle choisi

Une grammaire est ici une transition déterministe totale f : S × A → S. S désigne les états et A les messages. Après chaque lecture, l’état suivant devient l’entrée du pas suivant. L’observation e : S → B est surjective, autrement dit B ne contient que les codes utilisés. B et A sont finis. Chaque code et chaque message est représenté par un vecteur binaire dont une seule coordonnée vaut 1.

La couche directe calcule pour chaque cible t la décision

**sortie(t) = 1 si et seulement si U[t,e(s)] + V[t,a] ≥ 0.**

Les poids sont entiers, le biais peut être absorbé dans U. Le réseau doit renvoyer exactement le bon vecteur à chaque pas, pour tout état initial et tout mot fini. Le critère ne couvre ni un argmax général, ni une entrée déjà enrichie de produits état-message, ni une mémoire externe.

## Théorème central · CG.observedNetwork

Une telle réalisation existe si et seulement si les deux conditions suivantes tiennent simultanément.

1. **Stabilité.** Si e(s) = e(r), alors e(f(s,a)) = e(f(r,a)) pour tout a. Une violation interdit toute transition déterministe exacte utilisant uniquement le code et le message courant, quelle que soit sa profondeur.
2. **Emboîtement.** Pour toute cible t, former C(t,a) = {s | e(f(s,a)) = t}. Pour chaque paire de messages a et b, l’un des deux ensembles C(t,a) et C(t,b) doit contenir l’autre. Le sens de l’inclusion peut dépendre de la cible et de la paire.

**Pourquoi ?** À cible fixée, les poids des messages sont ordonnés. Augmenter ce poids conserve toutes les activations déjà positives. Réciproquement, la stabilité donne une transition sur les codes. Sur cet ensemble fini, le nombre de codes activés par une colonne ordonne ses supports emboîtés. Une inclusion stricte augmente ce nombre. Chaque ligne admet donc un seuil séparant ses colonnes positives et négatives. La simulation à chaque pas s’étend par induction à toute longueur.

**Si seule la seconde condition échoue**, une couche cachée de coïncidence suffit. Elle détecte les couples code-message au seuil 2. La sortie effectue un OU sur les couples conduisant à la cible. CG.exactWords formalise cette construction sur la table déterministe, avec une liste couvrant tous les couples et des entrées valides. Une énumération sans doublons fournit une borne de |B| × |A| unités cachées. Aucune minimalité de largeur n’est revendiquée.

## Résultats exhaustifs

H1, simulation avec couche cachée, est démontrée. H2, universalité de la couche directe, est réfutée. H3, suffisance de l’emboîtement pour deux messages, est démontrée et étendue aux alphabets finis. H4, possibilité de toute fusion d’états, est réfutée.

| États | Messages | Tables | Couche directe | Obstruction | Transitions testées avec couche cachée |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 16 | 14 | 2 | 64 |
| 3 | 2 | 729 | 393 | 336 | 4 374 |
| 2 | 3 | 64 | 46 | 18 | 384 |
| 3 | 3 | 19 683 | 4 443 | 15 240 | 177 147 |

Les 20 492 tables étiquetées ont été parcourues entièrement. Les 181 969 transitions à couche cachée concordent. Les trois premières lignes ajoutent 84 277 contrôles de mots de longueur 0 à 4, état initial compris. La quatrième ligne est testée sur les transitions seules. La preuve Lean porte sur toutes les longueurs. Le calcul Python des effectifs est reproductible, sans certification Lean des dénombrements.

## Compression et mémoire

Sur 729 tables à trois états et deux messages, les huit observations binaires donnent 5 832 couples table-observation. Parmi eux 2 808 sont stables, dont 1 458 observations constantes. L’analyse complémentaire suivante, ajoutée après le protocole initial, porte uniquement sur les 4 374 couples utilisant les deux codes. Elle énumère aussi les 16 transitions binaires candidates.

| Verdict | Couples | Conséquence |
|---|---:|---|
| Code instable | 3 024 | Une information utile est perdue. Augmenter la profondeur seule échoue. |
| Stable et direct | 1 254 | Une couche additive suffit. |
| Stable avec obstruction | 96 | Le code convient. Une interaction non additive est nécessaire dans cette architecture et une couche cachée suffit. |

Ces fréquences décrivent des tables étiquetées, sans pondération naturelle. Elles ne mesurent aucune fréquence biologique.

## Carte des 14 preuves

- CG.simulation, CG.coincidence, CG.exactStep et CG.exactWords relient la coïncidence locale à la simulation séquentielle.
- CG.necessary, CG.twoInputs et CG.obstruction donnent la condition nécessaire, le cas binaire et la réfutation d’universalité.
- CG.monoScore, CG.strictScore, CG.cut et CG.finiteCriterion établissent la réciproque finie.
- CG.compression, CG.networkCriterion et CG.observedNetwork relient mémoire, représentation et calcul direct.

Le fichier audit.log donne les dépendances par théorème. Le choix classique intervient dans des preuves d’existence. Le calcul explicite des poids figure dans enumerate.py. La correspondance entre le programme Python et le code Lean n’est pas elle-même certifiée.

## Suites proposées

1. **CG02 · Mémoire minimale.** Distinguer égalité du code actuel et égalité de toutes les observations futures. Prouver que le quotient par égalité des futurs est le plus grossier compatible avec les sorties. Rejeter toute réduction pour laquelle un mot séparateur subsiste.
2. **CG03 · Largeur.** Borner le nombre de portes de coïncidence nécessaires après compression. Comparer les bornes à une recherche exhaustive sur petits automates. Toute architecture exacte plus petite réfute une prétention de minimalité.
3. **CG04 · Identifiabilité.** Formaliser les changements de coordonnées préservant les trajectoires. Distinguer représentation possible et identification unique d’une matrice. Une seconde paramétrisation distincte de comportement identique suffit à réfuter l’unicité brute.

## Portée pour les travaux sur les jonctions

L’[article du projet](https://github.com/csim-cognitive-labs/zeta24-grammar-biology-public/blob/main/docs/article_en.md) décrit des contacts structuraux le long des séquences. Il ne donne pas une table causale de messages entrants et sortants. Aucun résultat de CG01 ne permet d’attribuer un forward à l’ADN, une temporalité aux contacts, un apprentissage ou des poids biologiques uniques. Le résultat mathématique porte sur une machine déterministe au vocabulaire fixé. Il n’établit aucune priorité scientifique.

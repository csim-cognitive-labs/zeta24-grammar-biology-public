# Zeta24 Grammar Biology · Journal du cycle 5
15 décembre 2026 · [Protocole préalable](https://github.com/csim-cognitive-labs/zeta24-grammar-biology-public/blob/ae47370be3a034c580990b748706e641e5422b7f/computational-grammar/journal/cycle5/Plan.md) · [Cycle 4](../cycle4/README.md)

## CG07-T06 · Deux différences peuvent être nécessaires et suffisantes

La conjecture issue des 520 cas du cycle 4 ne se généralise pas. Dans les 65 536 cascades de deux machines binaires à deux états, 432 imposaient une seule différence supplémentaire au minimum et 88 imposaient des différences à chaque pas pour prolonger le masquage indéfiniment. Les 520 excluaient les cascades où des entrées identiques suffisaient ensuite. Tous ces effectifs restent computationnels.

**Prédiction et méthode.** Un état additionnel peut imposer deux choix successifs avant de rejoindre une trajectoire commune. Recherche déterministe pseudo-aléatoire, graine 20261215, alternant les tailles (2,3), (3,2), (3,3). Arrêt au premier contre-exemple, au tirage 85. L'existence est établie, aucune fréquence ne peut se déduire de cet arrêt.

**Témoin.** Tables de Mealy f = (3,0,3,2) et g = (4,5,0,2,3,0), initialisation zéro. Chaque ligne suit l'ordre état puis entrée. Un chiffre vaut deux fois l'état suivant plus le bit émis. Le premier bit émis alimente g. On compare deux exécutions. Une perte survient dès que f donne des bits distincts et que les sorties de g restent identiques depuis le début. Le coût compte les positions d'entrée différentes strictement après cette première perte. Les entrées antérieures sont libres.

**Contrôle inférieur.** Deux calculs, distance et expansion par budget, donnent 2. Dans Witness.lean, invariant couvre tout préfixe sans divergence. Pour chacune des premières pertes possibles, lower exclut même une continuation masquée de six pas à coût au plus un. Le test path parcourt les quatre paires de bits possibles et décrémente le budget à chaque paire différente.

**Contrôle supérieur.** Un état conjoint vaut trois fois l'état de f plus celui de g. Une paire d'états conjoints vaut six fois le premier plus le second. Une paire d'entrées vaut deux fois le premier bit plus le second. upper vérifie le parcours 0 → 14 → 7 → 4, première perte au dernier pas, puis 4 → 16 → 21 → 35 → 28 → 28. Les paires d'entrées sont 3, 3, 2 puis 2, 1, 3, 3 et 0 répété. Les deux premières transitions après la perte coûtent chacune un. La boucle finale est gratuite. unlimited prouve la survie à horizon n+4 pour tout naturel n.

**Décision.** Prévision confirmée. Conserver la classification du cycle 4 dans son domaine. Rechercher une famille à coût minimal arbitraire et établir des bornes en fonction des deux tailles. CG07-T07 reste ouvert pour la certification intégrale des effectifs historiques.

## CG30-T02 · Mémoire invisible de l'ordre

L'attente d'un délai d'une lettre dans les 24 cas silencieux à deux états est confirmée. Comparer 01 et 10 depuis chaque état accessible, retenir les traces égales et chercher le plus court suffixe qui donne des traces distinctes. Sur les 46 656 tables à trois états, 115 776 couples table–état accessible sont examinés. 11 872 couples se séparent après une lettre et 1 848 en exigent deux. Les 102 056 autres ne satisfont pas le critère de divergence future après trace égale. La première lettre ne suffit donc plus toujours. Suite, certifier la borne par raffinement de partitions.

## CG28-T02 et CG35-T02 · Composition et tâche

Les signatures donnent la trace et l'état final pour chaque état initial. assoc et congr prouvent l'associativité et la substitution pour des signatures égales sur tout le domaine. Pour les machines du test, le domaine utilisé est l'ensemble accessible, fermé par transition. Les calculs comparent des mots de même longueur, de une à quatre lettres. Une classe non triviale contient au moins deux mots.

Pour restituer conjointement parité du mot et dernière lettre, les 604 classes non triviales du cycle 4 se répartissent en 8, 396, 12 et 188 classes requérant respectivement 1, 2, 3 et 4 subdivisions. La prévision de quatre subdivisions est confirmée. Chaque couple de réponses distinct exige une subdivision et le regroupement par couple suffit. Suite, déterminer le coût minimal d'un raffinement compatible avec la concaténation.

## CG33-T02 · Effets retardés du retour

Comparer l'émission avec retour du destinataire combiné par XOR à l'entrée suivante et l'émission sans retour, mêmes entrées externes. Le parcours en largeur des états joints explore tous les préfixes pertinents avant la première différence. Sur 65 536 couples, le premier message distinguable le plus précoce est le deuxième pour 25 600, le troisième pour 12 512, le quatrième pour 3 024, le cinquième pour 528, le sixième pour 72. Les 23 800 restants sont indiscernables par cette lecture. Le contrôle reproduit le cycle 4. La prévision d'effets tardifs est confirmée pour 16 136 couples supplémentaires. Un retour forcé au cycle 4 répondait à une autre question. Suite, distinguer les relais cachés par des lectures supplémentaires.

## Validité et reproduction

Exécuter `bash verify.sh` avec Lean 4.19.0 et Python 3.12. Neuf déclarations auditées, sans trou de preuve. Les comptages de fronts.py restent computationnels. Les résultats concernent des automates déterministes. Ils n'établissent ni une transmission moléculaire, ni une architecture neuronale des cellules, ni une grammaire biologique causale. Les résultats antérieurs sur les protéines et sur les gènes exigent leurs propres sources et contrôles.

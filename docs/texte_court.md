# Texte court — communauté Lean / bio

On ne classe pas la protéine, elle est déjà connue. On étudie la dynamique des
mouvements le long de la séquence et les interactions entre objets.

Méthode héritée de Zeta24 (grammaires pondérées, transitions, jonctions,
défaut local), appliquée à 249 protéines AlphaFold, 98 926 résidus.

Résultat : la trajectoire dominante S→H→S fait naître l'interaction à
l'entrée (+0,71) et la rompt à la sortie (−0,72). Métrique de jonction 0,323 ;
contrôles permutation / runs / markovien ≈ 0 ; bootstrap IC [0,293 ; 0,357] ;
split-half 0,322 / 0,324. La dynamique améliore la prédiction du degré
d'interaction au-delà de la composition (AUC 0,688 vs 0,674), pas celle de la
confiance AlphaFold.

Ce qui se décide à la jonction d'entrée prédit toute la trajectoire. C'est
l'analogue protéique du premier partagé.

Prochaines étapes : réplication sur 2 000 protéines, extensions épissage /
enhancers / mutations, formalisation Lean des identités de trajectoire.

Critiques et réplications bienvenues — y compris négatives.

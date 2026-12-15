# Grammaires computationnelles · Plan de recherche CG01–CG07
15 décembre 2026 · Charles Similia · Bilan après exécution du premier cycle

**Décision principale.** Donner la priorité au délai de lecture (CG07) et à l’identifiabilité (CG04). Une réponse identique à une échéance choisie ne garantit ni la conservation de chaque distinction intermédiaire, ni l’unicité des paramètres qui ont produit cette réponse.

## 1. Hypothèses et décisions par axe

| Sujet | Hypothèse examinée | Conséquence si vraie | Résultat attendu et critère de décision | Résultat obtenu |
|---|---|---|---|---|
| CG01 · Grammaire et réseau | Un code stable et des supports emboîtés par cible caractérisent la couche directe additive à seuils. | Séparer perte de mémoire et limite de l’architecture. | Équivalence sur tous les mots, rejet à la première divergence. | Démontré sous les hypothèses de CG.observedNetwork. Sur 19 683 tables 3×3 à trois sorties, 4 443 sont directes. |
| CG02 · Mémoire et réponse | Deux états peuvent être fusionnés exactement si leurs réponses futures coïncident sur toute suite. | Réduire la mémoire sans modifier les réponses. | Construire le code canonique et montrer sa minimalité. | Démontré pour une sortie non vide. 64 tables binaires sur 256 ont une seule classe, 192 en ont deux. |
| CG03 · Largeur | Des portes reconnaissant chacune un seul couple et une valeur par défaut gratuite suffisent avec N moins la fréquence maximale de sortie. | Choisir le défaut le plus fréquent minimise le nombre de portes de cette famille. | Borne inférieure et construction qui l’atteint. Un masque valide plus court invaliderait la formule. | Démontré pour ce coût. Les 19 683 tables concordent. La largeur varie de 0 à 6. |
| CG04 · Matrices | Les scores additifs complets identifient les poids à une constante près. Le seuillage pourrait conserver cette propriété. | Un ancrage éliminerait l’ambiguïté. | Prouver l’unicité ancrée et chercher des collisions après seuillage. | Unicité pour les scores. Réfutation pour les décisions. Les 14 tables de décision observées sont toutes ambiguës. |
| CG05 · Composition | Le regroupement de trois entités préserve la trace. Les quatre états d’une paire binaire pourraient toujours être nécessaires. | Regrouper les transformations puis minimiser leur mémoire. | Associativité sur les traces et décompte vérifié par deux méthodes. | Associativité démontrée. 46 112 des 65 536 paires admettent moins de quatre classes. |
| CG06 · Reconnaissance | Un décodeur exact de la catégorie connu/inconnu existe si et seulement si chaque code regroupe une catégorie unique. | Distinguer une information absente du code d’une erreur de décision. | Équivalence et comparaison avec tous les décodeurs. | Démontré. 60 des 256 couples étiquetage–encodeur admettent un décodeur exact. |
| CG07 · Propagation | La fidélité du lecteur sur les seules traces produites suffit. Trois entrées pourraient suffire à détecter toutes les pertes. | Restreindre les vérifications à ce que l’amont peut produire et calibrer l’horizon. | Prouver le critère local. Réfuter l’horizon fixe par une divergence manquée. | Critère démontré. 776 pertes échappent au test de longueur exactement trois. 464 échappent à tous les tests de longueur au plus trois. |

## 2. Interprétation et limites

**CG03.** N est le nombre de couples dans une liste exhaustive sans doublons. Chaque porte sélectionnée restitue la bonne cible sur son propre couple. Hors sélection, le décodeur renvoie le défaut. La preuve Lean porte sur le coût combinatoire d’un masque. Elle ne donne aucune borne inférieure pour des portes partageant plusieurs couples, des réseaux profonds ou des décodeurs payants. Une couche directe de CG01 et les portes de CG03 ont des coûts différents.

**CG04.** Pour une cible fixée, le score brut est S(x,y) = u(x) + v(y). Deux décompositions du même score diffèrent par u′ = u + k et v′ = v − k. Un ancrage de u suffit. Toute la table additive se reconstruit par S(x,y) = S(x,y₀) + S(x₀,y) − S(x₀,y₀). Cette identité suppose l’additivité. Sur 625 quadruplets entiers entre −2 et 2, on trouve 369 tables de scores et 14 tables binaires. La normalisation peut sortir de cet intervalle. Les décisions ne suffisent donc pas à retrouver la matrice. Une réalisation neuronale compatible ne prouve aucune identité de mécanisme.

**CG05–07.** Les entités sont des machines de Mealy déterministes à deux états, deux entrées et deux sorties. Les 256 tables donnent 65 536 paires ordonnées. Pour CG05, les quatre états initiaux du produit comptent. Les effectifs pour une à quatre classes sont 12 288, 22 016, 11 808 et 19 424. Le raffinement des partitions concorde avec l’examen des 15 partitions possibles. Pour CG06, toutes les étiquettes sont fournies à l’avance sur quatre symboles. Ce résultat ne traite pas la détection statistique de nouveauté.

Pour CG07, les deux machines commencent à zéro. Une perte survient si deux mots de même longueur donnent des traces amont différentes mais des traces aval identiques. Les mots de longueurs différentes ont des traces de longueurs différentes. L’analyse sur toutes les longueurs est une extension exploratoire du protocole initial limité à trois.

| Cas exclusifs sur toutes les longueurs | Paires |
|---|---:|
| Lecteur globalement injectif | 20 480 |
| Lecteur seulement fidèle sur l’image, plusieurs traces possibles à une même longueur | 1 808 |
| Fidélité locale triviale, une seule trace par longueur, sans injectivité globale | 10 560 |
| Perte observable à au moins une longueur | 32 688 |

| Première perte | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Paires | 16 384 | 13 056 | 2 784 | 448 | 16 |

**Pourquoi 776 et 464 ?** Parmi les 776 pertes manquées à longueur exactement trois, 184 commencent à la première entrée et 128 à la deuxième. À longueur trois, le lecteur sépare les traces. Les 448 + 16 autres apparaissent plus tard. Une observation terminale peut donc masquer un délai de restitution. Une collision à un horizon donné ne prouve pas une perte définitive.

La recherche en largeur mémorise les deux états amont et le même état aval tant que les traces amont sont égales. À la première lettre amont distincte, une sortie aval égale donne immédiatement un témoin. Une sortie aval différente sépare définitivement les préfixes. Les états déjà visités peuvent être écartés. Le parcours termine sur huit triplets au plus. Une seconde énumération directe de tous les mots de longueur 1 à 5 confirme chaque plus court témoin. Le maximum 5 est propre à ce domaine. Le code de recherche et les dénombrements sont en Python. Lean certifie le critère abstrait de fidélité locale.

## 3. Prochain cycle et critères d’arrêt

| Priorité | Axe | Action proposée | Livrable attendu et condition de rejet |
|---|---|---|---|
| 1 | CG07 | Formaliser le parcours des triplets et la fidélité avec délai borné. | Preuve de terminaison et de complétude. Séparer collision temporaire et indistinction durable. Rejeter toute borne contredite par un témoin. |
| 1 | CG04 | Étendre l’identification aux scores partiellement observés. | Caractériser les composantes d’observation indépendantes et donner un certificat d’ambiguïté si les données sont insuffisantes. |
| 2 | CG03 | Autoriser des portes partagées sur des rectangles de couples. | Comparer le coût exact au coût ponctuel et produire un certificat de minimalité avant toute généralisation. |
| 2 | CG05 | Restreindre les produits à un état initial fixé. | Mesurer séparément suppression des états inaccessibles et fusion des états équivalents. |
| 2 | CG06 | Étudier une étiquette dépendant de l’historique. | Identifier le plus petit historique suffisant ou fournir deux historiques indiscernables exigeant des réponses différentes. |
| 3 | CG02 | Rendre le quotient canonique fini et exécutable. | Certifier le raffinement en Lean et reproduire les 256 partitions. |
| 3 | CG01 | Produire automatiquement les poids ou une obstruction. | Vérifier le certificat pour chaque cible sur les 20 492 tables d’origine. |

## 4. Portée biologique et traçabilité

Le [registre de preuves](https://github.com/csim-cognitive-labs/zeta24-grammar-biology-public/blob/main/docs/evidence_registry_en.md) rapporte une association structurale aux interfaces. La direction du message, sa nature, le rôle de l’état, l’identité d’un opérateur physique, l’apprentissage et l’interprétation pathologique restent ouverts. Le suivi documentaire doit distinguer chacune de ces affirmations et exclure toute conclusion causale dérivée des seules tables abstraites. Aucune expérience biologique ici.

Reproduction avec Lean 4.19.0 et Python 3.9 ou ultérieur via `bash verify07.sh`. Le protocole initial et son empreinte précèdent l’exécution locale. Cette empreinte ne fournit aucun horodatage externe. Les preuves sont une formalisation du projet, sans revendication de priorité scientifique.

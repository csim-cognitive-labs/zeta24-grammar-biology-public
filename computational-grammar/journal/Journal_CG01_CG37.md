# Journal des tentatives · CG01 à CG37

15 décembre 2026 · Systèmes abstraits déterministes. P1 reste CG07 et CG04, P2 CG03, CG05 et CG06, P3 CG02 et CG01. Les autres axes restent actifs.

**Lecture.** T01 et T02 reprennent les archives disponibles. Les propositions testées indiquent ce qui aurait dû arriver si elles étaient vraies. Les raisons présentées pour ces essais sont des analyses rétrospectives. Aucune conviction personnelle antérieure n’est reconstituée. CG07-T03 dispose d’une prédiction enregistrée avant calcul. Les fiches P sont des projets. Un résultat absent reste inconnu.

**Tenue du journal.** À chaque tentative, suivre [la règle de consignation](Attentes.md). Ajouter un fichier portant l’identifiant de l’essai et relier le résultat à son protocole. Conserver les versions historiques. Les numéros T désignent les cycles locaux et ne remplacent pas les numéros de théorèmes.

## CG07-T03 · La liberté de choisir la suite change-t-elle le verdict ?

**Avant calcul.** [Prédiction archivée](https://github.com/csim-cognitive-labs/zeta24-grammar-biology-public/blob/c03c62060f3bc47c890f887d086ee3a3da40dc33/computational-grammar/journal/Attentes.md). J’attendais une réduction stricte. Deux lettres différentes peuvent compenser un écart d’état. Rien ne garantissait que cette liberté serait indispensable dans une seule cascade. Aucun effectif précis annoncé.

**Méthode.** Reprendre les 65 536 couples ordonnés de machines binaires à deux états, au départ zéro. Autoriser des entrées distinctes jusqu’à la première divergence amont invisible en aval incluse. Ensuite comparer toutes les paires de lettres à la seule diagonale. Chercher un cycle accessible et, séparément sur le même graphe, une marche de 16 pas. Un seul cycle suffit pour établir la possibilité d’un masquage infini.

**Tentative a · interrompue.** L’extraction du programme a laissé un appel à colors non défini et omis l’ajout de la ligne de transitions. Aucun décompte valide. Suppression des lignes de minimisation étrangères au test et restauration de t.append(row). Prédiction inchangée.

**Tentative b · terminée.** Exécuter `python3 cg07.py` et comparer à [CG07.log](CG07.log). False désigne les suites libres, True la suite commune.

| Verdict par cascade | Libres | Commune |
|---|---:|---:|
| Aucun masquage possible | 32 848 | 32 848 |
| Levé en un pas au plus après perte | 3 096 | 3 400 |
| Deux pas parfois nécessaires et toujours suffisants | 24 | 240 |
| Persistance infinie possible | 29 568 | 29 048 |

**Écart et décision.** Baisse stricte confirmée. Pour 520 cascades, toute paire qui maintient indéfiniment le masquage doit différer au moins une fois après la perte. L’inclusion a été vérifiée cascade par cascade. Les variations des deux lignes de délai sont des soldes, elles ne donnent pas les trajectoires individuelles. Les deux critères concordent mais partagent la construction du graphe. La certification Lean complète reste ouverte.

**Suite CG07-T04.** Autoriser au plus k positions différentes après la perte. Mesurer le plus petit k donnant accès à un cycle diagonal. Si aucun chemin n’atteint un tel cycle, toute persistance exige une infinité de différences. L’analyse doit répartir exactement les 520 cas.

## Archives et décisions par axe

### CG01 · Couche directe

Quand une couche suffit-elle ?

**CG01-T01.** Un code stable et des supports emboîtés par cible caractérisent la couche directe additive à seuils. Séparer perte de mémoire et limite de l’architecture. **Attendu.** Équivalence sur tous les mots, rejet à la première divergence. **Obtenu.** Démontré sous les hypothèses de CG.observedNetwork. Sur 19 683 tables 3×3 à trois sorties, 4 443 sont directes.

**CG01-T02 · Proposition testée.** Tout masque cible 3×3 admettrait des poids additifs directs.

**Résultat.** 230 jeux de poids et 282 certificats d’obstruction croisée, tous relus par un vérificateur séparé.

**Méthode et analyse de l’écart.** Chercher des poids ou un croisement pour chaque masque. Ajuster les biais semble permettre de choisir les lignes séparément. Les poids des colonnes leur imposent pourtant un ordre commun.

**Décision.** Porter le vérificateur en Lean.

**CG01-P · Hypothèse.** Les supports emboîtés caractérisent la décision additive par cible.

**Attaque.** Porter en Lean le vérificateur de poids et de croisements. Inverser les certificats valides comme contrôle négatif.

**Résultat attendu et contrôle.** Attendu, accepter les 512 bons certificats. Une acceptation erronée invalide le vérificateur.

### CG02 · Mémoire minimale

Quels états peuvent être confondus ?

**CG02-T01.** Deux états peuvent être fusionnés exactement si leurs réponses futures coïncident sur toute suite. Réduire la mémoire sans modifier les réponses. **Attendu.** Construire le code canonique et montrer sa minimalité. **Obtenu.** Démontré pour une sortie non vide. 64 tables binaires sur 256 ont une seule classe, 192 en ont deux.

**CG02-T02 · Proposition testée.** Deux états aux mêmes réponses immédiates seraient fusionnables.

**Résultat.** Vrai sur les 256 tables à deux états, 64 fusions. Avec seulement deux états, l’accord des deux lignes couvre tous les successeurs.

**Méthode et analyse de l’écart.** Comparer réponses et partitions stables. Sur deux états, l’accord des deux lignes couvre tous les successeurs. Ce raisonnement cesse de couvrir un troisième état.

**Décision.** Étendre au-delà de deux états. Le raffinement Python reste à certifier.

**CG02-P · Hypothèse.** La partition stable la plus grossière conserve toutes les réponses futures.

**Attaque.** Comparer raffinement et recherche de mots séparateurs sur les 46 656 tables à trois états, deux entrées et deux sorties.

**Résultat attendu et contrôle.** Attendu, mêmes classes finales. Toute divergence impose un mot témoin et bloque la certification.

### CG03 · Coût des unités

Quel gain reste possible avec des unités partagées ?

**CG03-T01.** Des portes reconnaissant chacune un seul couple et une valeur par défaut gratuite suffisent avec N moins la fréquence maximale de sortie. Choisir le défaut le plus fréquent minimise le nombre de portes de cette famille. **Attendu.** Borne inférieure et construction qui l’atteint. Un masque valide plus court invaliderait la formule. **Obtenu.** Démontré pour ce coût. Les 19 683 tables concordent. La largeur varie de 0 à 6.

**CG03-T02 · Proposition testée.** Des portes ponctuelles seraient déjà optimales même si des rectangles sont autorisés.

**Résultat.** Réfuté. Sur 512 masques binaires 3×3, économie de 0, 1, 2, 3 portes dans 68, 252, 174, 18 cas.

**Méthode et analyse de l’écart.** Minimiser les couvertures. Le coût ponctuel suppose une unité par case. Un rectangle homogène peut en couvrir plusieurs.

**Décision.** Certifier les couvertures minimales, défaut gratuit et unité de coût identique.

**CG03-P · Hypothèse.** Une couverture par rectangles peut réduire le coût ponctuel.

**Attaque.** Certifier pour chaque masque une couverture de taille k et l’impossibilité à k−1. Garder le même coût par unité.

**Résultat attendu et contrôle.** Attendu, 444 gains certifiés. Une couverture plus courte réfute la minimalité annoncée.

### CG04 · Identification

Une matrice reste-t-elle identifiable avec des scores incertains ?

**CG04-T01.** Les scores additifs complets identifient les poids à une constante près. Le seuillage pourrait conserver cette propriété. Un ancrage éliminerait l’ambiguïté. **Attendu.** Prouver l’unicité ancrée et chercher des collisions après seuillage. **Obtenu.** Unicité pour les scores. Réfutation pour les décisions. Les 14 tables de décision observées sont toutes ambiguës.

**CG04-T02 · Proposition testée.** Un ancrage devrait fixer tous les poids compatibles comme dans une table complète.

**Résultat.** Sur 512 masques, 205 identifications exactes. Le rang rationnel confirme les libertés restantes.

**Méthode et analyse de l’écart.** Comparer composantes et rang. La propagation d’un ancrage suit les arêtes observées. Chaque composante isolée conserve son propre décalage.

**Décision.** Passer aux erreurs bornées.

**CG04-P · Hypothèse.** Une composante connectée borne l’erreur après ancrage si les écarts sont bornés.

**Attaque.** Sur les 512 graphes, imposer des erreurs de valeur absolue au plus ε. Comparer les amplitudes compatibles à deux fois ε multiplié par la distance à l’ancre.

**Résultat attendu et contrôle.** Attendu, borne finie pour les sommets reliés. Une violation réfute la borne ou révèle des contraintes incohérentes.

### CG05 · Composition

Quelle part du gain vient du point de départ ?

**CG05-T01.** Le regroupement de trois entités préserve la trace. Les quatre états d’une paire binaire pourraient toujours être nécessaires. Regrouper les transformations puis minimiser leur mémoire. **Attendu.** Associativité sur les traces et décompte vérifié par deux méthodes. **Obtenu.** Associativité démontrée. 46 112 des 65 536 paires admettent moins de quatre classes.

**CG05-T02 · Proposition testée.** Les quatre états du produit seraient indispensables au départ fixé.

**Résultat.** 7 536 paires sur 65 536 exigent les quatre. 47 616 n’atteignent jamais au moins un état.

**Méthode et analyse de l’écart.** Compter états atteints puis classes futures. Le produit compte toutes les combinaisons, y compris les états inaccessibles ou indiscernables.

**Décision.** Séparer accessibilité et fusion dans une preuve Lean.

**CG05-P · Hypothèse.** Accessibilité puis équivalence des futurs suffisent pour minimiser une cascade initialisée.

**Attaque.** Répéter pour les quatre départs. Comparer réduction en deux phases et minimisation directe des états atteints.

**Résultat attendu et contrôle.** Attendu, mêmes comportements et même minimum par départ. Une trace divergente interdit la fusion.

### CG06 · Reconnaissance

Combien de symboles passés faut-il conserver ?

**CG06-T01.** Un décodeur exact de la catégorie connu/inconnu existe si et seulement si chaque code regroupe une catégorie unique. Distinguer une information absente du code d’une erreur de décision. **Attendu.** Équivalence et comparaison avec tous les décodeurs. **Obtenu.** Démontré. 60 des 256 couples étiquetage–encodeur admettent un décodeur exact.

**CG06-T02 · Proposition testée.** Le dernier symbole suffirait à reconnaître une classe d’histoires.

**Résultat.** Seulement 4 des 16 étiquetages binaires sur deux lettres binaires.

**Méthode et analyse de l’écart.** Tester tous les étiquetages. La dernière lettre suffit seulement si chaque paire d’histoires de même suffixe partage une étiquette.

**Décision.** Calculer la profondeur minimale quand la longueur augmente.

**CG06-P · Hypothèse.** Le suffixe minimal sépare toutes les histoires exigeant des réponses différentes.

**Attaque.** Énumérer les 65 536 étiquetages binaires des 16 historiques de longueur quatre. Tester les suffixes de 0 à 4.

**Résultat attendu et contrôle.** Attendu, histogramme des profondeurs et paire témoin pour chaque suffixe insuffisant.

### CG07 · Masquage et délai

Une ambiguïté peut-elle durer sous contrainte de continuation ?

**CG07-T01.** La fidélité du lecteur sur les seules traces produites suffit. Trois entrées pourraient suffire à détecter toutes les pertes. Restreindre les vérifications à ce que l’amont peut produire et calibrer l’horizon. **Attendu.** Prouver le critère local. Réfuter l’horizon fixe par une divergence manquée. **Obtenu.** Critère démontré. 776 pertes échappent au test de longueur exactement trois. 464 échappent à tous les tests de longueur au plus trois.

**CG07-T02 · Proposition testée.** Toute perte devrait finir par devenir visible.

**Résultat.** 29 568 persistances possibles sur 65 536. CG07.3 établit le critère de marche à 16 pas sur le graphe.

**Méthode et analyse de l’écart.** Explorer les paires de trajectoires. Un espace fini borne le temps avant répétition. Une répétition peut justement prolonger la perte. Au premier cycle, 312 pertes précoces échappaient au test exact de longueur trois et 464 survenaient plus tard. Il fallait séparer apparition et persistance.

**Décision.** Voir T03 et T04 en tête.

### CG08 · Lecture collective

Une décision commune requiert-elle le message entier ?

**CG08-T01.** Tester la complémentarité de deux lectures synchrones. Une distinction perdue par un lecteur peut être conservée par l’autre. **Attendu.** Trouver des paires fidèles ensemble et insuffisantes seules. **Obtenu.** 1 248 sur 65 536. La conservation des identités de canaux impose un contrôle par retrait.

**CG08-T02 · Proposition testée.** Deux lecteurs individuellement insuffisants peuvent se compléter.

**Résultat.** 1 248 succès conjoints sur 65 536 paires, confirmés par retrait de chaque canal.

**Méthode et analyse de l’écart.** Retirer chaque canal. La complémentarité prévoit que les deux retraits détruisent la fidélité pour les paires concernées. Le contrôle reproduit le premier décompte.

**Décision.** Mesurer le coût d’une agrégation sans identité des canaux.

**CG08-P · Hypothèse.** Un agrégat peut conserver la décision et perdre l’identité du signal.

**Attaque.** Sur les sorties binaires conjointes, comparer paire ordonnée, somme et disjonction. Tester toutes les décisions booléennes sur les quatre sorties.

**Résultat attendu et contrôle.** Attendu, décision possible exactement si elle est constante sur les sorties agrégées indiscernables.

### CG09 · Langage partagé

Un symbole partagé garantit-il un sens partagé ?

**CG09-T02 · Proposition testée.** Des vocabulaires disjoints permettraient une réception directe.

**Résultat.** Sur 256 couples de sous-ensembles de quatre lettres, 16 émetteurs vides, 65 réceptions nulles, 110 partielles, 65 complètes.

**Méthode et analyse de l’écart.** Croiser les alphabets. La réception directe impose une lettre commune par définition. Toute traduction demanderait une opération supplémentaire. Le cas vide est compté séparément.

**Décision.** Le recouvrement est une condition syntaxique. La signification reste ouverte.

**CG09-P · Hypothèse.** Deux interprètes peuvent accepter le même vocabulaire et exiger des actions opposées.

**Attaque.** Croiser les 256 couples de vocabulaires avec des étiquetages binaires. Séparer intersection vide, accord partiel et accord total.

**Résultat attendu et contrôle.** Attendu, désaccord possible à vocabulaire identique. Un accord forcé signalerait une hypothèse cachée.

### CG10 · Source et adresse

Contenu, source et destinataire sont-ils identifiables séparément ?

**CG10-T02 · Proposition testée.** Lire le contenu impliquerait de connaître l’émetteur.

**Résultat.** Sur 16 observations binaires d’un couple binaire, 2 identifient le contenu seul, 2 la source seule, 12 aucun des deux.

**Méthode et analyse de l’écart.** Tester deux décodeurs. Un message associé à une source unique la révélerait. Le produit cartésien autorise plusieurs sources par contenu.

**Décision.** Étudier l’adressage avec un canal supplémentaire.

**CG10-P · Hypothèse.** Ces trois attributs imposent des partitions distinctes.

**Attaque.** Énumérer les codes binaires sur les huit triplets binaires. Rechercher un décodeur pour chaque attribut et pour le triplet.

**Résultat attendu et contrôle.** Attendu, un bit ne restitue pas trois attributs indépendants. Quantifier les gains apportés par le contexte.

### CG11 · Structure de calcul

Comment distinguer une somme additive d’une interaction ?

**CG11-T02 · Proposition testée.** Un seuil affine représenterait toutes les fonctions de deux entrées binaires.

**Résultat.** 14 sur 16, deux obstructions.

**Méthode et analyse de l’écart.** Chercher une séparation affine. Des effets isolés réglables laissent subsister deux configurations croisées incompatibles avec un seuil unique.

**Décision.** Étendre la classe d’opérateurs. Aucune identité physique inférée.

**CG11-P · Hypothèse.** Un contraste croisé non nul exclut l’additivité des scores exacts.

**Attaque.** Énumérer les scores 2×2 dans {−1,0,1}. Comparer contraste, reconstruction par ligne et colonne, puis décisions seuillées.

**Résultat attendu et contrôle.** Attendu, équivalence sur scores complets. Après seuillage, rechercher des mécanismes différents aux sorties identiques.

### CG12 · Réponse appropriée

Quel code minimal permet une réponse admissible ?

**CG12-T02 · Proposition testée.** Une action possible par contexte suffirait après compression.

**Résultat.** 716 succès sur 1 296. Dans 580 cas, le code fusionne des situations incompatibles.

**Méthode et analyse de l’écart.** Comparer intersection et recherche de décodeur. Le choix local ne se prolonge à un code commun que si les actions compatibles se recoupent.

**Décision.** CG.admissible exige une action commune par classe de code. Rechercher la séparation minimale nécessaire.

**CG12-P · Hypothèse.** Une classe de code doit posséder au moins une action admissible commune.

**Attaque.** Pour 81 règles sur quatre situations, parcourir les 15 partitions. Comparer coût minimal de décision et coût de reconstruction exacte.

**Résultat attendu et contrôle.** Attendu, décision parfois moins coûteuse. Une classe sans action commune invalide la politique.

### CG13 · Traduction

Quel sens survit à une traduction aller-retour ?

**CG13-T02 · Proposition testée.** Toute traduction exacte serait réversible.

**Résultat.** Sur 256 couples de codes, 168 sans direction possible, 56 avec une seule et 32 avec les deux.

**Méthode et analyse de l’écart.** Tester les deux sens. La traduction préserve les distinctions requises par la cible et peut en perdre d’autres.

**Décision.** CG.translate caractérise la conservation de la cible. La sémantique doit être fixée.

**CG13-P · Hypothèse.** La réversibilité sur les distinctions utiles suffit à préserver la tâche.

**Attaque.** Ajouter aux couples de codes les 16 tâches binaires à quatre entrées. Comparer restitution du code et restitution de la tâche.

**Résultat attendu et contrôle.** Attendu, certaines pertes de code sont sans effet sur la tâche. Une tâche changeante réfute la conservation.

### CG14 · Généralisation

Quel horizon identifie le comportement futur ?

**CG14-T02 · Proposition testée.** Les réponses jusqu’à deux lettres suffiraient pour prédire toutes les suivantes.

**Résultat.** 36 des 40 groupes observés se scindent. 148 comportements futurs distincts sur 256 tables au départ zéro.

**Méthode et analyse de l’écart.** Raffiner les classes de préfixes. Les observations courtes ne couvrent pas forcément les transitions qui distinguent deux futurs.

**Décision.** Calculer des suites séparatrices minimales.

**CG14-P · Hypothèse.** Un ensemble fini de machines admet une profondeur séparatrice maximale.

**Attaque.** Comparer toutes les paires de machines initialisées et chercher le plus court mot séparateur. Vérifier les classes stables indépendamment.

**Résultat attendu et contrôle.** Attendu, profondeur maximale certifiée pour cette famille. Aucune conclusion sur un modèle extérieur.

### CG15 · Génération

Qu’est-ce qui détermine la diversité des encodeurs ?

**CG15-T02 · Proposition testée.** Une configuration commune imposerait la même règle dans tous les contextes.

**Résultat.** À configuration zéro, 192 générateurs changent de règle.

**Méthode et analyse de l’écart.** Fixer la configuration et varier le contexte. Une règle unique exigerait que le générateur ignore cette seconde variable.

**Décision.** CG.contextFree caractérise quand supprimer le contexte.

**CG15-P · Hypothèse.** Une configuration fixe peut sélectionner plusieurs règles selon le contexte.

**Attaque.** Comparer les quatre réglages de chaque générateur. Fixer alternativement configuration et contexte dans le modèle formel.

**Résultat attendu et contrôle.** Attendu, distinguer invariance, dépendance simple et interaction. L’analogie avec l’ADN reste ouverte.

### CG16 · Spécialisation

Quand un changement de règle devient-il visible ?

**CG16-T02 · Proposition testée.** Tout changement de règle serait visible sur une stimulation fixée.

**Résultat.** Sur ces 192, 128 visibles et 64 silencieux pour l’entrée zéro.

**Méthode et analyse de l’écart.** Fixer l’entrée zéro. Deux fonctions différentes peuvent coïncider au seul point observé.

**Décision.** Déterminer le nombre minimal d’entrées discriminantes.

**CG16-P · Hypothèse.** Il faut une entrée sur laquelle les règles divergent.

**Attaque.** Tester les deux entrées de chaque règle unaire et chercher le plus petit ensemble discriminant commun.

**Résultat attendu et contrôle.** Attendu, deux entrées suffisent dans ce domaine. Deux règles encore indiscernables imposent de vérifier la définition d’identité.

### CG17 · Historique

Quel passé modifie la réponse présente ?

**CG17-T02 · Proposition testée.** La réponse serait déterminée par l’entrée courante seule.

**Résultat.** 144 machines sur 256 ont des réponses différentes à entrée égale selon l’histoire accessible.

**Méthode et analyse de l’écart.** Parcourir les états accessibles. Une entrée fixe peut rencontrer des états différents selon le passé.

**Décision.** Distinguer mémoire accessible et mémoire uniquement théorique.

**CG17-P · Hypothèse.** Des chemins conduisant à deux états distinguables produisent un effet d’histoire.

**Attaque.** Comparer des préfixes de même durée suivis d’une même lettre. Contrôler séparément la longueur et le contenu du passé.

**Résultat attendu et contrôle.** Attendu, séparer effet de durée et effet d’ordre. Réviser l’attribution lorsque seule la longueur importe.

### CG18 · Métagrammaire

Quand un générateur de règles est-il identifiable ?

**CG18-T02 · Proposition testée.** Observer chaque configuration sur une seule entrée identifierait le générateur.

**Résultat.** 16 profils observés, chacun partagé par 16 générateurs.

**Méthode et analyse de l’écart.** Regrouper les profils. Observer une seule entrée laisse quatre valeurs binaires libres, donc seize complétions.

**Décision.** Déterminer les observations nécessaires à l’identification.

**CG18-P · Hypothèse.** Un ensemble de requêtes qui sépare chaque paire de générateurs suffit.

**Attaque.** Parcourir les sous-ensembles des huit requêtes configuration–contexte–entrée. Mesurer les classes encore confondues.

**Résultat attendu et contrôle.** Attendu, huit requêtes nécessaires pour la famille sans contraintes. Une économie exige une restriction structurelle.

### CG19 · Réflexivité

Le changement de règle affecte-t-il les calculs suivants ?

**CG19-T02 · Proposition testée.** Un changement de règle active se verrait sur la lettre déclenchante.

**Résultat.** Sur 512 changements d’indice, 128 règles identiques, 256 différences immédiates et 128 sur l’autre lettre seulement.

**Méthode et analyse de l’écart.** Comparer les deux règles sur chaque lettre. Le déclencheur ne teste qu’une partie de la table et deux indices peuvent coder la même règle.

**Décision.** Séparer changement d’indice et modification fonctionnelle.

**CG19-P · Hypothèse.** Un changement interne peut devenir observable uniquement sur une continuation.

**Attaque.** Comparer exécution avec mise à jour et règle figée, à entrée et état initial identiques. Chercher le premier préfixe séparateur.

**Résultat attendu et contrôle.** Attendu, classer effets immédiats, différés et indiscernables. Une simple permutation d’indices ne suffit pas.

### CG20 · Capacité du langage

Combien de réponses distinctes existent à longueur fixée ?

**CG20-T02 · Proposition testée.** Une mémoire finie ne pourrait produire qu’un nombre fini de traces.

**Résultat.** Réfuté pour une entrée non vide. CG.traceSize et CG.unboundedLengths séparent toutes les longueurs.

**Méthode et analyse de l’écart.** Comparer longueur et mémoire. Le nombre d’états borne les résidus possibles. La trace accumulée grandit à chaque pas.

**Décision.** Cette propriété faible ne démontre ni nouveauté ni richesse sémantique.

**CG20-P · Hypothèse.** La croissance dépend de la structure accessible et des collisions de sortie.

**Attaque.** Pour les 256 machines, compter les sorties distinctes parmi tous les mots de longueur 1 à 10. Comparer au maximum 2ⁿ.

**Résultat attendu et contrôle.** Attendu, profils de croissance différents. Une tendance sur dix points ne prouve aucune loi asymptotique.

### CG21 · Sélection contextuelle

Le contexte change-t-il l’effet du message ?

**CG21-T02 · Proposition testée.** Sensibilité au contexte et au message seraient équivalentes.

**Résultat.** 16 portes. 2 constantes, 2 sensibles uniquement au contexte, 2 uniquement au message, 10 aux deux.

**Méthode et analyse de l’écart.** Faire varier séparément les deux arguments. La présence de deux arguments ne force aucune dépendance fonctionnelle.

**Décision.** Distinguer dépendance conjointe et sélection relative.

**CG21-P · Hypothèse.** L’effet du message peut varier selon le contexte.

**Attaque.** Calculer les deux différences conditionnelles dans chaque table et leur contraste. Distinguer les changements de signe.

**Résultat attendu et contrôle.** Attendu, séparer modulation, inversion et invariance. La dépendance seule ne prouve aucune attention de type Transformer.

### CG22 · Silence

Une sortie nulle exclut-elle une transition ?

**CG22-T02 · Proposition testée.** Une sortie zéro garantirait l’absence de changement interne.

**Résultat.** 256 changements sur 512 transitions silencieuses, parmi 1 024 transitions étiquetées.

**Méthode et analyse de l’écart.** Compter les transitions à sortie nulle. Sortie et état suivant sont deux coordonnées distinctes de la transition.

**Décision.** Distinguer l’état de son effet futur.

**CG22-P · Hypothèse.** Un état peut changer sans émission visible.

**Attaque.** Restreindre le décompte aux états accessibles sous chaque initialisation. Comparer état modifié et état conservé.

**Résultat attendu et contrôle.** Attendu, une transition silencieuse accessible suffit à réfuter l’inertie universelle.

### CG23 · Rejet

Quelle information distingue rejet et non-reconnaissance ?

**CG23-T02 · Proposition testée.** Toute sortie zéro prouverait un rejet après reconnaissance.

**Résultat.** 768 sorties nulles dans le modèle reconnaissance ET permission. 512 sans reconnaissance et 256 avec blocage après reconnaissance.

**Méthode et analyse de l’écart.** Décomposer la conjonction. Le zéro peut provenir de chacun des deux facteurs. L’hypothèse de rejet présupposait la reconnaissance.

**Décision.** L’observation externe seule ne tranche pas.

**CG23-P · Hypothèse.** La sortie seule ne distingue pas les causes d’un zéro.

**Attaque.** Comparer, dans les tables logiques, l’observation de la sortie seule, puis de la sortie et du bit de reconnaissance.

**Résultat attendu et contrôle.** Attendu, le bit distingue les deux classes sous la porte ET. Il ne révèle pas toujours la permission.

### CG24 · Attention distribuée

Combien de lecteurs suffisent si un canal disparaît ?

**CG24-T02 · Proposition testée.** Deux lecteurs binaires seraient incapables de distinguer quatre symboles.

**Résultat.** 24 paires sur 256 y parviennent ensemble.

**Méthode et analyse de l’écart.** Tester l’injectivité conjointe. La borne de deux valeurs par lecteur devient quatre couples possibles quand les canaux sont identifiés.

**Décision.** Étudier la perte d’un canal.

**CG24-P · Hypothèse.** Une distance minimale de deux entre codes protège contre un effacement localisé.

**Attaque.** Énumérer deux puis trois lecteurs binaires, effacer successivement chacun, vérifier l’injectivité restante.

**Résultat attendu et contrôle.** Attendu, trois lecteurs peuvent suffire. Deux ne suffisent pas pour quatre symboles après un effacement.

### CG25 · Mémoire silencieuse

Le silence laisse-t-il une différence utilisable plus tard ?

**CG25-T02 · Proposition testée.** Un changement silencieux ne modifierait jamais le comportement futur.

**Résultat.** 192 des 256 changements silencieux mènent à un comportement futur différent, 64 restent indiscernables.

**Méthode et analyse de l’écart.** Comparer les futurs avant et après. Une émission identique ne garantit aucune égalité des transitions futures.

**Décision.** CG.latentChange caractérise l’existence d’une suite témoin.

**CG25-P · Hypothèse.** Une suite commune révèle une modification exactement si les futurs diffèrent.

**Attaque.** Chercher la suite minimale pour chaque changement et comparer à la partition CG02. Élargir ensuite à trois états.

**Résultat attendu et contrôle.** Attendu, accord exact entre les deux tests. Une différence d’état seule ne suffit pas.

### CG26 · Concurrence

La décision change-t-elle à score propre constant ?

**CG26-T02 · Proposition testée.** Une priorité individuelle fixe garantirait une sélection indépendante des concurrents.

**Résultat.** Pour 3 des 4 scores fixés, varier le concurrent modifie la sélection stricte. Égalité = abstention.

**Méthode et analyse de l’écart.** Fixer un score puis changer l’autre. La comparaison stricte dépend du concurrent même à score individuel constant. Le minimum ne gagne jamais.

**Décision.** Résultat relatif à la règle imposée, aucune identification d’une attention neuronale.

**CG26-P · Hypothèse.** Un concurrent peut modifier la sélection sans modifier la valeur du premier score.

**Attaque.** Comparer seuil individuel, maximum strict et égalité avec abstention. Garder les mêmes couples de scores.

**Résultat attendu et contrôle.** Attendu, sensibilité pour les règles relatives. Le test ne distingue pas à lui seul tous les mécanismes.

### CG27 · Identification des portes

Une décision complète détermine-t-elle son mécanisme ?

**CG27-T02 · Proposition testée.** La table de réponses complète identifierait la sélection interne.

**Résultat.** Les 16 tables directes sont reproductibles par deux portes en série logique. 15 ont plusieurs décompositions, la table nulle en a 81.

**Méthode et analyse de l’écart.** Compter les factorisations. Chaque zéro admet trois couples de facteurs. Quatre zéros donnent donc 81 décompositions.

**Décision.** CG.gateAmbiguity prouve la non-unicité dès qu’il existe une sortie nulle.

**CG27-P · Hypothèse.** Plusieurs décompositions peuvent réaliser la même fonction.

**Attaque.** Regrouper les mécanismes par réponses visibles puis par réponses sous fixation logique de chaque porte.

**Résultat attendu et contrôle.** Attendu, récupérer chaque facteur en fixant l’autre à vrai dans le modèle ET. Ambiguïté possible hors de cette famille.

### CG28 · Phrase structurée

Existe-t-il une unité réutilisable au-delà des symboles séparés ?

**En attente de test.** CG02 fournit l’équivalence d’états. Aucun découpage en phrases établi. Aucun verdict propre à cet axe.

**CG28-P · Hypothèse.** Un segment peut être remplacé par un autre qui induit la même transformation observable dans tous les contextes admissibles.

**Attaque.** Pour les mots binaires de 1 à 4 lettres, comparer leurs sorties et états résiduels depuis tous les états accessibles. Tester la substitution dans les contextes non utilisés pour former les classes.

**Résultat attendu et contrôle.** Attendu, classes de segments substituables. Si seules longueur et composition comptent, l’hypothèse syntaxique reste faible.

### CG29 · Canaux simultanés

L’observation conjointe apporte-t-elle quelque chose au-delà des canaux isolés ?

**En attente de test.** CG08 suppose les canaux identifiés et synchrones. Aucun verdict propre à cet axe.

**CG29-P · Hypothèse.** Les alignements peuvent porter une distinction absente des résumés séparés.

**Attaque.** Énumérer deux pistes binaires de quatre instants. Conserver les nombres d’événements par piste et permuter leur alignement. Comparer les décisions de coïncidence et de comptage.

**Résultat attendu et contrôle.** Attendu, la première peut varier et la seconde doit rester stable. Un contrôle instable invalide la comparaison.

### CG30 · Ordre

Permuter deux unités change-t-il le comportement futur ?

**En attente de test.** Le rôle de l’histoire est établi dans des machines finies. L’effet de permutation reste à isoler. Aucun verdict propre à cet axe.

**CG30-P · Hypothèse.** Les opérateurs des unités peuvent ne pas commuter sur les classes observables.

**Attaque.** Comparer AB et BA depuis un état commun, puis appliquer toutes les continuations pertinentes via CG02. Séparer les sorties transitoires de la mémoire finale.

**Résultat attendu et contrôle.** Attendu, témoin de non-commutation ou invariance sur tous les états accessibles. Un simple décalage d’émission ne prouve pas une différence de mémoire.

### CG31 · Intervalles

Une pause porte-t-elle de l’information ?

**En attente de test.** Les modèles précédents ne possèdent pas de temps physique explicite. Aucun verdict propre à cet axe.

**CG31-P · Hypothèse.** Une transition autonome pendant la pause peut modifier la réponse.

**Attaque.** Ajouter une horloge discrète avec un symbole de pause distinct du zéro. Comparer 0 à 4 pauses, puis neutraliser leur transition. Lire les réponses aux seuls événements.

**Résultat attendu et contrôle.** Attendu, effet si la pause change une classe future. Avec horloge neutre, toute différence signale un défaut du test.

### CG32 · Persistance

Un canal peut-il rester actif malgré l’évolution des autres ?

**En attente de test.** Pas d’invariant multicanal prouvé. Aucun verdict propre à cet axe.

**CG32-P · Hypothèse.** Une propriété d’état peut être invariante sous certaines transitions du contexte.

**Attaque.** Sur les automates à quatre états représentant deux bits, vérifier la fermeture de l’ensemble actif sous les transitions autorisées. Chercher le plus court chemin de sortie.

**Résultat attendu et contrôle.** Attendu, ensemble fermé ou trace de rupture. Un invariant limité à certains contextes doit les nommer.

### CG33 · Dialogue

Le retour du destinataire modifie-t-il le prochain message de l’émetteur ?

**En attente de test.** Les cascades CG05 et CG07 sont sans retour. Aucun verdict propre à cet axe.

**CG33-P · Hypothèse.** Une boucle peut transmettre une information supplémentaire au-delà de l’entrée commune.

**Attaque.** Dérouler deux automates avec un retour retardé d’un pas. Comparer boucle intacte, retour forcé et entrée commune seule, mêmes états initiaux. Chercher une différence sur le prochain message de l’émetteur.

**Résultat attendu et contrôle.** Attendu, effet du retour ou absence d’effet observable. La corrélation des sorties seule ne suffit pas.

### CG34 · Réponses multiples

Deux sorties imposent-elles deux stimulations distinctes ?

**En attente de test.** CG08 établit la lecture parallèle, sans identification du nombre de sources. Aucun verdict propre à cet axe.

**CG34-P · Hypothèse.** Une entrée commune et deux entrées corrélées peuvent générer la même sortie jointe.

**Attaque.** Comparer les tables de distributions conjointes issues d’une source partagée et de deux sources liées. Vérifier l’accord exact puis dissocier les entrées dans le modèle.

**Résultat attendu et contrôle.** Attendu, observation compatible avec plusieurs architectures. L’unicité exige des contraintes supplémentaires.

### CG35 · Sens contextuel

Quelle distinction est utile à une tâche donnée ?

**En attente de test.** CG12 formalise l’admissibilité. Aucun sens biologique attribué. Aucun verdict propre à cet axe.

**CG35-P · Hypothèse.** Deux phrases peuvent différer mais admettre une même réponse correcte dans un contexte seulement.

**Attaque.** Définir à l’avance deux tables d’actions admissibles par contexte. Tester l’intersection des actions pour chaque classe de segments de CG28.

**Résultat attendu et contrôle.** Attendu, équivalences dépendantes de la tâche. Une intersection vide exige une distinction supplémentaire.

### CG36 · Synchronisation

Le décalage relatif importe-t-il indépendamment du rythme propre ?

**En attente de test.** Les délais antérieurs mesurent des pas discrets, sans phase indépendante. Aucun verdict propre à cet axe.

**CG36-P · Hypothèse.** Un lecteur sensible à la phase peut distinguer des pistes aux statistiques individuelles identiques.

**Attaque.** Décaler circulairement une piste de longueur quatre, puis les deux ensemble. Comparer un lecteur de coïncidences cumulées et un lecteur de comptes marginaux.

**Résultat attendu et contrôle.** Attendu, effet relatif possible, invariance au décalage commun pour ces résumés. Contrôler les artefacts de bord.

### CG37 · Dialogue identifiable

Peut-on distinguer échange, source commune et interaction indirecte ?

**En attente de test.** La non-identifiabilité d’une porte est prouvée. Le dialogue général reste ouvert. Aucun verdict propre à cet axe.

**CG37-P · Hypothèse.** Des architectures différentes peuvent partager les mêmes observations temporelles.

**Attaque.** Comparer les trajectoires visibles et les réponses aux mêmes interventions abstraites pour les familles CG33–34. Exiger une paire témoin ou une séparation exhaustive dans la classe déclarée.

**Résultat attendu et contrôle.** Attendu, classes de mécanismes compatibles. Un témoin réfute l’identification universelle, sans identifier le mécanisme réel.

## Provenance

[Archives du cycle 1](../Plan_CG01_CG07.md) · [Lecture collective](../CG08.fr.md) · [Protocole du cycle 2](../Plan27.md) · [Résultats](../Bilan27.md) · [Programme T03](cg07.py). Les liens relatifs fonctionnent dans le dépôt et dans l’archive décompressée. Les expériences sur machines finies ne permettent aucune attribution biologique.

## Essais transversaux · reprise rétrospective

Ces essais éclairent plusieurs axes. Ils ne clôturent aucune fiche P.

| Essai et axes | Attaque et attente mise à l’épreuve | Constat et explication | Changement de méthode |
|---|---|---|---|
| H06 · CG04, CG15–20 | Comparer un répertoire affine et ses permutations. Un avantage général devrait survivre au changement de famille. | 100 % contre 82,5 % sur les cibles alignées, puis égalité à 82,8125 % sur toutes les cibles. L’alignement favorise le répertoire et les voisins révèlent la cible par majorité. | Séparer les familles avant sélection et imputer le coût du répertoire. |
| H07 · CG01, CG02, CG11, CG37 | Ajouter un bit interne sans effet sur la sortie. Si la trace identifiait la réalisation, sa taille accessible serait imposée. | 240 augmentations sur 256 à traces égales. La redondance construite échappe à la lecture. | Comparer séparément quotient minimal et architecture physique. |
| H08 · CG04, CG21, CG26 | Énumérer 55 pondérations positives de dénominateur 12. Une identification exacte exigerait 55 lectures distinctes. | 19 sommes dont 15 ambiguës. Une projection perd un degré de liberté. | Une seconde lecture indépendante suffit dans ce système. Tester sa disponibilité avant toute attribution. |
| H09 · CG06, CG13 | Tester la restitution intégrale de huit états avec quatre codes. Une restitution exacte exigerait une injection. | Aucune des 65 536 applications ne convient, comme prévu par cardinalité. | Spécifier les seules distinctions requises et les informations auxiliaires. |
| H10 · CG27, CG37 | Comparer observation et effets de modifications internes sur 16 mécanismes. L’identification exigerait un effet unique par classe. | Quatre classes observées, chacune compatible avec quatre profils d’effets. Les observations laissent des réponses internes libres. | Rechercher les lectures qui séparent les profils. |
| Énergie · CG22, CG23, CG25 | Ajouter une condition de budget suffisant à la reconnaissance et à la permission. Vérifier si le silence identifie la condition en défaut. | Sous cette conjonction, plusieurs facteurs peuvent annuler la sortie. Un diagnostic de budget par silence exige les autres conditions et une lecture fidèle. | Comparer budget fixe et réserve variable à émissions égales. Aucun seuil physiologique déduit. |

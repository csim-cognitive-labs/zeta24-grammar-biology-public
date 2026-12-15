# Journal prospectif · 15 décembre 2026

Chaque essai commence par un fichier daté et versionné avant calcul. Inscrire identifiant unique, axe, question, méthode, domaine, raison de la prévision, prédiction réfutable, contrôle et règle de décision. Ajouter ensuite un fichier lié avec commande, données, résultats, écarts, explication étayée ou incertitude, décision et test suivant. Garder les erreurs, interruptions et résultats négatifs. Corriger par ajout référencé. Les fiches P sont des projets, sans exécution implicite.

## CG07-T03 · P1 · Test de continuation commune

Sur les 65 536 couples de machines binaires du cycle 2, conserver les deux préfixes indépendants jusqu’à la première divergence amont invisible en aval. Imposer ensuite la même entrée aux deux exécutions. Mesurer la survie à 16 pas sur 16 couples d’états. Contrôler par recherche de cycle et reproduire les 29 568 cas persistants libres. Arrêter si les méthodes divergent ou si un cas commun est absent du groupe libre.

L’inclusion est nécessaire. Je prévois une réduction stricte car le choix indépendant peut compenser une différence d’état en choisissant deux lettres distinctes. Si égalité, rechercher une propriété de synchronisation des machines binaires. Si baisse, isoler les cascades qui exigent des entrées différentes et chercher la durée minimale de cette dépendance.

## CG01-P · Couche directe

Quand une couche suffit-elle ?

**Point de départ.** 230 réalisations et 282 obstructions 3×3 vérifiées en Python.

**Hypothèse.** Les supports emboîtés caractérisent la décision additive par cible.

**Attaque prévue.** Porter en Lean le vérificateur de poids et de croisements. Inverser les certificats valides comme contrôle négatif.

**Critère.** Attendu, accepter les 512 bons certificats. Une acceptation erronée invalide le vérificateur.

## CG02-P · Mémoire minimale

Quels états peuvent être confondus ?

**Point de départ.** Critère prouvé. 64 fusions sur 256 tables binaires à deux états.

**Hypothèse.** La partition stable la plus grossière conserve toutes les réponses futures.

**Attaque prévue.** Comparer raffinement et recherche de mots séparateurs sur les 46 656 tables à trois états, deux entrées et deux sorties.

**Critère.** Attendu, mêmes classes finales. Toute divergence impose un mot témoin et bloque la certification.

## CG03-P · Coût des unités

Quel gain reste possible avec des unités partagées ?

**Point de départ.** Gain sur 444 des 512 masques 3×3, défaut gratuit.

**Hypothèse.** Une couverture par rectangles peut réduire le coût ponctuel.

**Attaque prévue.** Certifier pour chaque masque une couverture de taille k et l’impossibilité à k−1. Garder le même coût par unité.

**Critère.** Attendu, 444 gains certifiés. Une couverture plus courte réfute la minimalité annoncée.

## CG04-P · Identification

Une matrice reste-t-elle identifiable avec des scores incertains ?

**Point de départ.** Unicité exacte sur 205 masques sur 512. Une constante libre par composante non ancrée.

**Hypothèse.** Une composante connectée borne l’erreur après ancrage si les écarts sont bornés.

**Attaque prévue.** Sur les 512 graphes, imposer des erreurs de valeur absolue au plus ε. Comparer les amplitudes compatibles à deux fois ε multiplié par la distance à l’ancre.

**Critère.** Attendu, borne finie pour les sommets reliés. Une violation réfute la borne ou révèle des contraintes incohérentes.

## CG05-P · Composition

Quelle part du gain vient du point de départ ?

**Point de départ.** 7 536 produits sur 65 536 exigent quatre états au départ zéro.

**Hypothèse.** Accessibilité puis équivalence des futurs suffisent pour minimiser une cascade initialisée.

**Attaque prévue.** Répéter pour les quatre départs. Comparer réduction en deux phases et minimisation directe des états atteints.

**Critère.** Attendu, mêmes comportements et même minimum par départ. Une trace divergente interdit la fusion.

## CG06-P · Reconnaissance

Combien de symboles passés faut-il conserver ?

**Point de départ.** 4 étiquetages sur 16 se lisent sur la dernière lettre.

**Hypothèse.** Le suffixe minimal sépare toutes les histoires exigeant des réponses différentes.

**Attaque prévue.** Énumérer les 65 536 étiquetages binaires des 16 historiques de longueur quatre. Tester les suffixes de 0 à 4.

**Critère.** Attendu, histogramme des profondeurs et paire témoin pour chaque suffixe insuffisant.

## CG07-P · Masquage et délai

Une ambiguïté peut-elle durer sous contrainte de continuation ?

**Point de départ.** 29 568 cascades admettent un masquage infini à suites indépendantes. Le critère de marche est prouvé.

**Hypothèse.** Le graphe de comparaison doit incorporer la règle de continuation.

**Attaque prévue.** Comparer les 65 536 cascades en imposant une suite commune après la première perte. Certifier en Lean la correspondance entre trajectoires et chemins avant et après divergence.

**Critère.** Attendu, sous-ensemble des 29 568 cas. Un cas nouveau révèle une erreur. Distinguer égalité et réduction stricte.

## CG08-P · Lecture collective

Une décision commune requiert-elle le message entier ?

**Point de départ.** 1 248 couples exigent les deux lectures pour une restitution exacte.

**Hypothèse.** Un agrégat peut conserver la décision et perdre l’identité du signal.

**Attaque prévue.** Sur les sorties binaires conjointes, comparer paire ordonnée, somme et disjonction. Tester toutes les décisions booléennes sur les quatre sorties.

**Critère.** Attendu, décision possible exactement si elle est constante sur les sorties agrégées indiscernables.

## CG09-P · Langage partagé

Un symbole partagé garantit-il un sens partagé ?

**Point de départ.** Le cycle précédent a mesuré uniquement le recouvrement des répertoires.

**Hypothèse.** Deux interprètes peuvent accepter le même vocabulaire et exiger des actions opposées.

**Attaque prévue.** Croiser les 256 couples de vocabulaires avec des étiquetages binaires. Séparer intersection vide, accord partiel et accord total.

**Critère.** Attendu, désaccord possible à vocabulaire identique. Un accord forcé signalerait une hypothèse cachée.

## CG10-P · Source et adresse

Contenu, source et destinataire sont-ils identifiables séparément ?

**Point de départ.** Source et contenu sont dissociables dans les tables binaires.

**Hypothèse.** Ces trois attributs imposent des partitions distinctes.

**Attaque prévue.** Énumérer les codes binaires sur les huit triplets binaires. Rechercher un décodeur pour chaque attribut et pour le triplet.

**Critère.** Attendu, un bit ne restitue pas trois attributs indépendants. Quantifier les gains apportés par le contexte.

## CG11-P · Structure de calcul

Comment distinguer une somme additive d’une interaction ?

**Point de départ.** 14 fonctions binaires sur 16 admettent un seuil affine.

**Hypothèse.** Un contraste croisé non nul exclut l’additivité des scores exacts.

**Attaque prévue.** Énumérer les scores 2×2 dans {−1,0,1}. Comparer contraste, reconstruction par ligne et colonne, puis décisions seuillées.

**Critère.** Attendu, équivalence sur scores complets. Après seuillage, rechercher des mécanismes différents aux sorties identiques.

## CG12-P · Réponse appropriée

Quel code minimal permet une réponse admissible ?

**Point de départ.** Critère prouvé. 580 impossibilités sur 1 296 configurations.

**Hypothèse.** Une classe de code doit posséder au moins une action admissible commune.

**Attaque prévue.** Pour 81 règles sur quatre situations, parcourir les 15 partitions. Comparer coût minimal de décision et coût de reconstruction exacte.

**Critère.** Attendu, décision parfois moins coûteuse. Une classe sans action commune invalide la politique.

## CG13-P · Traduction

Quel sens survit à une traduction aller-retour ?

**Point de départ.** 56 couples de codes sur 256 sont traduisibles dans un seul sens.

**Hypothèse.** La réversibilité sur les distinctions utiles suffit à préserver la tâche.

**Attaque prévue.** Ajouter aux couples de codes les 16 tâches binaires à quatre entrées. Comparer restitution du code et restitution de la tâche.

**Critère.** Attendu, certaines pertes de code sont sans effet sur la tâche. Une tâche changeante réfute la conservation.

## CG14-P · Généralisation

Quel horizon identifie le comportement futur ?

**Point de départ.** 36 groupes sur 40 se séparent après deux lettres.

**Hypothèse.** Un ensemble fini de machines admet une profondeur séparatrice maximale.

**Attaque prévue.** Comparer toutes les paires de machines initialisées et chercher le plus court mot séparateur. Vérifier les classes stables indépendamment.

**Critère.** Attendu, profondeur maximale certifiée pour cette famille. Aucune conclusion sur un modèle extérieur.

## CG15-P · Génération

Qu’est-ce qui détermine la diversité des encodeurs ?

**Point de départ.** 192 générateurs sur 256 changent de règle dans le cadre étudié.

**Hypothèse.** Une configuration fixe peut sélectionner plusieurs règles selon le contexte.

**Attaque prévue.** Comparer les quatre réglages de chaque générateur. Fixer alternativement configuration et contexte dans le modèle formel.

**Critère.** Attendu, distinguer invariance, dépendance simple et interaction. L’analogie avec l’ADN reste ouverte.

## CG16-P · Spécialisation

Quand un changement de règle devient-il visible ?

**Point de départ.** 64 changements sur 192 restent invisibles à l’entrée zéro.

**Hypothèse.** Il faut une entrée sur laquelle les règles divergent.

**Attaque prévue.** Tester les deux entrées de chaque règle unaire et chercher le plus petit ensemble discriminant commun.

**Critère.** Attendu, deux entrées suffisent dans ce domaine. Deux règles encore indiscernables imposent de vérifier la définition d’identité.

## CG17-P · Historique

Quel passé modifie la réponse présente ?

**Point de départ.** 144 machines sur 256 sont sensibles à l’histoire.

**Hypothèse.** Des chemins conduisant à deux états distinguables produisent un effet d’histoire.

**Attaque prévue.** Comparer des préfixes de même durée suivis d’une même lettre. Contrôler séparément la longueur et le contenu du passé.

**Critère.** Attendu, séparer effet de durée et effet d’ordre. Réviser l’attribution lorsque seule la longueur importe.

## CG18-P · Métagrammaire

Quand un générateur de règles est-il identifiable ?

**Point de départ.** 16 générateurs par profil sous observation partielle.

**Hypothèse.** Un ensemble de requêtes qui sépare chaque paire de générateurs suffit.

**Attaque prévue.** Parcourir les sous-ensembles des huit requêtes configuration–contexte–entrée. Mesurer les classes encore confondues.

**Critère.** Attendu, huit requêtes nécessaires pour la famille sans contraintes. Une économie exige une restriction structurelle.

## CG19-P · Réflexivité

Le changement de règle affecte-t-il les calculs suivants ?

**Point de départ.** 128 changements fonctionnels silencieux sur le déclencheur.

**Hypothèse.** Un changement interne peut devenir observable uniquement sur une continuation.

**Attaque prévue.** Comparer exécution avec mise à jour et règle figée, à entrée et état initial identiques. Chercher le premier préfixe séparateur.

**Critère.** Attendu, classer effets immédiats, différés et indiscernables. Une simple permutation d’indices ne suffit pas.

## CG20-P · Capacité du langage

Combien de réponses distinctes existent à longueur fixée ?

**Point de départ.** La preuve antérieure distingue seulement les longueurs.

**Hypothèse.** La croissance dépend de la structure accessible et des collisions de sortie.

**Attaque prévue.** Pour les 256 machines, compter les sorties distinctes parmi tous les mots de longueur 1 à 10. Comparer au maximum 2ⁿ.

**Critère.** Attendu, profils de croissance différents. Une tendance sur dix points ne prouve aucune loi asymptotique.

## CG21-P · Sélection contextuelle

Le contexte change-t-il l’effet du message ?

**Point de départ.** 10 portes sur 16 dépendent des deux variables.

**Hypothèse.** L’effet du message peut varier selon le contexte.

**Attaque prévue.** Calculer les deux différences conditionnelles dans chaque table et leur contraste. Distinguer les changements de signe.

**Critère.** Attendu, séparer modulation, inversion et invariance. La dépendance seule ne prouve aucune attention de type Transformer.

## CG22-P · Silence

Une sortie nulle exclut-elle une transition ?

**Point de départ.** 256 changements sur 512 transitions silencieuses.

**Hypothèse.** Un état peut changer sans émission visible.

**Attaque prévue.** Restreindre le décompte aux états accessibles sous chaque initialisation. Comparer état modifié et état conservé.

**Critère.** Attendu, une transition silencieuse accessible suffit à réfuter l’inertie universelle.

## CG23-P · Rejet

Quelle information distingue rejet et non-reconnaissance ?

**Point de départ.** 256 blocages après reconnaissance sur 768 évaluations silencieuses.

**Hypothèse.** La sortie seule ne distingue pas les causes d’un zéro.

**Attaque prévue.** Comparer, dans les tables logiques, l’observation de la sortie seule, puis de la sortie et du bit de reconnaissance.

**Critère.** Attendu, le bit distingue les deux classes sous la porte ET. Il ne révèle pas toujours la permission.

## CG24-P · Attention distribuée

Combien de lecteurs suffisent si un canal disparaît ?

**Point de départ.** 24 paires de lecteurs sur 256 distinguent quatre symboles sans perte.

**Hypothèse.** Une distance minimale de deux entre codes protège contre un effacement localisé.

**Attaque prévue.** Énumérer deux puis trois lecteurs binaires, effacer successivement chacun, vérifier l’injectivité restante.

**Critère.** Attendu, trois lecteurs peuvent suffire. Deux ne suffisent pas pour quatre symboles après un effacement.

## CG25-P · Mémoire silencieuse

Le silence laisse-t-il une différence utilisable plus tard ?

**Point de départ.** 192 des 256 changements silencieux ont des futurs distincts.

**Hypothèse.** Une suite commune révèle une modification exactement si les futurs diffèrent.

**Attaque prévue.** Chercher la suite minimale pour chaque changement et comparer à la partition CG02. Élargir ensuite à trois états.

**Critère.** Attendu, accord exact entre les deux tests. Une différence d’état seule ne suffit pas.

## CG26-P · Concurrence

La décision change-t-elle à score propre constant ?

**Point de départ.** 3 niveaux fixes sur 4 sont sensibles au concurrent dans la règle stricte.

**Hypothèse.** Un concurrent peut modifier la sélection sans modifier la valeur du premier score.

**Attaque prévue.** Comparer seuil individuel, maximum strict et égalité avec abstention. Garder les mêmes couples de scores.

**Critère.** Attendu, sensibilité pour les règles relatives. Le test ne distingue pas à lui seul tous les mécanismes.

## CG27-P · Identification des portes

Une décision complète détermine-t-elle son mécanisme ?

**Point de départ.** 15 des 16 tables observables sont ambiguës.

**Hypothèse.** Plusieurs décompositions peuvent réaliser la même fonction.

**Attaque prévue.** Regrouper les mécanismes par réponses visibles puis par réponses sous fixation logique de chaque porte.

**Critère.** Attendu, récupérer chaque facteur en fixant l’autre à vrai dans le modèle ET. Ambiguïté possible hors de cette famille.

## CG28-P · Phrase structurée

Existe-t-il une unité réutilisable au-delà des symboles séparés ?

**Point de départ.** CG02 fournit l’équivalence d’états. Aucun découpage en phrases établi.

**Hypothèse.** Un segment peut être remplacé par un autre qui induit la même transformation observable dans tous les contextes admissibles.

**Attaque prévue.** Pour les mots binaires de 1 à 4 lettres, comparer leurs sorties et états résiduels depuis tous les états accessibles. Tester la substitution dans les contextes non utilisés pour former les classes.

**Critère.** Attendu, classes de segments substituables. Si seules longueur et composition comptent, l’hypothèse syntaxique reste faible.

## CG29-P · Canaux simultanés

L’observation conjointe apporte-t-elle quelque chose au-delà des canaux isolés ?

**Point de départ.** CG08 suppose les canaux identifiés et synchrones.

**Hypothèse.** Les alignements peuvent porter une distinction absente des résumés séparés.

**Attaque prévue.** Énumérer deux pistes binaires de quatre instants. Conserver les nombres d’événements par piste et permuter leur alignement. Comparer les décisions de coïncidence et de comptage.

**Critère.** Attendu, la première peut varier et la seconde doit rester stable. Un contrôle instable invalide la comparaison.

## CG30-P · Ordre

Permuter deux unités change-t-il le comportement futur ?

**Point de départ.** Le rôle de l’histoire est établi dans des machines finies. L’effet de permutation reste à isoler.

**Hypothèse.** Les opérateurs des unités peuvent ne pas commuter sur les classes observables.

**Attaque prévue.** Comparer AB et BA depuis un état commun, puis appliquer toutes les continuations pertinentes via CG02. Séparer les sorties transitoires de la mémoire finale.

**Critère.** Attendu, témoin de non-commutation ou invariance sur tous les états accessibles. Un simple décalage d’émission ne prouve pas une différence de mémoire.

## CG31-P · Intervalles

Une pause porte-t-elle de l’information ?

**Point de départ.** Les modèles précédents ne possèdent pas de temps physique explicite.

**Hypothèse.** Une transition autonome pendant la pause peut modifier la réponse.

**Attaque prévue.** Ajouter une horloge discrète avec un symbole de pause distinct du zéro. Comparer 0 à 4 pauses, puis neutraliser leur transition. Lire les réponses aux seuls événements.

**Critère.** Attendu, effet si la pause change une classe future. Avec horloge neutre, toute différence signale un défaut du test.

## CG32-P · Persistance

Un canal peut-il rester actif malgré l’évolution des autres ?

**Point de départ.** Pas d’invariant multicanal prouvé.

**Hypothèse.** Une propriété d’état peut être invariante sous certaines transitions du contexte.

**Attaque prévue.** Sur les automates à quatre états représentant deux bits, vérifier la fermeture de l’ensemble actif sous les transitions autorisées. Chercher le plus court chemin de sortie.

**Critère.** Attendu, ensemble fermé ou trace de rupture. Un invariant limité à certains contextes doit les nommer.

## CG33-P · Dialogue

Le retour du destinataire modifie-t-il le prochain message de l’émetteur ?

**Point de départ.** Les cascades CG05 et CG07 sont sans retour.

**Hypothèse.** Une boucle peut transmettre une information supplémentaire au-delà de l’entrée commune.

**Attaque prévue.** Dérouler deux automates avec un retour retardé d’un pas. Comparer boucle intacte, retour forcé et entrée commune seule, mêmes états initiaux. Chercher une différence sur le prochain message de l’émetteur.

**Critère.** Attendu, effet du retour ou absence d’effet observable. La corrélation des sorties seule ne suffit pas.

## CG34-P · Réponses multiples

Deux sorties imposent-elles deux stimulations distinctes ?

**Point de départ.** CG08 établit la lecture parallèle, sans identification du nombre de sources.

**Hypothèse.** Une entrée commune et deux entrées corrélées peuvent générer la même sortie jointe.

**Attaque prévue.** Comparer les tables de distributions conjointes issues d’une source partagée et de deux sources liées. Vérifier l’accord exact puis dissocier les entrées dans le modèle.

**Critère.** Attendu, observation compatible avec plusieurs architectures. L’unicité exige des contraintes supplémentaires.

## CG35-P · Sens contextuel

Quelle distinction est utile à une tâche donnée ?

**Point de départ.** CG12 formalise l’admissibilité. Aucun sens biologique attribué.

**Hypothèse.** Deux phrases peuvent différer mais admettre une même réponse correcte dans un contexte seulement.

**Attaque prévue.** Définir à l’avance deux tables d’actions admissibles par contexte. Tester l’intersection des actions pour chaque classe de segments de CG28.

**Critère.** Attendu, équivalences dépendantes de la tâche. Une intersection vide exige une distinction supplémentaire.

## CG36-P · Synchronisation

Le décalage relatif importe-t-il indépendamment du rythme propre ?

**Point de départ.** Les délais antérieurs mesurent des pas discrets, sans phase indépendante.

**Hypothèse.** Un lecteur sensible à la phase peut distinguer des pistes aux statistiques individuelles identiques.

**Attaque prévue.** Décaler circulairement une piste de longueur quatre, puis les deux ensemble. Comparer un lecteur de coïncidences cumulées et un lecteur de comptes marginaux.

**Critère.** Attendu, effet relatif possible, invariance au décalage commun pour ces résumés. Contrôler les artefacts de bord.

## CG37-P · Dialogue identifiable

Peut-on distinguer échange, source commune et interaction indirecte ?

**Point de départ.** La non-identifiabilité d’une porte est prouvée. Le dialogue général reste ouvert.

**Hypothèse.** Des architectures différentes peuvent partager les mêmes observations temporelles.

**Attaque prévue.** Comparer les trajectoires visibles et les réponses aux mêmes interventions abstraites pour les familles CG33–34. Exiger une paire témoin ou une séparation exhaustive dans la classe déclarée.

**Critère.** Attendu, classes de mécanismes compatibles. Un témoin réfute l’identification universelle, sans identifier le mécanisme réel.


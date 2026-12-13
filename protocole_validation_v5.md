# Protocole de validation v5 — avant gènes ou Lean

Préparé le 2026-12-12, après le pilote v4 (trajectoires S→H→S, naissance +0,71,
rupture −0,72, 249 protéines). Objectif : vérifier que l'effet « la jonction
d'entrée décide de l'interaction » survit à des contrôles, avant d'étendre
aux gènes ou de formaliser en Lean. On classe les transitions et la dynamique,
pas l'objet, qui est connu.

## Risques à écarter d'abord
1. **Confusion par la composition** : les résidus H sont enfouis, donc très
   connectés, quelle que soit la transition entrante.
2. **Symétrie quasi tautologique** : naissance +0,71 / rupture −0,72 peut
   refléter mécaniquement « dedans vs dehors », pas une loi de trajectoire.
3. **Non-indépendance** : 22 573 trajectoires mais 249 protéines seulement ;
   les intervalles doivent être calculés au niveau protéine, pas résidu.
4. **Sélection** : les trajectoires analysées sont celles qui existent ;
   comparer à des runs S de même longueur (contrôle négatif).

## Contrôles (dans cet ordre)
1. **Permutation à composition constante** par protéine : détruit l'ordre,
   garde les proportions H/S/B. L'effet jonction doit disparaître.
2. **Shuffle à longueurs de runs constantes** : garde dwell et composition,
   détruit l'enchaînement des régimes. Teste si c'est la trajectoire
   (naissance → persistance → rupture) qui porte le signal.
3. **Shuffle markovien** (préserve la matrice de transitions) : teste si les
   méta-patterns apportent au-delà des transitions d'ordre 1.
4. **Bootstrap par protéine** et **réplication split-half** sur un nouvel
   échantillon de protéines jamais utilisées en v2–v4.

## Métriques pré-enregistrées
- Δ degré à la jonction S→H moins Δ à H→S (v3 : +0,106 vs −0,217).
- Degré moyen par longueur de séjour en H (v4 : optimum autour de 4).
- Gain d'AUC composition + dynamique vs composition seule (v3 : 0,688 vs
  0,674), avec intervalle de confiance au niveau protéine.

## Critère de passage
L'effet est retenu seulement s'il survit aux contrôles 1 et 2, se réplique
en split-half, et si le gain d'AUC reste positif hors échantillon.
Sinon, on reformule la définition du défaut avant toute extension.

## Ensuite, au choix
1. Lancer cette validation v5 sur les protéines.
2. Passer directement aux gènes (jonctions d'épissage, enhancers).
3. Formaliser les identités naissance/rupture en Lean.

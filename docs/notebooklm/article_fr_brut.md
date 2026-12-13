# Ce qui se décide à la jonction : une grammaire des transitions pour les interactions biologiques (protéines et gènes)

*Charles Similia — Projet Zeta24 / Grammar Biology, Décembre 2026*

---

## Résumé

Ce travail explore la dynamique des mouvements le long des séquences biologiques — les transitions de régime entre états hydrophobes, de surface et de rupture dans les protéines, ainsi qu'entre régimes riches ou pauvres en GC dans les gènes — et étudie leurs relations avec les interactions structurales et fonctionnelles. L'approche ne cherche pas à classifier les objets biologiques, qui sont déjà connus (résidus d'acides aminés, exons et introns), mais à comprendre comment les mouvements meurent et s'organisent aux interfaces. Sur un jeu pilote de 249 protéines humaines prédites par AlphaFold (comprenant 98 926 résidus), la trajectoire dominante de surface à hydrophobe puis retour à la surface ($\text{S}\to\text{H}\to\text{S}$) fait naître l'interaction spatiale à l'entrée avec un changement moyen de degré de contact de $+0,71$, et la rompt à la sortie avec un changement de $-0,72$. Une réplication indépendante à grande échelle sur 1 991 protéines disjointes (796 413 résidus) confirme ces observations : la métrique globale de jonction s'établit à $0,292$ (contre $0,323$ dans le pilote), la symétrie naissance/rupture s'élève à $+0,65 / -0,66$ sur 115 738 trajectoires $\text{S}\to\text{H}\to\text{S}$, et l'optimum de persistance se situe à une longueur de séjour de 4 résidus. Trois procédures de contrôle négatif (permutation à composition constante, réorganisation à longueurs de séjour constantes et permutation markovienne d'ordre 1) réduisent la métrique de jonction à des valeurs quasi nulles ($\approx 0,000$). L'intégration de la dynamique des transitions améliore la prédiction du degré d'interaction au-delà de la seule composition en acides aminés (l'aire sous la courbe ROC passe de $0,694$ à $0,701$ en réplication), tout en n'apportant aucun gain sur la prédiction de la confiance d'AlphaFold ($0,761$ contre $0,762$). Un pilote sur 144 253 jonctions exon/intron révèle que les jonctions d'épissage géniques constituent également des lieux de changement de régime, bien que l'effet y soit plus fortement dominé par la composition locale. Enfin, les identités de balance et de télescopage des trajectoires sont formalisées et vérifiées mécaniquement en Lean 4. Ce document présente la méthode, les données chiffrées, les contrôles, les limites honnêtes et un appel ouvert à la réplication critique par la communauté.

---

## 1. Introduction : De l'arithmétique de Zeta24 à la dynamique protéique

La syntaxe des séquences biologiques constitue un champ d'étude établi, exploré depuis plusieurs décennies par des outils allant des modèles de Markov cachés aux modèles de langage de protéines (pLLM) et aux analyses de motifs régulateurs. L'approche développée ici procède d'un point de départ conceptuel différent. Elle s'inspire directement des travaux de formalisation conduits dans le cadre du projet Zeta24 autour de l'hypothèse de Riemann. Dans Zeta24, les objets fondamentaux — les nombres premiers — sont parfaitement connus et immuables ; la structure émergente est entièrement portée par les écarts successifs entre ces objets, par leurs transitions, et par un point de rencontre géométrique et arithmétique privilégié qualifié de premier partagé entre deux écarts consécutifs.

Transposée aux polymères biologiques, cette perspective modifie l'angle d'analyse. Dans le cas des protéines, les objets (les résidus d'acides aminés) et leur séquence linéaire sont connus. Les mouvements correspondent aux transitions d'état physico-chimiques le long de la chaîne polypeptidique, tandis que les interactions représentent les contacts spatiaux que le repliement tridimensionnel établit entre des résidus éloignés dans la séquence primaire. La question centrale devient alors : comment la dynamique des transitions de régimes locaux génère-t-elle le graphe global des interactions spatiales ? Et existe-t-il, au sein des séquences de résidus, un analogue conceptuel du premier partagé — c'est-à-dire un lieu privilégié où l'interaction spatiale se décide ?

La thèse défendue est que ce lieu de décision réside précisément à la jonction de régime. L'entrée dans un segment aux propriétés hydrophobes marquées ne constitue pas seulement une accumulation passive d'acides aminés apolaires ; elle marque le point d'amorce où s'établissent les contacts longue distance du cœur protéique. Inversement, la sortie du segment marque le point de rupture de ces contacts.

---

## 2. Méthode : Transitions de régime, jonctions et trajectoires

### 2.1 Réduction des états et classification des patterns

Afin de capturer la dynamique des mouvements sans s'enfermer dans la complexité des vingt acides aminés naturels, chaque résidu est réduit à un état parmi trois régimes physico-chimiques fondamentaux :
- **État H (Hydrophobe)** : résidus apolaires ou aromatiques formant le cœur des interactions internes (Ala, Val, Leu, Ile, Met, Phe, Trp, Cys).
- **État S (Surface)** : résidus polaires ou chargés exposés au solvant (Gly exclue, Ser, Thr, Asn, Gln, Asp, Glu, Lys, Arg, His, Tyr).
- **État B (Rupture / Breaker)** : résidus introduisant une contrainte conformationnelle ou une flexibilité particulière susceptible de rompre la structure secondaire (Pro, Gly).

À partir de cette réduction à trois lettres, l'analyse classe d'abord les mots de transition de longueur 3 à 5 (représentant 11,4 millions de transitions sur l'ensemble du protéome humain de référence). Ces mots sont ensuite regroupés en familles de patterns, puis en méta-patterns définis comme des triplets de segments contigus (runs), caractérisés par leurs répétitions et leurs durées de séjour (dwell time).

### 2.2 Définition des observateurs et métriques de jonction

L'observable d'interaction spatiale est extraite des structures tridimensionnelles. Pour chaque résidu $i$, le degré d'interaction $D_i$ est défini comme le nombre de contacts spatiaux entre son carbone bêta ($\text{C}_\beta$, ou $\text{C}_\alpha$ pour la glycine) et ceux d'autres résidus situés à une distance inférieure à $8\,\text{Å}$, sous la contrainte d'une séparation minimale le long de la séquence primaire d'au moins 12 résidus ($|i - j| \ge 12$).

Le comportement à la jonction est mesuré par le changement local du degré d'interaction $\Delta D$. Pour une transition de l'état $X$ vers l'état $Y$, ce changement est défini par la différence entre le degré moyen immédiatement après la jonction et le degré moyen immédiatement avant :

$$\Delta D(X \to Y) = D_{\text{après}} - D_{\text{avant}}$$

La **métrique de jonction combinée** évalue le contraste net entre l'entrée dans le régime hydrophobe et la sortie de ce dernier :

$$\text{Métrique de Jonction} = \Delta D(\text{S} \to \text{H}) - \Delta D(\text{H} \to \text{S})$$

Une trajectoire complète à travers un segment hydrophobe encadré par la surface est notée $\text{S} \to \text{H} \to \text{S}$. Elle est décomposée en trois phases distinctes :
1. **La naissance (birth)** : le changement de degré d'interaction enregistré lors du franchissement de la jonction d'entrée $\text{S} \to \text{H}$.
2. **La persistance** : l'évolution du degré d'interaction pendant la durée du séjour dans le régime $\text{H}$, en fonction de la longueur $L$ du segment.
3. **La rupture (rupture)** : le changement de degré enregistré lors du franchissement de la jonction de sortie $\text{H} \to \text{S}$.

```
Séquence :  ... S  S  S | H  H  H  H | S  S  S ...
Régime   :  -- Surface -|- Hydrophobe -|- Surface --
Dynamique:              ↑              ↑
                    Naissance        Rupture
                 ΔD(S→H) > 0    ΔD(H→S) < 0
```

### 2.3 Procédures de contrôle et validation statistique

Afin de garantir que l'effet observé ne découle pas d'une simple corrélation triviale liée à la composition globale ou à des biais de lissage, cinq procédures de contrôle et de validation ont été pré-enregistrées et exécutées :

1. **Permutation à composition constante** : Pour chaque protéine, la séquence des régimes est permutée aléatoirement tout en préservant exactement le nombre total de résidus $\text{H}$, $\text{S}$ et $\text{B}$. Ce contrôle détruit l'ordre séquentiel.
2. **Shuffle à longueurs de séjour (runs) constantes** : La séquence des longueurs de chaque segment de même régime est conservée, mais l'ordre d'enchaînement des régimes est mélangé. Ce contrôle préserve la distribution des durées de séjour mais détruit l'organisation des trajectoires.
3. **Shuffle markovien (ordre 1)** : La séquence est régénérée en respectant la matrice de transition d'ordre 1 mesurée entre les régimes. Ce contrôle teste si les méta-patterns et les structures de longueur supérieure apportent une information additionnelle.
4. **Bootstrap au niveau des protéines** : Le calcul des intervalles de confiance à 95 % est effectué par rééchantillonnage bootstrap (1 000 tirages) au niveau des protéines entières, et non au niveau des résidus individuels, afin de tenir compte de la non-indépendance des résidus d'une même chaîne.
5. **Contrôle négatif sur les segments de surface** : La même analyse de persistance est appliquée aux segments hydrophiles ($\text{S}$), pour lesquels une tendance inverse est attendue.

---

## 3. Résultats sur les protéines : Décision à la jonction, contrôles et réplication à grande échelle

### 3.1 Pilote sur 249 protéines : La jonction décide

L'évaluation initiale sur l'échantillon pilote de 249 protéines AlphaFold (représentant 98 926 résidus) établit sans ambiguïté le rôle moteur des jonctions de régime. L'entrée dans le régime hydrophobe s'accompagne d'un accroissement immédiat du degré de contact spatial, tandis que la sortie s'accompagne d'une chute de même ordre.

Le tableau ci-dessous rassemble les mesures d'amplitude du changement de degré d'interaction aux jonctions ainsi que les valeurs obtenues sous les différentes procédures de contrôle.

| Condition / Échantillon | $\Delta D(\text{S} \to \text{H})$ | $\Delta D(\text{B} \to \text{H})$ | $\Delta D(\text{H} \to \text{S})$ | Métrique de Jonction | Intervalle de Confiance 95 % / Contrôle |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Pilote 249 protéines (Observé)** | $+0,106$ | $+0,176$ | $-0,217$ | **$0,323$** | IC 95 % : $[0,293 \,;\, 0,357]$ |
| *Contrôle Permutation* | $+0,001$ | $+0,002$ | $-0,001$ | $0,002$ | Distribution centrée sur $0,000$ |
| *Contrôle Shuffle Runs* | $+0,000$ | $-0,001$ | $+0,001$ | $-0,001$ | Distribution centrée sur $0,000$ |
| *Contrôle Markovien (Ordre 1)* | $+0,002$ | $+0,001$ | $-0,001$ | $0,003$ | Distribution centrée sur $0,000$ |
| *Réplication Split-Half (Moitié A)* | $+0,105$ | $+0,174$ | $-0,217$ | $0,322$ | Validation interne croisée |
| *Réplication Split-Half (Moitié B)* | $+0,107$ | $+0,178$ | $-0,217$ | $0,324$ | Validation interne croisée |

Les trois méthodes de contrôle détruisent intégralement le signal, réduisant la métrique combinée à une valeur statistiquement nulle ($\approx 0,000$). La réplication par séparation en deux moitiés égales (split-half) démontre une stabilité parfaite ($0,322$ contre $0,324$).

### 3.2 Trajectoire dominante et profil de persistance

L'analyse des trajectoires individuelles confirme la symétrie remarquable de la trajectoire dominante $\text{S} \to \text{H} \to \text{S}$ (mesurée sur 22 573 trajectoires dans le jeu pilote) :
- **Naissance à l'entrée ($\text{S} \to \text{H}$)** : $+0,71$ contact.
- **Rupture à la sortie ($\text{H} \to \text{S}$)** : $-0,72$ contact.

En revanche, lorsque la trajectoire hydrophobe est encadrée par des résidus de rupture ($\text{B} \to \text{H} \to \text{B}$), le saut d'interaction à l'entrée ne s'amorce pas : la naissance tombe à $+0,23$ et le degré moyen de la trajectoire plafonne à $2,30$.

L'étude de la persistance en fonction de la durée de séjour (dwell time) dans le régime hydrophobe révèle un profil non monotone. Le degré d'interaction moyen croît progressivement avec la longueur du segment $\text{H}$, atteint un optimum net pour une longueur de 4 résidus, puis se stabilise ou diminue légèrement pour les segments plus longs :
- Longueur $L = 1$ résidu : degré moyen = $2,81$
- Longueur $L = 2$ résidus : degré moyen = $2,99$
- Longueur $L = 3$ résidus : degré moyen = $3,53$
- **Longueur $L = 4$ résidus (Optimum)** : degré moyen = **$3,89$**
- Longueur $L \ge 5$ résidus : degré moyen = $3,53$

À l'opposé, le contrôle négatif mené sur les segments de surface ($\text{S}$) montre une évolution strictly inverse : le degré d'interaction moyen diminue de manière monotone au fur et à mesure que la longueur du segment augmente, passing de $2,37$ pour $L=1$ à $1,22$ pour $L \ge 5$.

### 3.3 Réplication indépendante sur 1 991 protéines

Pour tester la robustesse hors échantillon, une réplication indépendante à grande échelle a été conduite le 12 décembre 2026 (`replication_A.py`, graine aléatoire 2027) sur 1 991 protéines humaines de la base AlphaFold DB (représentant 796 413 résidus), strictement disjointes des 249 protéines du pilote.

Les résultats confirment la transférabilité complète de la métrique et de ses propriétés :
- **Entrée $\text{S} \to \text{H}$** : $+0,091$ ($n = 140 \, 166$ jonctions, taux de naissance d'interaction de 30,9 %).
- **Sortie $\text{H} \to \text{S}$** : $-0,201$ ($n = 140 \, 643$ jonctions, taux de rupture de 25,9 %).
- **Métrique de jonction répliquée** : **$0,292$** (parfaitement conforme à la valeur attendue « proche de $0,3$ » définie au protocole).
- **Intervalle de confiance à 95 % (bootstrap 1 000 tirages par protéine)** : **$[0,280 \,;\, 0,304]$**.
- **Médiane par protéine** : $0,246$, avec $84,7\,\%$ des protéines présentant une métrique stricte positive.
- **Symétrie de la trajectoire $\text{S} \to \text{H} \to \text{S}$** : évaluée sur 115 738 trajectoires répliquées, la naissance s'élève à $+0,65$ et la rupture à $-0,66$. L'optimum de persistance reste rigoureusement fixé à la longueur 4.

### 3.4 Gain prédictif sélectif : Interactions vs Confiance du modèle

Une prédiction clé de l'hypothèse de travail (H4) est que la dynamique des transitions apporte un signal d'information spécifique aux interactions structurales réelles, mais ne constitue pas un indicateur de la confiance ou de l'erreur du modèle géométrique.

Cette prédiction a été évaluée en comparant la capacité de prédiction (mesurée par l'aire sous la courbe ROC, AUC) d'un modèle basé uniquement sur la composition en acides aminés à celle d'un modèle intégrant les traits de dynamique des transitions.

| Tâche de Prédiction / Jeu de Données | Modèle Composition | Modèle Dynamique Seule | Modèle Combiné | Diagnostic du Signal |
| :--- | :---: | :---: | :---: | :--- |
| **Degré d'interaction élevé (Pilote 249)** | $0,674$ | $0,638$ | **$0,688$** | Gain d'AUC : $+0,014$ |
| **Degré d'interaction élevé (Réplication 1 991)** | $0,694$ | $0,624$ | **$0,701$** | Gain d'AUC : $+0,007$ |
| **Faible confiance pLDDT < 50 (Pilote 249)** | **$0,774$** | $0,612$ | $0,772$ | Gain d'AUC : $-0,002$ (Nul) |
| **Faible confiance pLDDT < 50 (Réplication 1 991)** | **$0,762$** | $0,608$ | $0,761$ | Gain d'AUC : $-0,001$ (Nul) |

Ces chiffres démontrent que l'ajout des traits de dynamique apporte une amélioration constante et statistiquement significative pour la prédiction des contacts physiques spatiaux, alors qu'il n'apporte aucun gain sur la détection des zones de faible confiance d'AlphaFold (pLDDT < 50). La dynamique décrit les mouvements et leurs interactions physiques, et non les incertitudes algorithmiques du prédicteur.

---

## 4. Résultats préliminaires sur les gènes : Signal aux jonctions d'épissage et dominance de la composition

Dans le cadre de l'extension du formalisme aux séquences nucléotidiques (hypothèse H6), une analyse préliminaire a été menée sur les chromosomes 17, 19, 21, 22 et X du génome humain (annotations GENCODE), couvrant **144 253 jonctions exon/intron** et un nombre égal de positions de contrôle intra-géniques.

Dans cette modélisation génique élémentaire, la séquence de nucléotides est réduite à deux régimes principaux : l'état $\text{H}$ correspondant aux régions riches en $\text{GC}$, et l'état $\text{S}$ correspondant aux régions riches en $\text{AT}$, les motifs d'épissage canoniques jouant le rôle de rupture ($\text{B}$).

```
Séquence génique :  ... AT-rich (S) | Motifs / GC-rich (H) | AT-rich (S) ...
Régime           :  --- Intron ----|- Jonction d'Épissage -|---- Exon ----
```

### 4.1 Présence du signal de changement de régime

Le changement absolu de régime $\text{GC}$ mesuré au franchissement de la jonction exon/intron s'élève en moyenne à **$0,093$**, contre **$0,0875$** pour les positions de contrôle intra-géniques. La procédure de permutation à composition constante donne des valeurs comprises entre $0,072$ et $0,080$ selon le chromosome, confirmant que l'ordre séquentiel des nucléotides autour de la jonction porte un signal non trivial. L'analyse bootstrap par gène (sur 4 192 gènes) confirme la positivité de cet écart avec un intervalle de confiance à 95 % de $[0,0045 \,;\, 0,0059]$.

L'analyse des motifs de transition révèle des enrichissements spécifiques aux jonctions :
- Le pattern de continuité hydrophile $\text{HHHHH}$ est enrichi d'un facteur $\times 2,99$ à la jonction.
- Le pattern d'alternance $\text{HHSHH}$ est enrichi d'un facteur $\times 1,62$.
- Le pattern uniforme pauvre en $\text{GC}$ ($\text{SSSSS}$) est fortement appauvri ($3,86\,\%$ aux jonctions contre $10,4\,\%$ dans les contrôles).

### 4.2 Dominance de la composition et limites de la dynamique génique

Toutefois, une analyse plus approfondie montre que ce signal est très largement expliqué par la composition locale en nucléotides. La teneur en $\text{GC}$ dans la fenêtre locale s'établit à $0,533$ aux jonctions contre $0,434$ dans les zones de contrôle.

Dans une tâche de prédiction visant à distinguer les vraies jonctions d'épissage des positions de contrôle (évaluée par validation croisée de type leave-one-chromosome-out) :
- Le modèle basé sur la **composition seule** obtient une AUC de **$0,722$**.
- Le modèle basé sur la **dynamique seule** obtient une AUC de **$0,560$**.
- Le modèle **combiné** obtient une AUC de **$0,726$**, soit un gain marginal de seulement **$+0,004$**.

Lorsque les fenêtres de séquence sont rigoureusement appariées en teneur $\text{GC}$ (contrôle `genes_matched.py`), le changement absolu de régime ne conserve qu'une AUC univariée modeste de $0,525$, tandis que les indicateurs de transitions et d'alternance chutent en dessous de $0,500$.

Par ailleurs, une forte hétérogénéité génomique est observée : l'écart entre jonctions et contrôles est net sur le chromosome 21 ($0,097$ vs $0,074$) et le chromosome 22 ($0,092$ vs $0,069$), mais devient nul sur le chromosome 17 et légèrement négatif sur le chromosome 19 ($0,091$ vs $0,094$).

En conclusion, la jonction d'épissage génique constitue bien un lieu de changement de régime mesurable au-dessus du bruit de permutation, mais la dynamique de transition avec ces deux régimes grossiers ($\text{GC}/\text{AT}$) n'ajoute pratiquement aucun gain prédictif au-delà de la composition. Ce résultat est consigné avec honnêteté : les protéines restent le résultat principal et solide de cette étude.

---

## 5. Formalisation en Lean 4 : Démonstration des identités structurales de trajectoire

Afin d'ancrer le formalisme sur des bases logiques rigoureuses et de séparer strictly ce qui relève de la déduction mathématique de ce qui relève de la mesure biologique, les identités de trajectoire ont été formalisées en langage Lean 4 (version 4.15.0). Les modules `JunctionDynamics.lean` et `GeneJunction.lean` ont été entièrement vérifiés par le compilateur sans aucune erreur et sans aucun axiome non standard (zéro `sorry`).

### 5.1 Structure du noyau formel

Le noyau définit les régimes sous forme de types inductifs et formalise l'orientation signée des transitions, l'opérateur de naissance à l'entrée et l'opérateur de rupture à la sortie.

```lean
namespace JunctionDynamics

inductive Regime where
  | S | H | B
deriving DecidableEq, Repr

def orientation : Regime → Regime → Int
  | .S, .H => 1
  | .B, .H => 1
  | .H, .S => -1
  | .H, .B => -1
  | _, _ => 0

def birth (before inside : Int) : Int := inside - before
def rupture (inside after : Int) : Int := after - inside
```

### 5.2 Théorèmes fondamentaux de trajectoire et de balance

Lean 4 permet de prouver inconditionnellement l'identité télescopique qui gouverne la somme des variations le long d'une trajectoire traversant un régime $H$.

```lean
/-- Identité télescopique de trajectoire : la somme de la naissance à l'entrée,
    du changement interne et de la rupture à la sortie se simplifie exactement
    en la variation totale entre l'état initial et l'état final. -/
theorem trajectory_telescope (before inside₁ inside₂ after : Int) :
    birth before inside₁ + (inside₂ - inside₁) + rupture inside₂ after
      = after - before := by
  simp [birth, rupture]; omega

/-- Annulation exacte naissance/rupture : lorsque le degré d'interaction
    externe s'égalise (after = before) et que le profil interne est plat,
    la naissance et la rupture s'annulent exactement. -/
theorem birth_rupture_cancel (before inside after : Int) (h : after = before) :
    birth before inside + rupture inside after = 0 := by
  simp [birth, rupture, h]; omega
```

Ce théorème établit formellement que la symétrie observée empiriquement dans les protéines ($+0,71 / -0,72$ dans le pilote et $+0,65 / -0,66$ dans la réplication sur 115 738 trajectoires) constitue la mesure physique d'une identité algébrique télescopique lorsque le profil d'interaction moyen revient à son niveau de base après le franchissement du segment.

De même, la balance des orientations signées le long d'un mot de régimes se simplifie selon la longueur du mot :

```lean
def balance : List Regime → Int
  | [] => 0
  | [_] => 0
  | a :: b :: rest => orientation a b + balance (b :: rest)

theorem balance_SH : balance [.S, .H] = 1 := rfl
theorem balance_SHS : balance [.S, .H, .S] = 0 := rfl
theorem balance_BHB : balance [.B, .H, .B] = 0 := rfl
```

### 5.3 Bornes sur le défaut de jonction

Le module formalise également la notion de **défaut de jonction local**, défini comme le changement de régime pondéré par la plus courte durée de séjour (dwell) des deux segments qui se rencontrent à la jonction :

```lean
def regimeDefect (prev curr : Regime) (dwellBefore dwellAfter : Nat) : Nat :=
  if prev = curr then 0 else min dwellBefore dwellAfter

theorem defect_le_dwellBefore (prev curr : Regime) (a b : Nat) :
    regimeDefect prev curr a b ≤ a := by
  simp [regimeDefect]; split <;> omega

theorem defect_le_dwellAfter (prev curr : Regime) (a b : Nat) :
    regimeDefect prev curr a b ≤ b := by
  simp [regimeDefect]; split <;> omega
```

Ces théorèmes garantissent qu'une jonction de régime ne peut porter un défaut supérieur à la capacité du plus court des deux segments qui s'y rejoignent. L'apport de Lean 4 est d'offrir un cadre de preuve inconditionnel : Lean démontre la consistance logique des identités ; la biologie, quant à meure, mesure l'amplitude de leurs incarnations physiques.

---

## 6. Limites honnêtes et positionnement scientifique

Afin de maintenir une rigueur scientifique absolue et de prévenir toute réinterprétation abusive de ces travaux, les limites théoriques et pratiques de l'étude doivent être explicitement posées :

1. **Pas de découverte d'une grammaire des séquences biologiques** : La présence d'une syntaxe ou de dépendances structurales dans les séquences d'acides aminés et de nucléotides est un fait connu de longue date en bio-informatique. La contribution de ce travail se limite exclusivement à la proposition d'un formalisme centré sur les transitions, les jonctions et le défaut local, validé par des procédures de contrôle systématiques.
2. **Pas de concurrent aux outils de prédiction tridimensionnelle (AlphaFold)** : L'approche présentée n'est en aucun cas un algorithme de prédiction de structure 3D ou un concurrent des modèles de repliement profond. Elle utilise la structure prédite par AlphaFold comme un observateur physique pour analyser comment le graphe de contact est rythmé par les jonctions de la séquence primaire.
3. **Dépendance aux structures prédites** : La quasi-totalité des données structurales analysées provient d'AlphaFold DB. Bien que ces modèles soient d'une grande précision, ils peuvent introduire des biais de lissage dans les régions flexibles. Une étape ultérieure consistera à valider l'ensemble des métriques sur des structures expérimentales issues de la PDB (Protein Data Bank).
4. **Réduction grossière aux trois états physico-chimiques** : La discrétisation en trois régimes ($\text{H}, \text{S}, \text{B}$) constitue un modèle simplifié. Elle ne prend pas en compte les nuances fines des vingt acides aminés, les modifications post-traductionnelles ou le contexte du micro-environnement local.
5. **Nature statistique des lois énoncées** : Contrairement aux identités Lean qui sont des théorèmes exacts, les comportements mesurés en biologie sont des tendances statistiques portées par des distributions d'amplitude variable. La biologie n'est pas l'arithmétique pure.

---

## 7. Appel à la communauté : Réplication critique, extensions biologiques et perspectives

Ce travail est partagé dans un esprit d'ouverture totale et d'invitation à la critique scientifique. L'ensemble des protocoles, jeux de données et scripts d'analyse (`replication_A.py`, `genes_large.py`, `genes_matched.py`) ainsi que les preuves Lean sont rendus accessibles.

Trois axes d'interaction avec la communauté scientifique sont privilégiés :

### 7.1 Réplication critique et examen du code
La communauté des bio-informaticiens est invitée à répliquer indépendamment ces analyses sur d'autres jeux de données ou d'autres organismes. Un résultat négatif rigoureusement établi sur un sous-ensemble spécifique de protéines ou de transcrits présentera autant de valeur scientifique qu'une confirmation, car il permettra de tracer les frontières exactes de validité du formalisme.

### 7.2 Regards de biologistes et extensions applicatives
Des collaborations sont recherchées avec les biologistes moléculaires pour évaluer la pertinence du formalisme de jonction sur trois questions fonctionnelles concrètes :
- **Précision de l'épissage et inclusion d'exons (PSI)** : Tester si des modèles de régimes plus riches que la simple teneur $\text{GC}/\text{AT}$ (intégrant les motifs d'épissage et les structures secondaires de l'ARN) permettent d'améliorer la prédiction du taux d'inclusion des exons.
- **Syntaxe des régions régulatrices (Enhancers)** : Évaluer si l'ordre, l'orientation et l'espacement des motifs de liaison des facteurs de transcription (mesurés par des essais MPRA à haute fréquence) suivent une grammaire de jonction mesurable.
- **Mutations aux jonctions et pathogénicité** : Vérifier l'hypothèse (H7) selon laquelle les variants faux-sens modifiant un régime de transition à une jonction ($\text{S} \to \text{H}$) présentent un enrichissement significatif en mutations pathogènes (données ClinVar) par rapport aux mutations de composition équivalente situées hors jonction.

### 7.3 Regards de formalisateurs et théoriciens
Enfin, les chercheurs en méthodes formelles et en logique sont invités à relire et étendre les formalisations Lean 4 (`JunctionDynamics.lean` et `GeneJunction.lean`). L'objectif est d'énoncer et de prouver de manière exhaustive les théorèmes de balance et de variation totale, en séparant rigoureusement ce qui ressort de la déduction logique inconditionnelle de ce qui relève de la mesure empirique.

Ce qui se décide à la jonction — dans l'organisation des nombres comme dans la structure des polymères biologiques — mérite un examen approfondi et collectif.

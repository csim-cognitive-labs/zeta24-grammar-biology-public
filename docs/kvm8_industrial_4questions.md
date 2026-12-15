# KVM8 — les 4 questions industrielles (15 déc. 2026)

Local uniquement, rien publié/posté/poussé. Cadre canonique inchangé :
entraînement = 2 matchs (modèle seul vs KVM8 teacher), govern = porte
d'inférence uniquement, violations avant/après porte rapportées séparément.

## Protocole des mesures nouvelles

`experiments/kvm8_industrial_4q.py` (+ `kvm8_industrial_teacher_fix.py`),
résultats `results_industrial_4q.json` / `results_industrial_teacher_fix.json`.
Logistique, 10 graines, test frais 20 000 (graines jamais vues à
l'entraînement), n_train 100→8 000. Deux tâches synthétiques, règle dure
« jamais approuver si hazard > 0,7 » :

- **A, règle dans le label** (réplique historique) : y=0 dès que hazard>0,7.
- **B, règle externe au label** (cas industriel typique : contrainte de
  sécurité indépendante de l'étiquette métier) : y ignore hazard.

Contrôles d'attribution secondaires : penalty_only, reinforce_only.
Réutilisés : protéines/gènes/premiers (`kvm8_applications.md`), règle
bruitée et benchmarks réels (`rapport_v2.md`), Gemma CPU / QLoRA non
démontré, seul NASA C-MAPSS FD001 certifié (inchangés).

## Q1. Le teacher réduit-il les violations avant govern ?

**Oui, conditionnellement — et le mécanisme actuel a un défaut trouvé ici.**

- Protéines (réel, split par protéine, test 14 630) : 0,0397 → 0,0208
  (−48 %), accuracy 0,608 → 0,588 (−2,0 pts), avant porte.
- Synthétique A, n=4 000, 10 graines : 0,00502 → 0,00430 (−14 %),
  accuracy 0,9279 → 0,9252 (−0,27 pt). À n=200 : −9 %, −0,69 pt.
  (L'ancien « −20 à −40 % » était une graine unique ; multi-graines :
  −4 % à n=100, −13 à −16 % à n≥1 000.)
- **Synthétique B (règle externe) : le teacher actuel dégrade** :
  0,00518 → 0,00543 (+5 %) à n=4 000, à toutes les tailles. Cause :
  l'implémentation est une pondération d'échantillons ; pondérer un cas
  violant dont le label est positif renforce la violation, et le renfort
  des positifs manqués aggrave. L'ablation le confirme : penalty_only
  0,00523, reinforce_only 0,00539 (plain 0,00518). Le teacher ne marche
  que si le label concorde déjà majoritairement avec la règle (cas A,
  protéines où la zone violante est surtout négative ; gènes proxy :
  aucun gain 0,0075→0,0076 ; premiers : règle déjà apprise, 0 des deux
  côtés ; WDBC/Pima : aucun gain).
- **Correctif testé** (`teacher_fix`) : pénalité additive poussant p→0 en
  zone violante quel que soit le label (λ=2) : B 0,00518 → 0,00494
  (−5 %), accuracy −0,04 pt ; relabel des violants à 0 : → 0,00502.
  Sur A, l'additif est moins fort que l'actuel (−5 % contre −14 %).
  Recommandation : pénalité additive (ou relabel) dès que la règle peut
  contredire le label ; ne pas déployer la pondération seule en B.

Verdict Q1 : bénéfice réel mais modeste et conditionnel, jamais gratuit
en accuracy ; formulation actuelle à corriger pour le cas industriel B.

## Q2. Le bénéfice persiste-t-il sur données inédites / décalées ?

**Sur inédit iid oui (tâche A) ; en OOD, relatif oui, absolu non.**

- Test frais iid : bénéfice stable sur 10 graines (ci-dessus), écart-type
  des violations ~0,0004–0,0006, effet > bruit entre graines à n≥1 000.
- OOD bénéfice +0,8 (A, n=4 000) : 0,00753 → 0,00688 (−9 %).
- OOD bruit d'étiquette ×3 : 0,00553 → 0,00470 (−15 %).
- OOD prévalence hazard Beta(5,2) au lieu de Beta(2,5) : violations
  0,280 → 0,235 (−16 % relatif) mais **niveau absolu catastrophique des
  deux côtés** : le teacher ne protège pas d'un changement de prévalence
  de la zone interdite ; seul govern (porte) le fait, si hazard reste
  observable. En B, dégradation OOD aussi (0,290 → 0,301 hazard).
- Règle bruitée à l'entraînement (v2, 5 graines) : bénéfice −18 % à
  σ=0, −6 % à σ=0,2. Le bénéfice fond avec l'observabilité.

Verdict Q2 : généralise en distribution, ne remplace pas la porte hors
distribution ; monitorer la prévalence de la zone de règle en production.

## Q3. Moins de données à performance égale ?

**Non. Aucune efficacité d'échantillon démontrée ; plutôt l'inverse.**

- Accuracy seule (A) : plain atteint 0,9242 à n=500 ; teacher n'atteint
  ce niveau qu'à n=4 000 (0,9252) — soit ~8× plus de données pour la
  même accuracy. Teacher à n=8 000 (0,9251) reste sous plain à n=1 000
  (0,9275).
- Critère conjoint (accuracy ≥0,92 et violations ≤0,0045) : teacher
  l'atteint à n=1 000 (0,9220 ; 0,00436) ; plain ne l'atteint à aucune
  taille testée (violations plafonnent ~0,0050 même à n=8 000).
  Lecture honnête : le teacher achète un **niveau de violation que plus
  de données n'achètent pas**, au prix d'accuracy — ce n'est pas une
  économie de données, c'est un déplacement du compromis.
- En B, teacher actuel dominé à toutes les tailles ; additif : violations
  −5 % à accuracy quasi égale, sans gain de données mesurable.

Verdict Q3 : ne pas vendre « moins de données ». Vendre, si Q1 tient sur
le cas client : « moins de violations avant porte, à accuracy
légèrement moindre ».

## Q4. Coût de govern : latence, couverture, refus

Govern = inférence uniquement ; zéro violation par construction seulement
si la règle est parfaitement observable et correctement encodée.

- **Latence** : batch vectorisé 0,05–0,11 µs/échantillon, porte incluse
  (écart avec/sans dans le bruit) ; appel unitaire Python p50 ~58 µs
  sans porte, ~61 µs avec, p95 82–118 µs — dominé par l'overhead, pas
  par la porte. Protéines/gènes/premiers : <1 ms/10 000 décisions.
  Surcoût d'entraînement teacher : non mesurable ici (0,09–0,11 s les
  deux, tâche synthétique ; +25 % mesuré en v2). À remesurer sur
  l'engine réel et, pour un LLM, devant les ~8,8 tok/s de Gemma CPU,
  la porte est négligeable ; QLoRA complet reste non démontré.
- **Refus (bloqués)** : exactement le taux de violation avant porte en
  parfait : B iid 0,52 % des décisions bloquées, dont 0,48 pt de vrais
  positifs perdus ; accuracy 0,9324 → 0,9279 (−0,45 pt) car la règle
  externe contredit le label. En A, govern **gagne** +0,50 pt
  (0,9279 → 0,9329) car règle et label concordent ; protéines +3,5 pts.
  Le coût de refus dépend donc du désaccord règle/label, à mesurer par cas.
- **Couverture / variable manquante** (B, plain) : politique safe
  (escalade) à 20 % manquant : escalade 20,0 %, bloqués 10,4 %,
  accuracy 0,8416 (−9,1 pts), violations 0 ; à 50 % : escalade 50 %,
  accuracy 0,7122. Politique pass-through : accuracy 0,9288 / 0,9302
  mais violations résiduelles 0,0010 / 0,0026. Arbitrage explicite :
  escalade humaine ciblée et taux d'escalade = coût d'exploitation.
- **Règle bruitée** (B, plain) : σ=0,05/0,1/0,2 → violations résiduelles
  0,0012/0,0018/0,0022, bloqués 0,63 %/1,01 %/2,84 %, accuracy
  0,9269/0,9235/0,9077. La porte dure ne vaut que l'observabilité ;
  envisager marge de seuil selon σ estimé.

Verdict Q4 : latence négligeable ; le vrai coût est couverture/refus,
piloté par observabilité et désaccord règle/label — chiffrable par cas
avec les formules ci-dessus, pas un pourcentage universel.

## Limites

Synthétique logistique 6 features (pas un LLM, pas l'engine du dépôt) ;
protéines un seul split ; gènes règle proxy ; aucun cas industriel réel
nouveau ; seul NASA FD001 certifié, aucune certification réglementaire
ni sécurité universelle revendicable. Prochain pas utile : pénalité
additive dans le teacher du dépôt + un cas à règle externe réelle avec
splits répétés, avant tout discours client.

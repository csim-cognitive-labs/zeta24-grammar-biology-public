# Hypothèses gènes — falsifiables

Cadre : on ne classe pas l'objet connu (exon, intron, motif), on étudie la
dynamique des mouvements (transitions de régime le long de la séquence) et
leurs interactions (jonctions d'épissage comme lieux de décision).

- **G1. La jonction est un lieu de changement de régime.**
  Prédiction : le changement absolu de régime GC à la jonction dépasse les
  positions de contrôle et la permutation à composition constante.
  Réfutation : écart nul ou négatif après appariement GC, sur plusieurs chromosomes.
  État : soutenue faiblement (0,093 contre 0,0875 contrôle, permutation ≈ 0,072–0,080),
  mais hétérogène selon le chromosome (chr19 négatif).

- **G2. Les patterns de transitions à la jonction sont enrichis en alternance.**
  Prédiction : patterns HSHSH, HHSHH surreprésentés ; SSSSS appauvri.
  Réfutation : enrichissement expliqué par la seule composition GC.
  État : patterns enrichis observés, mais largement portés par la composition
  (GC fenêtre 0,533 jonction contre 0,434 contrôle).

- **G3. La dynamique prédit la jonction au-delà de la composition.**
  Prédiction : gain d'AUC combiné contre composition seule, validation par chromosome.
  Réfutation : gain ≤ 0,005 ou non répliqué.
  État : gain faible +0,004 (0,726 contre 0,722) ; dynamique seule 0,560.
  À ce stade, non établie au sens fort.

- **G4. Naissance/rupture de régime à l'entrée/sortie d'exon sont symétriques.**
  Prédiction : |naissance| ≈ |rupture| en moyenne, comme S→H→S protéique.
  Réfutation : asymétrie systématique donneur contre accepteur.
  État : à tester proprement en séparant donneur et accepteur par brin.

- **G5. Le défaut de jonction prédit l'inclusion d'exon (PSI).**
  Prédiction : gain hors échantillon sur PSI, validation par gène, au-delà des
  motifs canoniques et de la composition.
  Réfutation : gain nul après inclusion des variables canoniques.
  État : non testée, données PSI à intégrer (VastDB ou équivalent).

- **G6. Les mutations de jonction sont enrichies en pathogénicité.**
  Prédiction : variants créant/détruisant un changement de régime enrichis
  pathogènes ClinVar, à conservation contrôlée.
  Réfutation : enrichissement nul après appariement.
  État : non testée.

- **G7. La grammaire des enhancers transfère.**
  Prédiction : ordre/orientation/espacement des motifs prédisent l'activité
  MPRA au-delà de l'inventaire, validation par chromosome.
  Réfutation : gain nul hors échantillon.
  État : non testée.

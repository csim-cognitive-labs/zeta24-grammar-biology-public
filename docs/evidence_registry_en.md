# Evidence registry — 2026-12-15

One page linking each claim to its status, report and repository. English is primary; French version: `registre_preuves_fr.md`. We study transition dynamics and interactions, not classification of the known object.

## Proteins — replicated and controlled
- Junction metric 0.292 on 1,991 fresh proteins, 796,413 residues; entry +0.65, exit −0.66, persistence optimum ~4; composition/dwell/Markov controls ≈0. Robust to state variants 0.21–0.37.
- Experimental PDB deduplicated: 0.54 in structured domains; gap vs 0.29 is selection, matched AlphaFold identical 0.533. Never claim experimental ×1.8.
- Boundaries: no causal DML claim, spectral route closed, ClinVar negative.
- Two entities, pre-registered replication v2: 627 fresh capped biological assemblies (≤8 chains, ≤400 kDa, disjoint from pilot 600 and v1 822), M1 +0.0277 vs controls 5.5–9.4× lower, M2 door-to-door +0.0041, M4 partner profiles +0.0650. Scope: ordinary-sized heterocomplexes; pair predictor, causal and virus-host claims not established. Reports: `two_entities_replication_v2_protocol_en.md`, `two_entities_replication_v2_resultats.md`.
- Replication v1 without cap failed pre-registered criteria (mega-assemblies); pair predictor gain +0.008 below threshold; virus-host raw signal ~92% composition, fragile. Reports: `two_entities_replication_resultats.md`, `pair_predictor_resultats.md`, `virus_host_resultats.md`, `grammaire_deux_entites_resultats.md`.
- Break point: no threshold or ceiling; near-linear erosion proteins/interfaces, (1-p)² law for primes. Report: `point_break_plafond.md`.

## Genes — preliminary
- Global exon inclusion PSI weakly improved by dynamics, R² +0.0236, no tissue specificity; initial junction result dominated by GC composition. Report: `psi_tissu_resultats.md`.

## Zeta24 Lean — conditional / open
- Does not prove RH: terminal theorem conditional on a hypothesis equivalent to RH. Q475/E526 open.
- Prime predictor does not beat known baselines (small-factor wheel, Markov mod 6). E466 to be re-read in the private repository before any conclusion; nothing private published.

## KVM8 teacher/govern — bounded
- Two training arms only: model alone vs KVM8 teacher; govern at inference only. Teacher useful when rule observable and imperfectly learned (proteins violations 0.0397 → 0.0208, govern 0), redundant when already learned, not demonstrated on gene proxy. Only NASA C-MAPSS FD001 certified; no sample-efficiency gain observed.

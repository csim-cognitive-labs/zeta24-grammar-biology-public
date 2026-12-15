# Two-entity grammar — replication protocol, pre-registered (2026-12-14)

Status: **prepared, not run**. Awaits Charles's choice between
1. this replication (recommended), 2. pair predictor, 3. virus-host.
Nothing here is a result. English is the main version; French summary
at the end.

## Why

Pilot of 2026-12-14 (`grammaire_deux_entites_resultats.md`): 600 PDB
heterocomplexes, asymmetric unit. M1 junction enrichment at interfaces
+0.0313 (controls ~0.003), M2 junction-facing-junction +0.0052,
M4 partner profile correlation 0.882 vs 0.844 random pairs.
Preliminary: one sample, crystal-packing interfaces possible, no
family deduplication, exposed surface by intra-chain degree, not SASA.

## Sample, disjoint from the pilot

- Biological assemblies only (preferred assembly, PDBe/RCSB assembly
  files), not the asymmetric unit. X-ray, resolution ≤ 2.5 Å,
  heterocomplexes, 2-4 protein entities.
- Exclude every pilot complex: same PDB id, same sequence set, or any
  chain sharing a sequence cluster with a pilot chain.
- Family deduplication: cluster all chains at 30% sequence identity
  (MMseqs2 or equivalent); keep one complex per cluster-pair
  combination. Bootstrap resamples cluster-pairs, not complexes, so
  homology cannot inflate precision.
- Target ≥ 600 complexes after filtering; report the funnel
  (eligible, fetched, excluded at each step) like the pilot.
- Interface: ≥ 30 inter-chain CB contacts < 8 Å, ≥ 12 interface
  residues per chain, same thresholds as the pilot.

## Metrics, identical definitions to the pilot

- M1: junction rate at interface minus exposed non-interface surface.
  Primary endpoint. Also strict S↔H junction.
- M2: double-junction contact rate minus independence expectation.
- M4: partner transition-profile correlation minus random-pair mean.
- Controls, 50 draws each: composition-constant permutation,
  dwell-preserving shuffle, first-order Markov shuffle.
- Sensitivity, reported beside the main numbers, never instead:
  real SASA (FreeSASA or equivalent) for exposed surface; interface
  threshold 20 and 50 contacts; homocomplexes as a separate stratum.

## Pass / stop criteria, fixed before running

- Replication holds if M1 ≥ +0.015 (half the pilot effect), its
  cluster bootstrap 95% CI excludes 0, and M1 is at least 3× every
  control mean; and M2 > 0 with CI excluding 0.
- M4 is supporting evidence only: partner-specific excess ≥ +0.015
  over random pairs.
- If M1 fails any condition: negative boundary of the method,
  published as such, no pair predictor built on it.
- If M1 holds but M2 fails: junction enrichment replicates,
  door-facing-door does not; say exactly that, separately.

## Then, only if it holds

Pair predictor (experiment B) on the replication sample with
cluster-grouped cross-validation, composition baseline first;
virus-host (G2-3) after that. M(z) from Charles's private Zeta24
tours work still to be located in the private repository before any
formal claim linking the two grammars; nothing private is published.

---

## Résumé français

Protocole préparé le 2026-12-14, non lancé, en attente du choix de
Charles : réplication du pilote deux entités sur assemblages
biologiques, échantillon disjoint des 600 complexes du pilote,
déduplication par famille à 30 % d'identité, mêmes métriques M1/M2/M4
et mêmes contrôles, critères de réussite et d'arrêt fixés avant calcul
(M1 ≥ +0,015, IC95 excluant 0, ≥ 3× les contrôles ; M2 > 0). Échec de
M1 = frontière négative publiée, pas de prédicteur de paire.

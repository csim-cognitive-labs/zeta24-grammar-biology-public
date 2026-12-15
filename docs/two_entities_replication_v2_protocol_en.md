# Two-entity grammar — replication v2 protocol, pre-registered (2026-12-14)

Status: **pre-registered before any v2 calculation**. Written after
replication v1 (`two_entities_replication_resultats.md`, verdict
negative boundary under its criteria) and before touching v2 data.
Nothing here is a result. English is the main version; French summary
at the end. Nothing is published, posted or pushed.

## Why v2

Replication v1 (n = 822 preferred biological assemblies, disjoint
from the 600-complex pilot) found M1 +0.0328, magnitude replicated,
but only 2.3–3.1× the sequence controls (bar: ≥3× every control) and
M2 −0.0016, CI including 0. A post-hoc diagnostic showed four
mega-assemblies (180–240 chains, 50.6% of interface residues, admitted
because the v1 protocol had no stoichiometry/mass cap, unlike the
pilot's 400 kDa cap) drove the inflated controls and the M2 failure;
on the ≤8-kept-chains subset every criterion would have passed. That
subset was chosen after seeing the numbers, so it is a hypothesis.
V2 tests it on a fresh sample with the cap fixed in advance.

## Sample, fresh and disjoint from pilot and v1

- Preferred biological assemblies only (PDBe preferred flag, RCSB
  assembly mmCIF), never the asymmetric unit. X-ray, resolution
  ≤ 2.5 Å, 2–4 protein entities, heterocomplexes.
- **Cap fixed in advance**: at most **8 protein chains of ≥40
  residues** in the preferred assembly, **and** estimated assembly
  mass **≤ 400 kDa** (110 Da per residue over chains ≥40 aa).
  Exceeding either cap excludes the complex, counted in the funnel.
  This is at least as strict as the v1 post-hoc ≤8-kept-chains subset.
- **Disjointness**: exclude every pilot (600) and replication-v1 (822)
  complex by PDB id; exclude any candidate sharing a 30%-identity
  sequence cluster (MMseqs2 `easy-cluster --min-seq-id 0.3 -c 0.8
  --cov-mode 0 --cluster-mode 0`) with any pilot chain or any v1
  kept chain, checked at entity-sequence prefilter and again on
  observed kept-chain sequences at final selection.
- Family deduplication: one complex per sorted cluster-tuple of kept
  chains, first in shuffled order. Bootstrap resamples deduplicated
  complexes (cluster-pair units), 2,000 draws.
- Shuffle seed 20261216. Target ≥ 600 complexes after filtering;
  report the full funnel. No criterion is relaxed to reach target;
  if the pool is exhausted below 600, report the n reached.
- Interface: ≥ 30 inter-chain CB contacts < 8 Å (CA if no CB),
  ≥ 12 interface residues per chain, chains ≥ 40 residues, hetero
  pair = different observed sequences. Identical to pilot and v1.

## Metrics, identical definitions to pilot and v1

Families H/S/B; junction = family differs from previous or next
consecutive residue (consecutiveness by label_seq_id); exposed =
intra-chain degree ≤ 2 and non-interface.

- M1: junction rate at interface minus exposed non-interface surface.
  Primary endpoint. Also strict S↔H junction.
- M2: double-junction contact rate minus independence expectation.
- M4: partner transition-profile correlation minus random-pair mean
  (200 random draws), supporting only.
- Controls, 50 draws each: composition-constant permutation,
  dwell-preserving run shuffle, first-order Markov shuffle.
- Sensitivities, beside the main numbers, never instead: real SASA
  exposed surface (Shrake–Rupley, relative SASA ≥ 0.25); interface
  thresholds 20 and 50 contacts; per-complex unweighted M1/M2.

## Pass / stop criteria, fixed before running

- Replication holds if **M1 ≥ +0.015**, its bootstrap 95% CI excludes
  0, and **M1 ≥ 3× every control mean**; and **M2 > 0** with CI
  excluding 0.
- M4 supporting: partner-specific excess ≥ +0.015 over random pairs.
- If M1 fails any condition: negative boundary, reported as such.
- If M1 holds but M2 fails: junction enrichment replicates,
  door-facing-door does not; say exactly that, separately.
- No post-hoc subset may overturn the verdict; any diagnostic is
  reported beside the primary result, never instead of it.

Script `ppi_two_entities_replication_v2.py`, raw results
`docs/two_entities_replication_v2_results.json`, report
`docs/two_entities_replication_v2_resultats.md`.

---

## Résumé français

Protocole v2 pré-enregistré le 2026-12-14 avant tout calcul v2, après
la frontière négative de la réplication v1 (M1 +0,0328 mais contrôles
trop hauts, M2 non répliqué, 4 méga-assemblages dominants). Échantillon
frais disjoint du pilote 600 et de la réplication 822, exclusion par
cluster 30 % contre les chaînes des deux, plafond fixé d'avance :
≤8 chaînes protéiques ≥40 aa dans l'assemblage préféré et masse
estimée ≤400 kDa. Mêmes métriques M1/M2/M4, mêmes contrôles, mêmes
critères : M1 ≥ +0,015, IC95 excluant 0, ≥3× chaque contrôle, M2 > 0
IC excluant 0. Aucun sous-ensemble post-hoc ne peut renverser le
verdict. Rien publié.

# LB-CL-DIA Reproduction

This repository is a code reproduction workspace for the paper:

`A Lightweight Blockchain-Assisted Certificateless Cloud Data Integrity Auditing Scheme Without Third-Party Auditor`

The project structure is organized around the paper's system entities, core algorithms, smart contracts, and experiments so we can implement and verify the scheme module by module.

## Directory Layout

- `src/lbcldia/common/`: shared primitives such as hashes, curve wrappers, and common types.
- `src/lbcldia/entities/`: KGC, data owner, edge node, CSP, and blockchain-facing roles.
- `src/lbcldia/protocols/`: the nine core algorithms defined in the paper.
- `src/lbcldia/contracts/`: local smart-contract reproductions or Python-side contract stubs.
- `src/lbcldia/storage/`: file block splitting, metadata, and audit record handling.
- `src/lbcldia/security/`: security-game simulations and adversary models.
- `src/lbcldia/experiments/`: benchmark and evaluation scripts aligned with the paper.
- `tests/`: unit and integration tests.
- `docs/`: paper notes, implementation decisions, and reproduction logs.
- `scripts/`: helper scripts for local runs.
- `data/`: local input data and generated intermediate outputs.
- `artifacts/`: compiled contract artifacts or benchmark outputs.

## Paper-to-Code Mapping

The current module plan follows the paper's Section III definition:

1. `Setup`
2. `PartialKeyGen`
3. `UserKeyGen`
4. `TagGen`
5. `TagVerify`
6. `Store`
7. `ChalGen`
8. `ProofGen`
9. `ProofVerify`

## Next Implementation Order

Recommended order for reconstruction:

1. Shared cryptographic primitives and types
2. `Setup`, `PartialKeyGen`, `UserKeyGen`
3. `TagGen` and `TagVerify`
4. `Store` and block preprocessing
5. `ChalGen`, `ProofGen`, `ProofVerify`
6. Smart-contract layer
7. Security experiments and benchmarks

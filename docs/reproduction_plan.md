# Reproduction Plan

## Stage 1

Build the local Python implementation of the scheme:

- elliptic curve group wrapper
- hash helpers
- typed containers for keys, tags, challenges, and proofs

## Stage 2

Implement the paper's nine algorithms with deterministic tests.

## Stage 3

Add a local blockchain or mock smart-contract layer for:

- `StoreRes`
- `ChalRes`
- `ProofVerify`

## Stage 4

Reproduce benchmark-style experiments from the paper:

- algorithm runtime vs. number of challenged file blocks
- smart-contract execution time
- gas-related measurements if a local EVM environment is added

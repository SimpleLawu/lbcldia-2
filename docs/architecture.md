# Architecture Notes

## Entities

- `kgc.py`: system setup and partial private key generation.
- `data_owner.py`: key ownership, local tag completion, upload flow.
- `edge_node.py`: outsourced heavy tag computation and audit scheduling.
- `csp.py`: storage and proof generation.
- `blockchain.py`: smart-contract interaction boundary.

## Protocol Modules

Each algorithm in the paper gets its own module so we can validate formulas, inputs, outputs, and tests independently.

## Contracts

The paper explicitly mentions three smart-contract operations:

- `StoreRes`
- `ChalRes`
- `ProofVerify`

These are separated from the protocol layer because they represent blockchain execution rather than pure local cryptographic logic.

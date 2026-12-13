# DeltaCRDT: Tombstone-Compacted Observed-Remove Set

[![CI](https://github.com/subratsahu3/delta-crdt/actions/workflows/ci.yml/badge.svg)](https://github.com/subratsahu3/delta-crdt/actions/workflows/ci.yml)

**Live Interactive Web App:** [https://subratsahu3.github.io/delta-crdt/](https://subratsahu3.github.io/delta-crdt/)


A lightweight, conflict-free replicated data type (CRDT) engine with active tombstone garbage collection for real-time peer-to-peer decentralized synchronization.

## Features
- **Strong Eventual Consistency (SEC):** Mathematically provable convergence without central locking or leader election.
- **Add-Wins Semantics:** Concurrent add and delete operations cleanly resolve in favor of data preservation.
- **Tombstone Pruning:** Periodic compaction frees memory from canceled element tags.

## Run Tests
```bash
python -m unittest discover -s tests -p "test_*.py"
```

## Author
Subrat Sahu (@subratsahu3) — subratsahu195@gmail.com

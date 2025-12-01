# SWAP Gate

## Intuitive Description

The SWAP gate exchanges the states of two qubits. If qubit A is in state |ψ⟩ and qubit B is in state |φ⟩, after SWAP they become |φ⟩ and |ψ⟩ respectively.

## Mathematical Definition

### Matrix Representation

$$SWAP = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}$$

### Action

- SWAP|00⟩ = |00⟩
- SWAP|01⟩ = |10⟩
- SWAP|10⟩ = |01⟩
- SWAP|11⟩ = |11⟩

## Common Use Cases

1. Routing qubits in quantum circuits
2. Quantum algorithms requiring qubit reordering
3. Implementing permutations

## Relations with Other Gates

- SWAP² = I (self-inverse)
- SWAP = CNOT(0,1) CNOT(1,0) CNOT(0,1) (3 CNOTs)

## Quick Reference

| Property | Value |
|----------|-------|
| Qubits | 2 |
| Self-Inverse | Yes |
| CNOT Decomposition | 3 CNOTs |
| Qiskit | `qc.swap(q0, q1)` |

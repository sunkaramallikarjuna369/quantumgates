# CZ Gate (Controlled-Z)

## Intuitive Description

The CZ gate applies a Z gate to the target qubit if the control is |1⟩. Unlike CNOT, CZ is symmetric - it doesn't matter which qubit is control and which is target!

## Mathematical Definition

### Matrix Representation

$$CZ = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & -1 \end{pmatrix}$$

### Action

Only |11⟩ gets a phase flip: CZ|11⟩ = -|11⟩

## Common Use Cases

1. Creating entanglement
2. Graph state preparation
3. Symmetric controlled operations
4. Quantum error correction

## Relations with Other Gates

- CZ² = I (self-inverse)
- CZ = (I⊗H) CNOT (I⊗H)
- CZ is symmetric: CZ(0,1) = CZ(1,0)

## Quick Reference

| Property | Value |
|----------|-------|
| Qubits | 2 |
| Symmetric | Yes |
| Self-Inverse | Yes |
| Qiskit | `qc.cz(q0, q1)` |

# Z Gate (Pauli-Z, Phase Flip)

## Intuitive Description

The Z gate is the phase-flip gate. Unlike the X gate which flips |0⟩ ↔ |1⟩, the Z gate leaves |0⟩ unchanged but adds a negative sign (phase of π) to |1⟩. This means Z|0⟩ = |0⟩ and Z|1⟩ = -|1⟩.

The Z gate is crucial for understanding quantum phase and is fundamental to many quantum algorithms.

On the Bloch sphere, the Z gate represents a 180° rotation around the Z-axis.

## Mathematical Definition

### Matrix Representation

$$Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$$

### Action on Basis States

$$Z|0\rangle = |0\rangle$$
$$Z|1\rangle = -|1\rangle$$

### Eigenvalues and Eigenstates

- Eigenvalue +1: |0⟩
- Eigenvalue -1: |1⟩

## Geometric Interpretation

On the Bloch sphere, the Z gate is a **180° rotation around the Z-axis**.

## Common Use Cases

1. Phase kickback in quantum algorithms
2. Controlled-Z gates for entanglement
3. Grover's algorithm, Deutsch-Jozsa
4. Phase-flip error correction

## Relations with Other Gates

- Z² = I (self-inverse)
- ZX = -iY
- ZY = iX
- HZH = X

## Quick Reference

| Property | Value |
|----------|-------|
| Matrix | [[1,0],[0,-1]] |
| Eigenvalues | +1, -1 |
| Eigenstates | \|0⟩, \|1⟩ |
| Rotation Axis | Z-axis |
| Rotation Angle | 180° |
| Qiskit | `qc.z(qubit)` |

# S Gate (Phase Gate, √Z)

## Intuitive Description

The S gate applies a phase of π/2 (90 degrees) to the |1⟩ state. It's the square root of the Z gate: S² = Z. The S gate is important for creating certain quantum states and is part of the Clifford group.

## Mathematical Definition

### Matrix Representation

$$S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}$$

### Action on Basis States

$$S|0\rangle = |0\rangle$$
$$S|1\rangle = i|1\rangle$$

### Eigenvalues and Eigenstates

- Eigenvalue 1: |0⟩
- Eigenvalue i: |1⟩

## Geometric Interpretation

On the Bloch sphere, the S gate is a **90° rotation around the Z-axis**.

## Common Use Cases

1. Phase manipulation in quantum circuits
2. Part of the Clifford group
3. Building block for T gate (T² = S)
4. Quantum error correction

## Relations with Other Gates

- S² = Z
- S⁴ = I
- T² = S

## Quick Reference

| Property | Value |
|----------|-------|
| Matrix | [[1,0],[0,i]] |
| Eigenvalues | 1, i |
| Rotation Axis | Z-axis |
| Rotation Angle | 90° |
| Qiskit | `qc.s(qubit)` |

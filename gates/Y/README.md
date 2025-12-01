# Y Gate (Pauli-Y)

## Intuitive Description

The Y gate is one of the three Pauli gates (X, Y, Z). It performs both a bit flip AND a phase flip simultaneously. You can think of it as combining the effects of X and Z gates, but with an additional factor of i (the imaginary unit).

When applied to |0⟩, the Y gate produces i|1⟩. When applied to |1⟩, it produces -i|0⟩. This combination of bit flip and phase makes the Y gate unique among the Pauli gates.

On the Bloch sphere, the Y gate represents a 180° rotation around the Y-axis.

## Mathematical Definition

### Matrix Representation

$$Y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}$$

### Action on Basis States

$$Y|0\rangle = i|1\rangle$$
$$Y|1\rangle = -i|0\rangle$$

### Eigenvalues and Eigenstates

- Eigenvalue +1: |i⟩ = (|0⟩ + i|1⟩)/√2
- Eigenvalue -1: |−i⟩ = (|0⟩ - i|1⟩)/√2

## Geometric Interpretation

On the Bloch sphere, the Y gate is a **180° rotation around the Y-axis**.

## Common Use Cases

1. Pauli algebra and error correction
2. Spin operations in quantum systems
3. Gate decomposition building block
4. Quantum algorithm implementations

## Relations with Other Gates

- Y² = I (self-inverse)
- YZ = iX
- YX = -iZ
- Y = iXZ

## Quick Reference

| Property | Value |
|----------|-------|
| Matrix | [[0,-i],[i,0]] |
| Eigenvalues | +1, -1 |
| Eigenstates | \|i⟩, \|−i⟩ |
| Rotation Axis | Y-axis |
| Rotation Angle | 180° |
| Qiskit | `qc.y(qubit)` |

# H Gate (Hadamard)

## Intuitive Description

The Hadamard gate is arguably the most important gate in quantum computing. It creates superposition - the quintessentially quantum phenomenon where a qubit exists in multiple states simultaneously.

When applied to |0⟩, the Hadamard gate creates the equal superposition state |+⟩ = (|0⟩ + |1⟩)/√2. When applied to |1⟩, it creates |−⟩ = (|0⟩ - |1⟩)/√2.

On the Bloch sphere, the Hadamard gate represents a 180° rotation around the axis halfway between X and Z.

## Mathematical Definition

### Matrix Representation

$$H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

### Action on Basis States

$$H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}} = |+\rangle$$
$$H|1\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}} = |-\rangle$$

### Eigenvalues and Eigenstates

- Eigenvalue +1: (|0⟩ + |1⟩) (unnormalized)
- Eigenvalue -1: (|0⟩ - |1⟩) (unnormalized)

## Geometric Interpretation

On the Bloch sphere, the Hadamard gate is a **180° rotation around the (X+Z)/√2 axis**.

## Common Use Cases

1. Superposition creation for quantum algorithms
2. Basis change between computational and Hadamard basis
3. Quantum Fourier Transform building block
4. Grover's algorithm diffusion operator
5. Quantum teleportation

## Relations with Other Gates

- H² = I (self-inverse)
- HXH = Z
- HZH = X
- HYH = -Y
- H = (X + Z)/√2

## Quick Reference

| Property | Value |
|----------|-------|
| Matrix | [[1,1],[1,-1]]/√2 |
| Eigenvalues | +1, -1 |
| Rotation Axis | (X+Z)/√2 |
| Rotation Angle | 180° |
| Qiskit | `qc.h(qubit)` |

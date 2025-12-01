# T Gate (π/8 Gate, √S)

## Intuitive Description

The T gate applies a phase of π/4 (45 degrees) to the |1⟩ state. It's the square root of the S gate: T² = S. The T gate is crucial for universal quantum computation - the set {H, T, CNOT} can approximate any quantum operation.

## Mathematical Definition

### Matrix Representation

$$T = \begin{pmatrix} 1 & 0 \\ 0 & e^{i\pi/4} \end{pmatrix}$$

### Action on Basis States

$$T|0\rangle = |0\rangle$$
$$T|1\rangle = e^{i\pi/4}|1\rangle$$

## Geometric Interpretation

On the Bloch sphere, the T gate is a **45° rotation around the Z-axis**.

## Common Use Cases

1. Universal quantum computation with {H, T, CNOT}
2. Fault-tolerant quantum computing
3. Magic state distillation
4. Quantum algorithm implementations

## Relations with Other Gates

- T² = S
- T⁴ = Z
- T⁸ = I

## Quick Reference

| Property | Value |
|----------|-------|
| Matrix | [[1,0],[0,exp(iπ/4)]] |
| Rotation Axis | Z-axis |
| Rotation Angle | 45° |
| Qiskit | `qc.t(qubit)` |

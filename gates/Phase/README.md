# Phase Gate P(φ)

## Intuitive Description

The Phase gate (also called P or U1) applies a phase of φ to the |1⟩ state while leaving |0⟩ unchanged. It's a generalization of the S, T, and Z gates.

## Mathematical Definition

### Matrix Representation

$$P(\phi) = \begin{pmatrix} 1 & 0 \\ 0 & e^{i\phi} \end{pmatrix}$$

### Special Cases

- P(π/4) = T
- P(π/2) = S
- P(π) = Z

## Geometric Interpretation

The Phase gate is equivalent to Rz up to a global phase.

## Common Use Cases

1. General phase manipulation
2. Quantum Fourier Transform
3. Phase estimation algorithms
4. Controlled phase operations

## Relations with Other Gates

- P(π/4) = T
- P(π/2) = S
- P(π) = Z
- P(φ) = exp(iφ/2) Rz(φ)

## Quick Reference

| Property | Value |
|----------|-------|
| Parameters | φ (phase angle) |
| Qiskit | `qc.p(phi, qubit)` |

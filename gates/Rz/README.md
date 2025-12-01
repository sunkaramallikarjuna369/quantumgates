# Rz Gate (Z-Rotation)

## Intuitive Description

The Rz gate rotates a qubit state around the Z-axis of the Bloch sphere by a specified angle θ. It only affects the phase, not the measurement probabilities in the computational basis.

## Mathematical Definition

### Matrix Representation

$$R_z(\theta) = \begin{pmatrix} e^{-i\theta/2} & 0 \\ 0 & e^{i\theta/2} \end{pmatrix}$$

### Special Cases

- Rz(0) = I
- Rz(π/4) ∝ T (up to global phase)
- Rz(π/2) ∝ S (up to global phase)
- Rz(π) ∝ Z (up to global phase)

## Geometric Interpretation

On the Bloch sphere, Rz(θ) is a **rotation by angle θ around the Z-axis**.

## Common Use Cases

1. Phase manipulation
2. Parameterized quantum circuits
3. Variational quantum algorithms
4. Implementing S, T, Z gates

## Relations with Other Gates

- Rz(π) ∝ Z
- Rz(π/2) ∝ S
- Rz(π/4) ∝ T
- Rz(θ)Rz(φ) = Rz(θ+φ)

## Quick Reference

| Property | Value |
|----------|-------|
| Parameters | θ (rotation angle) |
| Rotation Axis | Z-axis |
| Qiskit | `qc.rz(theta, qubit)` |

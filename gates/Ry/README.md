# Ry Gate (Y-Rotation)

## Intuitive Description

The Ry gate rotates a qubit state around the Y-axis of the Bloch sphere by a specified angle θ. Unlike Rx and Rz, the Ry gate has only real matrix entries.

## Mathematical Definition

### Matrix Representation

$$R_y(\theta) = \begin{pmatrix} \cos(\theta/2) & -\sin(\theta/2) \\ \sin(\theta/2) & \cos(\theta/2) \end{pmatrix}$$

### Special Cases

- Ry(0) = I
- Ry(π) = -iY
- Ry(π/2)|0⟩ = |+⟩

## Geometric Interpretation

On the Bloch sphere, Ry(θ) is a **rotation by angle θ around the Y-axis**.

## Common Use Cases

1. State preparation (can reach any state from |0⟩ combined with Rz)
2. Variational quantum algorithms
3. Quantum machine learning
4. Creating superposition states

## Relations with Other Gates

- Ry(π) = -iY
- Ry(θ)Ry(φ) = Ry(θ+φ)
- Ry(π/2)|0⟩ = |+⟩

## Quick Reference

| Property | Value |
|----------|-------|
| Parameters | θ (rotation angle) |
| Rotation Axis | Y-axis |
| Qiskit | `qc.ry(theta, qubit)` |

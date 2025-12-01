# Rx Gate (X-Rotation)

## Intuitive Description

The Rx gate rotates a qubit state around the X-axis of the Bloch sphere by a specified angle θ. This is a parameterized gate, meaning you can choose any rotation angle.

## Mathematical Definition

### Matrix Representation

$$R_x(\theta) = \begin{pmatrix} \cos(\theta/2) & -i\sin(\theta/2) \\ -i\sin(\theta/2) & \cos(\theta/2) \end{pmatrix}$$

### Special Cases

- Rx(0) = I
- Rx(π) = -iX
- Rx(2π) = -I

## Geometric Interpretation

On the Bloch sphere, Rx(θ) is a **rotation by angle θ around the X-axis**.

## Common Use Cases

1. Parameterized quantum circuits
2. Variational quantum algorithms (VQE, QAOA)
3. State preparation
4. Quantum machine learning

## Relations with Other Gates

- Rx(π) = -iX (X gate up to global phase)
- Rx(θ)Rx(φ) = Rx(θ+φ)

## Quick Reference

| Property | Value |
|----------|-------|
| Parameters | θ (rotation angle) |
| Rotation Axis | X-axis |
| Qiskit | `qc.rx(theta, qubit)` |

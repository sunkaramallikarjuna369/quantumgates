# X Gate (Pauli-X, NOT Gate)

## Intuitive Description

The X gate is the quantum equivalent of the classical NOT gate. It flips the state of a qubit: |0⟩ becomes |1⟩ and |1⟩ becomes |0⟩. This is one of the most fundamental and frequently used quantum gates.

Think of the X gate as a "bit flip" operation. Just as a classical NOT gate inverts a bit (0→1, 1→0), the X gate inverts a qubit's computational basis state. However, unlike classical bits, qubits can be in superposition, and the X gate handles these gracefully by swapping the amplitudes of |0⟩ and |1⟩.

On the Bloch sphere, the X gate represents a 180° rotation around the X-axis, which explains why it swaps the north and south poles (|0⟩ and |1⟩).

## Mathematical Definition

### Matrix Representation

$$X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$

### Action on Basis States

$$X|0\rangle = |1\rangle$$
$$X|1\rangle = |0\rangle$$

For a general state:
$$X(\alpha|0\rangle + \beta|1\rangle) = \beta|0\rangle + \alpha|1\rangle$$

### Eigenvalues and Eigenstates

- Eigenvalue +1: |+⟩ = (|0⟩ + |1⟩)/√2
- Eigenvalue -1: |−⟩ = (|0⟩ - |1⟩)/√2

## Geometric Interpretation

On the Bloch sphere, the X gate is a **180° rotation around the X-axis**.

- |0⟩ (north pole) → |1⟩ (south pole)
- |1⟩ (south pole) → |0⟩ (north pole)
- |+⟩ (positive X-axis) → |+⟩ (stays fixed, eigenstate)
- |−⟩ (negative X-axis) → -|−⟩ (stays fixed up to phase)
- |i⟩ (positive Y-axis) → |−i⟩ (negative Y-axis)

## Common Use Cases

1. **State preparation**: Flip |0⟩ to |1⟩ to prepare specific initial states
2. **NOT operation**: Classical-like bit flip in quantum circuits
3. **Controlled operations**: As the target of CNOT gates for entanglement
4. **Error correction**: Bit-flip error correction codes
5. **Grover's algorithm**: Part of the oracle and diffusion operators

## Relations with Other Gates

- X² = I (self-inverse)
- XY = iZ
- XZ = -iY
- HXH = Z (Hadamard conjugation)
- X anticommutes with Z: XZ = -ZX

## Quick Reference

| Property | Value |
|----------|-------|
| Matrix | [[0,1],[1,0]] |
| Eigenvalues | +1, -1 |
| Eigenstates | \|+⟩, \|−⟩ |
| Rotation Axis | X-axis |
| Rotation Angle | 180° (π radians) |
| Hermitian | Yes |
| Unitary | Yes |
| Self-Inverse | Yes |
| Qiskit | `qc.x(qubit)` |

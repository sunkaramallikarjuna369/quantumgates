# Identity Gate (I)

## Intuitive Description

The Identity gate is the simplest possible quantum gate - it does absolutely nothing to the qubit state. While this might seem useless at first, the Identity gate serves several important purposes in quantum computing. Think of it as a "wait" or "do nothing" instruction.

When you apply the Identity gate to any quantum state, the state remains completely unchanged. If your qubit is in state |0⟩, it stays |0⟩. If it's in a superposition like (|0⟩ + |1⟩)/√2, it stays exactly that way. The Identity gate preserves both the amplitudes and phases of all components of the quantum state.

The Identity gate is particularly useful for padding circuits to ensure all qubits have the same depth, for theoretical analysis where you need a "trivial" operation, and as a building block in understanding more complex gates.

## Mathematical Definition

### Matrix Representation

$$I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$$

This is the 2×2 identity matrix, the multiplicative identity for matrix operations.

### Action on Basis States

$$I|0\rangle = |0\rangle$$
$$I|1\rangle = |1\rangle$$

For a general state:
$$I(\alpha|0\rangle + \beta|1\rangle) = \alpha|0\rangle + \beta|1\rangle$$

### Eigenvalues and Eigenstates

The Identity gate has a single eigenvalue λ = 1 with multiplicity 2. Every state is an eigenstate of the Identity gate:

- Eigenvalue: λ = 1
- Eigenstates: All states |ψ⟩ (the entire Hilbert space)

## Geometric Interpretation

On the Bloch sphere, the Identity gate corresponds to **no rotation at all** - a rotation by 0° around any axis (or equivalently, a rotation by 360° around any axis). The Bloch vector remains exactly where it started.

This can also be thought of as:
- Rotation by 0° around the X-axis
- Rotation by 0° around the Y-axis  
- Rotation by 0° around the Z-axis

## Common Use Cases

1. **Circuit Padding**: When different qubits in a circuit have different numbers of gates, Identity gates can be added to ensure uniform circuit depth for timing purposes.

2. **Theoretical Analysis**: The Identity serves as the "zero element" when analyzing gate sequences and proving identities.

3. **Error Analysis**: In noise models, the ideal operation is often compared against the Identity to measure how much a gate deviates from doing nothing.

4. **Controlled Operations**: In controlled gates, the Identity is implicitly applied to the target qubit when the control qubit is |0⟩.

5. **Gate Decomposition**: Understanding that I = X² = Y² = Z² = H² helps in gate synthesis.

## Relations with Other Gates

The Identity gate has many important relationships with other gates:

### Self-Inverse Properties
- $X^2 = I$ (X gate applied twice equals Identity)
- $Y^2 = I$
- $Z^2 = I$
- $H^2 = I$
- $I^n = I$ for any positive integer n

### Commutation
The Identity gate commutes with every other gate:
$$[I, U] = IU - UI = U - U = 0$$

for any unitary U.

### Decomposition
$$I = e^{i\pi}(-I) = e^{i\theta}R_z(-\theta)R_z(\theta)$$

The Identity can be written as a product of any gate with its inverse.

## Quick Reference

| Property | Value |
|----------|-------|
| Matrix | [[1,0],[0,1]] |
| Eigenvalues | 1 (multiplicity 2) |
| Eigenstates | All states |
| Rotation Axis | Any (or none) |
| Rotation Angle | 0° |
| Hermitian | Yes |
| Unitary | Yes |
| Self-Inverse | Yes |
| Qiskit | `qc.id(qubit)` or `qc.i(qubit)` |

## Circuit Symbol

```
     ┌───┐
q_0: ┤ I ├
     └───┘
```

Note: In many circuit diagrams, the Identity gate is simply omitted since it has no effect.

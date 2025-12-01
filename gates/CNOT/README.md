# CNOT Gate (Controlled-NOT, CX)

## Intuitive Description

The CNOT gate is the most important two-qubit gate. It flips the target qubit if and only if the control qubit is |1⟩. This gate creates entanglement - the quintessential quantum phenomenon!

The CNOT gate implements the classical XOR operation reversibly and is fundamental to quantum error correction and most quantum algorithms.

## Mathematical Definition

### Matrix Representation

$$CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}$$

### Truth Table

| Control | Target | Output Control | Output Target |
|---------|--------|----------------|---------------|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 0 |

## Common Use Cases

1. Creating entanglement (Bell states)
2. Quantum error correction
3. Quantum teleportation
4. Implementing XOR operation
5. Universal quantum computation with {H, T, CNOT}

## Relations with Other Gates

- CNOT² = I (self-inverse)
- (H⊗H) CNOT (H⊗H) = CNOT with swapped control/target
- (I⊗H) CNOT (I⊗H) = CZ

## Quick Reference

| Property | Value |
|----------|-------|
| Qubits | 2 (control + target) |
| Self-Inverse | Yes |
| Creates Entanglement | Yes |
| Qiskit | `qc.cx(control, target)` |

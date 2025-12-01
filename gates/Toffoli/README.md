# Toffoli Gate (CCX, CCNOT)

## Intuitive Description

The Toffoli gate is a three-qubit gate that flips the target qubit only if BOTH control qubits are |1⟩. It's universal for classical reversible computation and can implement any classical logic gate.

## Mathematical Definition

### Truth Table

| c1 | c2 | t | c1' | c2' | t' |
|----|----|----|-----|-----|----|
| 0 | 0 | x | 0 | 0 | x |
| 0 | 1 | x | 0 | 1 | x |
| 1 | 0 | x | 1 | 0 | x |
| 1 | 1 | x | 1 | 1 | NOT x |

## Common Use Cases

1. Implementing AND gate (with target starting at |0⟩)
2. Implementing NAND gate (with target starting at |1⟩)
3. Classical reversible computation
4. Quantum arithmetic circuits
5. Quantum error correction

## Relations with Other Gates

- Toffoli² = I (self-inverse)
- Can be decomposed into ~6 CNOTs and single-qubit gates

## Quick Reference

| Property | Value |
|----------|-------|
| Qubits | 3 (2 controls + 1 target) |
| Self-Inverse | Yes |
| Universal for Classical | Yes |
| Qiskit | `qc.ccx(c1, c2, target)` |

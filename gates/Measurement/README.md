# Quantum Measurement

## Intuitive Description

Measurement collapses a quantum superposition into a classical state. This is how we extract information from quantum systems. Measurement is probabilistic - the outcome is random but follows the Born rule.

## Key Concepts

### Born Rule

The probability of measuring outcome |x⟩ from state |ψ⟩ is:
$$P(x) = |\langle x|\psi\rangle|^2$$

### Measurement Collapse

After measurement, the state collapses to the measured outcome. If we measure |0⟩, the state becomes |0⟩.

### Measurement Bases

We can measure in different bases by applying gates before measurement:
- Computational basis: Direct measurement
- X basis (Hadamard): Apply H then measure
- Y basis: Apply S† then H then measure

## Common Use Cases

1. Extracting classical information from quantum states
2. Quantum algorithm output
3. Quantum error correction syndrome measurement
4. Quantum state tomography

## Important Properties

- Measurement is irreversible
- Measurement disturbs the quantum state
- Multiple measurements of the same state give the same result
- Entangled qubits show correlated measurement outcomes

## Quick Reference

| Property | Value |
|----------|-------|
| Qiskit | `qc.measure(qubit, classical_bit)` |
| Measure All | `qc.measure_all()` |

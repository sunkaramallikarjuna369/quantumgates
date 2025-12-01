# Composite Gates

## Overview

This section demonstrates how to combine basic quantum gates to create useful quantum circuits and implement quantum algorithms.

## Topics Covered

### 1. Bell State Preparation
Creating maximally entangled two-qubit states using H and CNOT gates.

### 2. GHZ State
Three-qubit entangled state: (|000⟩ + |111⟩)/√2

### 3. Quantum Teleportation
Transferring quantum information using entanglement and classical communication.

### 4. Superdense Coding
Sending two classical bits using one qubit and shared entanglement.

### 5. Quantum Fourier Transform
The quantum version of the discrete Fourier transform, essential for many quantum algorithms.

### 6. Grover's Diffusion Operator
The amplitude amplification component of Grover's search algorithm.

## Key Circuits

### Bell State Circuit
```
     ┌───┐     
q_0: ┤ H ├──■──
     └───┘┌─┴─┐
q_1: ─────┤ X ├
          └───┘
```

### GHZ State Circuit
```
     ┌───┐          
q_0: ┤ H ├──■────■──
     └───┘┌─┴─┐  │  
q_1: ─────┤ X ├──┼──
          └───┘┌─┴─┐
q_2: ──────────┤ X ├
               └───┘
```

## Learning Path

1. Start with Bell states to understand entanglement
2. Extend to GHZ states for multi-qubit entanglement
3. Study teleportation to see entanglement as a resource
4. Learn QFT for understanding quantum algorithms
5. Master Grover's algorithm components

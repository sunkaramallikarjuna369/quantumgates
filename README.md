# Quantum Gates 360° - Visual, Animated, and Hands-On Learning

Welcome to **Quantum Gates 360°**, a comprehensive repository designed to teach all fundamental and commonly used quantum gates through visual, interactive, and practice-focused learning. Whether you're a developer with a strong background in Python, machine learning, and linear algebra, or someone building their quantum computing intuition from scratch, this repository will guide you from basic concepts to advanced understanding.

## What You'll Learn

This repository covers quantum gates through five key dimensions:

1. **Intuition** - What each gate "does" conceptually
2. **Mathematics** - Matrix representations, eigenstates, and eigenvalues
3. **Geometry** - Bloch sphere visualizations and rotations
4. **Applications** - Where and why gates are used in real algorithms
5. **Practice** - Exercises to reinforce and test understanding

## Gates Covered

### Single-Qubit Pauli and Hadamard Gates
| Gate | Description | Folder |
|------|-------------|--------|
| **X (NOT)** | Bit-flip gate, 180° rotation around X-axis | `/gates/X` |
| **Y** | Bit and phase flip, 180° rotation around Y-axis | `/gates/Y` |
| **Z** | Phase-flip gate, 180° rotation around Z-axis | `/gates/Z` |
| **H (Hadamard)** | Creates superposition, rotation around X+Z axis | `/gates/H` |

### Phase and Rotation Gates
| Gate | Description | Folder |
|------|-------------|--------|
| **S** | π/2 phase gate (√Z) | `/gates/S` |
| **T** | π/4 phase gate (√S) | `/gates/T` |
| **Phase (P/R(φ))** | General phase rotation by angle φ | `/gates/Phase` |
| **Rx(θ)** | Rotation around X-axis by angle θ | `/gates/Rx` |
| **Ry(θ)** | Rotation around Y-axis by angle θ | `/gates/Ry` |
| **Rz(θ)** | Rotation around Z-axis by angle θ | `/gates/Rz` |

### Multi-Qubit and Controlled Gates
| Gate | Description | Folder |
|------|-------------|--------|
| **CNOT (CX)** | Controlled-NOT, fundamental entangling gate | `/gates/CNOT` |
| **CZ** | Controlled-Z, symmetric entangling gate | `/gates/CZ` |
| **SWAP** | Exchanges two qubit states | `/gates/SWAP` |
| **Toffoli (CCX)** | Controlled-controlled-NOT, universal for classical computation | `/gates/Toffoli` |

### Miscellaneous
| Gate | Description | Folder |
|------|-------------|--------|
| **Identity (I)** | Does nothing, useful for timing and padding | `/gates/Identity` |
| **Measurement** | Collapses superposition to classical bits | `/gates/Measurement` |
| **Composite Gates** | Examples combining gates (teleportation, etc.) | `/gates/CompositeGates` |

## Recommended Study Order

### Beginner Path (Start Here)
1. **Identity** - Understand the trivial case first
2. **X Gate** - The quantum NOT gate, simplest non-trivial operation
3. **Z Gate** - Introduction to phase
4. **H Gate** - The gateway to superposition
5. **Measurement** - How to extract classical information

### Intermediate Path
6. **Y Gate** - Combining bit and phase flips
7. **S Gate** - Fractional phase rotations
8. **T Gate** - The key to universal quantum computation
9. **CNOT** - Your first entangling gate
10. **CZ** - Alternative entangling gate

### Advanced Path
11. **Rx, Ry, Rz** - Continuous rotations and parameterized circuits
12. **Phase Gate** - General phase rotations
13. **SWAP** - State exchange operations
14. **Toffoli** - Multi-controlled operations
15. **Composite Gates** - Putting it all together

## Repository Structure

```
/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── common/
│   ├── utils.py             # Shared helpers for plotting and visualization
│   └── style_guide.md       # How each gate folder is structured
└── gates/
    ├── X/
    │   ├── README.md        # Gate explanation and theory
    │   ├── x_intro.ipynb    # Step-by-step introduction
    │   ├── x_visualization.ipynb  # Bloch sphere animations
    │   └── x_exercises.ipynb      # Practice problems
    ├── Y/
    ├── Z/
    ├── H/
    ├── S/
    ├── T/
    ├── Rx/
    ├── Ry/
    ├── Rz/
    ├── Phase/
    ├── CNOT/
    ├── CZ/
    ├── SWAP/
    ├── Toffoli/
    ├── Identity/
    ├── Measurement/
    └── CompositeGates/
```

## Setup Instructions

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- Jupyter Notebook or JupyterLab

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/sunkaramallikarjuna369/quantumgates.git
cd quantumgates
```

2. **Create a virtual environment (recommended)**
```bash
python -m venv quantum_env
source quantum_env/bin/activate  # On Windows: quantum_env\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Launch Jupyter**
```bash
jupyter lab
# or
jupyter notebook
```

### Verify Installation
```python
import qiskit
from qiskit.visualization import plot_bloch_multivector
import matplotlib.pyplot as plt
import numpy as np

print(f"Qiskit version: {qiskit.__version__}")
print("Setup successful!")
```

## How to Use This Repository

### For Each Gate

1. **Start with the README.md** in the gate's folder to understand the theory
2. **Work through `<gate>_intro.ipynb`** to see the gate in action with code
3. **Explore `<gate>_visualization.ipynb`** to build geometric intuition
4. **Complete `<gate>_exercises.ipynb`** to test your understanding
5. **Check solutions only after attempting** the exercises yourself

### Tips for Effective Learning

- **Run every cell** - Don't just read, execute the code and observe
- **Modify parameters** - Change angles, input states, and see what happens
- **Predict before running** - Before executing a cell, predict the output
- **Take notes** - Write down insights and questions as you go
- **Connect concepts** - Look for relationships between different gates

### Interactive Features

Many notebooks include:
- **Bloch sphere animations** showing state evolution
- **Interactive sliders** for rotation angles
- **Circuit diagrams** with step-by-step execution
- **Comparison visualizations** between related gates

## Mathematical Prerequisites

This repository assumes familiarity with:

- **Complex numbers**: i² = -1, Euler's formula e^(iθ) = cos(θ) + i·sin(θ)
- **Linear algebra**: Vectors, matrices, matrix multiplication, eigenvalues/eigenvectors
- **Dirac notation**: |0⟩, |1⟩, ⟨ψ|φ⟩, |ψ⟩⟨φ|

If you need a refresher, we recommend:
- [Qiskit Textbook - Linear Algebra](https://qiskit.org/textbook/ch-appendix/linear_algebra.html)
- [3Blue1Brown - Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)

## Key Concepts Reference

### The Qubit
A qubit state is represented as: |ψ⟩ = α|0⟩ + β|1⟩

Where α and β are complex numbers satisfying |α|² + |β|² = 1.

### The Bloch Sphere
Any single-qubit pure state can be visualized as a point on the Bloch sphere:
- |0⟩ is at the north pole
- |1⟩ is at the south pole
- |+⟩ = (|0⟩ + |1⟩)/√2 is on the positive X-axis
- |−⟩ = (|0⟩ − |1⟩)/√2 is on the negative X-axis
- |i⟩ = (|0⟩ + i|1⟩)/√2 is on the positive Y-axis
- |−i⟩ = (|0⟩ − i|1⟩)/√2 is on the negative Y-axis

### Quantum Gates as Rotations
Single-qubit gates correspond to rotations on the Bloch sphere:
- **X, Y, Z**: 180° rotations around respective axes
- **H**: 180° rotation around the X+Z axis (diagonal)
- **S, T**: 90° and 45° rotations around Z-axis
- **Rx(θ), Ry(θ), Rz(θ)**: θ rotations around respective axes

## Contributing

Contributions are welcome! Please see our style guide in `/common/style_guide.md` for how to structure new gate folders.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Built with [Qiskit](https://qiskit.org/) by IBM
- Visualization inspired by the Qiskit Textbook
- Animations powered by Matplotlib and Plotly

---

**Happy Learning!** Start your quantum journey with the [Identity Gate](/gates/Identity/README.md) or jump straight to the [X Gate](/gates/X/README.md) if you're ready for action.

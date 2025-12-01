# Style Guide for Gate Folders

This document describes the consistent structure and style that each gate folder should follow in the Quantum Gates 360° repository.

## Folder Structure

Each gate folder (e.g., `/gates/X`) must contain:

```
/gates/<GateName>/
├── README.md              # Theory and explanation
├── <gate>_intro.ipynb     # Step-by-step introduction
├── <gate>_visualization.ipynb  # Bloch sphere and circuit visualizations
└── <gate>_exercises.ipynb      # Practice problems with solutions
```

## README.md Structure

Each gate's README.md should follow this template:

```markdown
# <Gate Name> Gate

## Intuitive Description
[2-3 paragraphs explaining what the gate does conceptually, without heavy math]

## Mathematical Definition

### Matrix Representation
[The unitary matrix in standard form]

### Action on Basis States
[Show how the gate transforms |0⟩, |1⟩, and general states]

### Eigenvalues and Eigenstates
[List eigenvalues and corresponding eigenstates]

## Geometric Interpretation
[Describe the rotation on the Bloch sphere - axis and angle]

## Common Use Cases
[List 3-5 common applications in quantum algorithms]

## Relations with Other Gates
[Important identities and relationships, e.g., HXH = Z]

## Quick Reference
[Summary table with key properties]
```

## Notebook Structure

### `<gate>_intro.ipynb`

1. **Introduction cell** (Markdown)
   - Brief overview of what will be covered
   - Prerequisites reminder

2. **Import cell** (Code)
   ```python
   import sys
   sys.path.append('../..')
   from common.utils import *
   ```

3. **Definition section**
   - Matrix definition with LaTeX
   - Code to create the gate

4. **Action on states section**
   - Apply to |0⟩, |1⟩
   - Apply to superposition states
   - Show Dirac notation

5. **Simple circuits section**
   - Gate alone
   - Combined with Identity
   - Combined with other single-qubit gates

6. **Conceptual questions** (Markdown cells with hidden answers)

### `<gate>_visualization.ipynb`

1. **Setup cell** with imports and helper functions

2. **Static visualizations**
   - Before/after Bloch sphere states
   - Circuit diagrams

3. **Animated visualizations**
   - For rotation gates: smooth rotation animation
   - For discrete gates: transition animation
   - Use `matplotlib.animation` or Plotly

4. **Interactive elements** (where applicable)
   - Sliders for angle parameters
   - Dropdown for input state selection

5. **Comparison visualizations**
   - Compare with related gates
   - Show multiple states simultaneously

### `<gate>_exercises.ipynb`

1. **Conceptual questions** (5-7 questions)
   - Multiple choice
   - Short answer
   - "Predict the output" style

2. **Coding exercises** (3-5 exercises)
   - Implement circuits
   - Verify identities
   - Compare simulation results

3. **Challenge problems** (1-2 advanced problems)
   - Proofs
   - Decompositions
   - Algorithm implementations

4. **Solutions section**
   - Use collapsible cells or separate section
   - Include explanations, not just answers

## Code Style

### Imports
```python
# Standard imports at the top of every notebook
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
from IPython.display import HTML, display

# Qiskit imports
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Statevector, Operator

# Local imports
import sys
sys.path.append('../..')
from common.utils import *
```

### Naming Conventions
- Use lowercase with underscores for variables: `initial_state`, `final_state`
- Use descriptive names: `bloch_animation` not `ba`
- Prefix helper functions with underscore: `_create_rotation_frames`

### Comments
- Add comments for non-obvious operations
- Use docstrings for functions
- Explain quantum concepts in markdown cells, not code comments

### Visualization Standards
- Use consistent color scheme (defined in utils.py)
- Always label axes and add titles
- Use `figsize=(8, 6)` for standard plots
- Use `figsize=(10, 8)` for Bloch sphere plots

## Markdown Style

### LaTeX
- Use `$...$` for inline math
- Use `$$...$$` for display math
- Common symbols:
  - Kets: `|0\rangle`, `|1\rangle`, `|\psi\rangle`
  - Bras: `\langle 0|`, `\langle 1|`
  - Tensor product: `\otimes`
  - Square root: `\sqrt{2}`

### Headers
- Use `#` for notebook title (once per notebook)
- Use `##` for major sections
- Use `###` for subsections
- Use `####` sparingly for minor divisions

### Emphasis
- Use **bold** for key terms on first introduction
- Use *italics* for emphasis
- Use `code` for gate names, variable names, and code references

## Animation Requirements

### Single-Qubit Gates
- Show Bloch vector rotating smoothly
- Annotate rotation axis
- Display angle information
- Use 30-60 frames for smooth animation
- Include play/pause controls where possible

### Multi-Qubit Gates
- Show circuit execution step-by-step
- Highlight active qubits
- Display state vector amplitudes
- For entangling gates, show correlation

### Technical Specifications
- Frame rate: 30 fps recommended
- Duration: 2-5 seconds for simple animations
- Format: HTML5 video or GIF for compatibility
- Always provide static fallback

## Exercise Guidelines

### Difficulty Levels
- **Easy**: Direct application of concepts
- **Medium**: Requires combining multiple concepts
- **Hard**: Requires insight or extended reasoning

### Solution Format
```python
# Solution cell - hidden by default
# ================================
# [Solution code here]
# 
# Explanation:
# [Why this solution works]
```

### Grading Rubric (for self-assessment)
- Provide expected outputs
- Include common mistakes to avoid
- Offer partial credit guidance

## Quality Checklist

Before submitting a gate folder, verify:

- [ ] All notebooks run end-to-end without errors
- [ ] README.md follows the template completely
- [ ] All visualizations are labeled and clear
- [ ] Animations are smooth and informative
- [ ] Exercises have solutions provided
- [ ] Code follows style guidelines
- [ ] LaTeX renders correctly
- [ ] Links to other gates work
- [ ] No hardcoded paths (use relative imports)

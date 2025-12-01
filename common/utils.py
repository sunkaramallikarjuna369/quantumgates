"""
Quantum Gates 360° - Common Utilities
=====================================

This module provides shared helper functions for:
- Bloch sphere visualization and animation
- Circuit drawing and display
- State vector manipulation
- Educational plotting utilities
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.patches import FancyArrowPatch
from mpl_toolkits.mplot3d import proj3d
from mpl_toolkits.mplot3d import Axes3D
from IPython.display import HTML, display
import warnings

# Qiskit imports
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Statevector, Operator

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

# =============================================================================
# Color Scheme
# =============================================================================

COLORS = {
    'primary': '#1f77b4',      # Blue - main state vector
    'secondary': '#ff7f0e',    # Orange - secondary states
    'accent': '#2ca02c',       # Green - highlights
    'axis_x': '#d62728',       # Red - X axis
    'axis_y': '#9467bd',       # Purple - Y axis  
    'axis_z': '#8c564b',       # Brown - Z axis
    'grid': '#cccccc',         # Light gray - grid lines
    'background': '#ffffff',   # White - background
    'text': '#333333',         # Dark gray - text
    'initial': '#1f77b4',      # Blue - initial state
    'final': '#d62728',        # Red - final state
    'intermediate': '#ff7f0e', # Orange - intermediate states
}

# =============================================================================
# Quantum State Helpers
# =============================================================================

# Standard basis states
ket_0 = np.array([1, 0], dtype=complex)
ket_1 = np.array([0, 1], dtype=complex)
ket_plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
ket_minus = np.array([1, -1], dtype=complex) / np.sqrt(2)
ket_i_plus = np.array([1, 1j], dtype=complex) / np.sqrt(2)
ket_i_minus = np.array([1, -1j], dtype=complex) / np.sqrt(2)

# Two-qubit basis states
ket_00 = np.array([1, 0, 0, 0], dtype=complex)
ket_01 = np.array([0, 1, 0, 0], dtype=complex)
ket_10 = np.array([0, 0, 1, 0], dtype=complex)
ket_11 = np.array([0, 0, 0, 1], dtype=complex)

# Bell states
bell_phi_plus = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)   # (|00⟩ + |11⟩)/√2
bell_phi_minus = np.array([1, 0, 0, -1], dtype=complex) / np.sqrt(2)  # (|00⟩ - |11⟩)/√2
bell_psi_plus = np.array([0, 1, 1, 0], dtype=complex) / np.sqrt(2)   # (|01⟩ + |10⟩)/√2
bell_psi_minus = np.array([0, 1, -1, 0], dtype=complex) / np.sqrt(2)  # (|01⟩ - |10⟩)/√2

# Standard gate matrices
I_gate = np.array([[1, 0], [0, 1]], dtype=complex)
X_gate = np.array([[0, 1], [1, 0]], dtype=complex)
Y_gate = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z_gate = np.array([[1, 0], [0, -1]], dtype=complex)
H_gate = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
S_gate = np.array([[1, 0], [0, 1j]], dtype=complex)
T_gate = np.array([[1, 0], [0, np.exp(1j * np.pi / 4)]], dtype=complex)

def Rx_gate(theta):
    """Rotation around X-axis by angle theta."""
    return np.array([
        [np.cos(theta/2), -1j*np.sin(theta/2)],
        [-1j*np.sin(theta/2), np.cos(theta/2)]
    ], dtype=complex)

def Ry_gate(theta):
    """Rotation around Y-axis by angle theta."""
    return np.array([
        [np.cos(theta/2), -np.sin(theta/2)],
        [np.sin(theta/2), np.cos(theta/2)]
    ], dtype=complex)

def Rz_gate(theta):
    """Rotation around Z-axis by angle theta."""
    return np.array([
        [np.exp(-1j*theta/2), 0],
        [0, np.exp(1j*theta/2)]
    ], dtype=complex)

def Phase_gate(phi):
    """General phase gate P(φ)."""
    return np.array([
        [1, 0],
        [0, np.exp(1j*phi)]
    ], dtype=complex)

# Two-qubit gates
CNOT_gate = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0]
], dtype=complex)

CZ_gate = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, -1]
], dtype=complex)

SWAP_gate = np.array([
    [1, 0, 0, 0],
    [0, 0, 1, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1]
], dtype=complex)

# Three-qubit gates
Toffoli_gate = np.array([
    [1, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 1, 0]
], dtype=complex)


def apply_gate(gate, state):
    """Apply a gate matrix to a state vector."""
    return gate @ state


def state_to_string(state, precision=3):
    """Convert a state vector to a readable string in Dirac notation."""
    n_qubits = int(np.log2(len(state)))
    terms = []
    
    for i, amp in enumerate(state):
        if np.abs(amp) > 1e-10:
            # Format the amplitude
            if np.abs(amp.imag) < 1e-10:
                amp_str = f"{amp.real:.{precision}f}"
            elif np.abs(amp.real) < 1e-10:
                amp_str = f"{amp.imag:.{precision}f}i"
            else:
                amp_str = f"({amp.real:.{precision}f}{amp.imag:+.{precision}f}i)"
            
            # Format the basis state
            basis = format(i, f'0{n_qubits}b')
            terms.append(f"{amp_str}|{basis}⟩")
    
    return " + ".join(terms) if terms else "0"


# =============================================================================
# Bloch Sphere Utilities
# =============================================================================

def state_to_bloch(state):
    """
    Convert a single-qubit state vector to Bloch sphere coordinates.
    
    Parameters:
    -----------
    state : array-like
        A 2-element complex array representing the qubit state [α, β]
        
    Returns:
    --------
    tuple : (x, y, z) coordinates on the Bloch sphere
    """
    state = np.array(state, dtype=complex)
    state = state / np.linalg.norm(state)  # Normalize
    
    alpha, beta = state[0], state[1]
    
    # Calculate Bloch coordinates
    x = 2 * np.real(np.conj(alpha) * beta)
    y = 2 * np.imag(np.conj(alpha) * beta)
    z = np.abs(alpha)**2 - np.abs(beta)**2
    
    return x, y, z


def bloch_to_state(x, y, z):
    """
    Convert Bloch sphere coordinates to a state vector.
    
    Parameters:
    -----------
    x, y, z : float
        Coordinates on the Bloch sphere
        
    Returns:
    --------
    array : 2-element complex array representing the qubit state
    """
    # Calculate spherical coordinates
    r = np.sqrt(x**2 + y**2 + z**2)
    if r < 1e-10:
        return np.array([1, 0], dtype=complex)
    
    theta = np.arccos(z / r)
    phi = np.arctan2(y, x)
    
    # Convert to state vector
    alpha = np.cos(theta / 2)
    beta = np.exp(1j * phi) * np.sin(theta / 2)
    
    return np.array([alpha, beta], dtype=complex)


class Arrow3D(FancyArrowPatch):
    """3D arrow for matplotlib plots."""
    
    def __init__(self, xs, ys, zs, *args, **kwargs):
        FancyArrowPatch.__init__(self, (0, 0), (0, 0), *args, **kwargs)
        self._verts3d = xs, ys, zs

    def do_3d_projection(self, renderer=None):
        xs3d, ys3d, zs3d = self._verts3d
        xs, ys, zs = proj3d.proj_transform(xs3d, ys3d, zs3d, self.axes.M)
        self.set_positions((xs[0], ys[0]), (xs[1], ys[1]))
        return np.min(zs)


def draw_bloch_sphere(ax, show_axes=True, show_labels=True):
    """
    Draw an empty Bloch sphere on the given 3D axes.
    
    Parameters:
    -----------
    ax : matplotlib 3D axes
        The axes to draw on
    show_axes : bool
        Whether to show X, Y, Z axes
    show_labels : bool
        Whether to show axis labels and state labels
    """
    # Draw sphere wireframe
    u = np.linspace(0, 2 * np.pi, 50)
    v = np.linspace(0, np.pi, 30)
    x = np.outer(np.cos(u), np.sin(v))
    y = np.outer(np.sin(u), np.sin(v))
    z = np.outer(np.ones(np.size(u)), np.cos(v))
    ax.plot_wireframe(x, y, z, color=COLORS['grid'], alpha=0.1, linewidth=0.5)
    
    # Draw equator and meridians
    theta = np.linspace(0, 2 * np.pi, 100)
    ax.plot(np.cos(theta), np.sin(theta), np.zeros_like(theta), 
            color=COLORS['grid'], alpha=0.3, linewidth=1)
    ax.plot(np.cos(theta), np.zeros_like(theta), np.sin(theta), 
            color=COLORS['grid'], alpha=0.3, linewidth=1)
    ax.plot(np.zeros_like(theta), np.cos(theta), np.sin(theta), 
            color=COLORS['grid'], alpha=0.3, linewidth=1)
    
    if show_axes:
        # Draw axes
        axis_length = 1.3
        ax.plot([-axis_length, axis_length], [0, 0], [0, 0], 
                color=COLORS['axis_x'], alpha=0.5, linewidth=1)
        ax.plot([0, 0], [-axis_length, axis_length], [0, 0], 
                color=COLORS['axis_y'], alpha=0.5, linewidth=1)
        ax.plot([0, 0], [0, 0], [-axis_length, axis_length], 
                color=COLORS['axis_z'], alpha=0.5, linewidth=1)
    
    if show_labels:
        # Add axis labels
        ax.text(1.5, 0, 0, 'X', fontsize=12, color=COLORS['axis_x'])
        ax.text(0, 1.5, 0, 'Y', fontsize=12, color=COLORS['axis_y'])
        ax.text(0, 0, 1.5, 'Z', fontsize=12, color=COLORS['axis_z'])
        
        # Add state labels
        ax.text(0, 0, 1.2, '|0⟩', fontsize=10, ha='center')
        ax.text(0, 0, -1.2, '|1⟩', fontsize=10, ha='center')
        ax.text(1.2, 0, 0, '|+⟩', fontsize=10, ha='center')
        ax.text(-1.2, 0, 0, '|−⟩', fontsize=10, ha='center')
        ax.text(0, 1.2, 0, '|i⟩', fontsize=10, ha='center')
        ax.text(0, -1.2, 0, '|−i⟩', fontsize=10, ha='center')
    
    # Set axis properties
    ax.set_xlim([-1.5, 1.5])
    ax.set_ylim([-1.5, 1.5])
    ax.set_zlim([-1.5, 1.5])
    ax.set_box_aspect([1, 1, 1])
    ax.axis('off')


def draw_state_vector(ax, state, color=None, label=None, alpha=1.0):
    """
    Draw a state vector on the Bloch sphere.
    
    Parameters:
    -----------
    ax : matplotlib 3D axes
        The axes to draw on
    state : array-like
        The quantum state vector
    color : str
        Color for the vector
    label : str
        Label for the vector
    alpha : float
        Transparency
    """
    if color is None:
        color = COLORS['primary']
    
    x, y, z = state_to_bloch(state)
    
    # Draw the vector as an arrow
    arrow = Arrow3D([0, x], [0, y], [0, z],
                    mutation_scale=15, lw=2, arrowstyle='-|>',
                    color=color, alpha=alpha)
    ax.add_artist(arrow)
    
    # Draw a point at the tip
    ax.scatter([x], [y], [z], color=color, s=50, alpha=alpha)
    
    if label:
        ax.text(x*1.1, y*1.1, z*1.1, label, fontsize=10, color=color)


def plot_bloch_states(states, labels=None, colors=None, title="Bloch Sphere"):
    """
    Plot multiple states on a single Bloch sphere.
    
    Parameters:
    -----------
    states : list of array-like
        List of quantum state vectors
    labels : list of str
        Labels for each state
    colors : list of str
        Colors for each state
    title : str
        Plot title
        
    Returns:
    --------
    fig, ax : matplotlib figure and axes
    """
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    draw_bloch_sphere(ax)
    
    if colors is None:
        colors = [COLORS['primary'], COLORS['secondary'], COLORS['accent'], 
                  COLORS['axis_x'], COLORS['axis_y']]
    
    for i, state in enumerate(states):
        color = colors[i % len(colors)]
        label = labels[i] if labels and i < len(labels) else None
        draw_state_vector(ax, state, color=color, label=label)
    
    ax.set_title(title, fontsize=14, pad=20)
    plt.tight_layout()
    
    return fig, ax


def plot_before_after(initial_state, final_state, gate_name="Gate"):
    """
    Plot initial and final states on the Bloch sphere.
    
    Parameters:
    -----------
    initial_state : array-like
        Initial quantum state
    final_state : array-like
        Final quantum state after gate application
    gate_name : str
        Name of the gate for the title
        
    Returns:
    --------
    fig, ax : matplotlib figure and axes
    """
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    draw_bloch_sphere(ax)
    draw_state_vector(ax, initial_state, color=COLORS['initial'], label='Initial')
    draw_state_vector(ax, final_state, color=COLORS['final'], label='Final')
    
    ax.set_title(f'{gate_name} Gate: Before and After', fontsize=14, pad=20)
    plt.tight_layout()
    
    return fig, ax


# =============================================================================
# Animation Utilities
# =============================================================================

def create_rotation_animation(initial_state, axis, angle, n_frames=60, 
                              interval=50, title="Rotation Animation"):
    """
    Create an animation of a state rotating around an axis on the Bloch sphere.
    
    Parameters:
    -----------
    initial_state : array-like
        Initial quantum state
    axis : str
        Rotation axis: 'x', 'y', or 'z'
    angle : float
        Total rotation angle in radians
    n_frames : int
        Number of animation frames
    interval : int
        Milliseconds between frames
    title : str
        Animation title
        
    Returns:
    --------
    HTML : IPython HTML object containing the animation
    """
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Generate rotation matrices for each frame
    angles = np.linspace(0, angle, n_frames)
    
    if axis.lower() == 'x':
        rotation_func = Rx_gate
        axis_vector = [1, 0, 0]
        axis_color = COLORS['axis_x']
    elif axis.lower() == 'y':
        rotation_func = Ry_gate
        axis_vector = [0, 1, 0]
        axis_color = COLORS['axis_y']
    else:  # z
        rotation_func = Rz_gate
        axis_vector = [0, 0, 1]
        axis_color = COLORS['axis_z']
    
    # Pre-compute all states
    states = [apply_gate(rotation_func(a), initial_state) for a in angles]
    coords = [state_to_bloch(s) for s in states]
    
    def init():
        ax.clear()
        draw_bloch_sphere(ax)
        return []
    
    def animate(frame):
        ax.clear()
        draw_bloch_sphere(ax)
        
        # Draw rotation axis
        ax.plot([0, axis_vector[0]*1.3], [0, axis_vector[1]*1.3], 
                [0, axis_vector[2]*1.3], color=axis_color, linewidth=2, 
                linestyle='--', alpha=0.7, label=f'{axis.upper()}-axis')
        
        # Draw trajectory
        if frame > 0:
            xs = [c[0] for c in coords[:frame+1]]
            ys = [c[1] for c in coords[:frame+1]]
            zs = [c[2] for c in coords[:frame+1]]
            ax.plot(xs, ys, zs, color=COLORS['intermediate'], alpha=0.5, linewidth=1)
        
        # Draw initial state (faded)
        draw_state_vector(ax, initial_state, color=COLORS['initial'], 
                         label='Initial', alpha=0.3)
        
        # Draw current state
        draw_state_vector(ax, states[frame], color=COLORS['final'], label='Current')
        
        # Add angle annotation
        current_angle = angles[frame]
        ax.set_title(f'{title}\nAngle: {np.degrees(current_angle):.1f}°', 
                    fontsize=14, pad=20)
        
        return []
    
    anim = animation.FuncAnimation(fig, animate, init_func=init,
                                   frames=n_frames, interval=interval, blit=True)
    
    plt.close(fig)
    return HTML(anim.to_jshtml())


def create_gate_animation(initial_state, gate_matrix, n_frames=60, 
                          interval=50, title="Gate Animation"):
    """
    Create an animation showing the transformation from initial to final state.
    
    Parameters:
    -----------
    initial_state : array-like
        Initial quantum state
    gate_matrix : array-like
        The gate matrix to apply
    n_frames : int
        Number of animation frames
    interval : int
        Milliseconds between frames
    title : str
        Animation title
        
    Returns:
    --------
    HTML : IPython HTML object containing the animation
    """
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    final_state = apply_gate(gate_matrix, initial_state)
    
    # Get Bloch coordinates
    x0, y0, z0 = state_to_bloch(initial_state)
    x1, y1, z1 = state_to_bloch(final_state)
    
    # Interpolate on the sphere (great circle interpolation)
    def slerp(t):
        """Spherical linear interpolation."""
        # Simple linear interpolation for visualization
        x = x0 + t * (x1 - x0)
        y = y0 + t * (y1 - y0)
        z = z0 + t * (z1 - z0)
        # Normalize to sphere
        norm = np.sqrt(x**2 + y**2 + z**2)
        if norm > 1e-10:
            return x/norm, y/norm, z/norm
        return x, y, z
    
    t_values = np.linspace(0, 1, n_frames)
    coords = [slerp(t) for t in t_values]
    
    def init():
        ax.clear()
        draw_bloch_sphere(ax)
        return []
    
    def animate(frame):
        ax.clear()
        draw_bloch_sphere(ax)
        
        # Draw trajectory
        if frame > 0:
            xs = [c[0] for c in coords[:frame+1]]
            ys = [c[1] for c in coords[:frame+1]]
            zs = [c[2] for c in coords[:frame+1]]
            ax.plot(xs, ys, zs, color=COLORS['intermediate'], alpha=0.5, linewidth=2)
        
        # Draw initial state (faded)
        ax.scatter([x0], [y0], [z0], color=COLORS['initial'], s=100, alpha=0.3)
        
        # Draw current state
        x, y, z = coords[frame]
        arrow = Arrow3D([0, x], [0, y], [0, z],
                       mutation_scale=15, lw=2, arrowstyle='-|>',
                       color=COLORS['final'])
        ax.add_artist(arrow)
        ax.scatter([x], [y], [z], color=COLORS['final'], s=50)
        
        progress = frame / (n_frames - 1) * 100
        ax.set_title(f'{title}\nProgress: {progress:.0f}%', fontsize=14, pad=20)
        
        return []
    
    anim = animation.FuncAnimation(fig, animate, init_func=init,
                                   frames=n_frames, interval=interval, blit=True)
    
    plt.close(fig)
    return HTML(anim.to_jshtml())


def create_multi_state_animation(states_sequence, labels=None, n_frames_per_state=30,
                                  interval=50, title="State Evolution"):
    """
    Create an animation showing evolution through multiple states.
    
    Parameters:
    -----------
    states_sequence : list of array-like
        Sequence of quantum states to animate through
    labels : list of str
        Labels for each state
    n_frames_per_state : int
        Frames for transition between each pair of states
    interval : int
        Milliseconds between frames
    title : str
        Animation title
        
    Returns:
    --------
    HTML : IPython HTML object containing the animation
    """
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    n_states = len(states_sequence)
    total_frames = (n_states - 1) * n_frames_per_state + 1
    
    # Pre-compute all coordinates
    all_coords = []
    for i in range(n_states - 1):
        s0 = states_sequence[i]
        s1 = states_sequence[i + 1]
        x0, y0, z0 = state_to_bloch(s0)
        x1, y1, z1 = state_to_bloch(s1)
        
        for j in range(n_frames_per_state):
            t = j / n_frames_per_state
            x = x0 + t * (x1 - x0)
            y = y0 + t * (y1 - y0)
            z = z0 + t * (z1 - z0)
            norm = np.sqrt(x**2 + y**2 + z**2)
            if norm > 1e-10:
                all_coords.append((x/norm, y/norm, z/norm))
            else:
                all_coords.append((x, y, z))
    
    # Add final state
    all_coords.append(state_to_bloch(states_sequence[-1]))
    
    def init():
        ax.clear()
        draw_bloch_sphere(ax)
        return []
    
    def animate(frame):
        ax.clear()
        draw_bloch_sphere(ax)
        
        # Draw trajectory
        if frame > 0:
            xs = [c[0] for c in all_coords[:frame+1]]
            ys = [c[1] for c in all_coords[:frame+1]]
            zs = [c[2] for c in all_coords[:frame+1]]
            ax.plot(xs, ys, zs, color=COLORS['intermediate'], alpha=0.5, linewidth=2)
        
        # Draw current state
        x, y, z = all_coords[frame]
        arrow = Arrow3D([0, x], [0, y], [0, z],
                       mutation_scale=15, lw=2, arrowstyle='-|>',
                       color=COLORS['final'])
        ax.add_artist(arrow)
        ax.scatter([x], [y], [z], color=COLORS['final'], s=50)
        
        # Determine current state index
        state_idx = min(frame // n_frames_per_state, n_states - 1)
        label = labels[state_idx] if labels else f"State {state_idx + 1}"
        
        ax.set_title(f'{title}\nCurrent: {label}', fontsize=14, pad=20)
        
        return []
    
    anim = animation.FuncAnimation(fig, animate, init_func=init,
                                   frames=total_frames, interval=interval, blit=True)
    
    plt.close(fig)
    return HTML(anim.to_jshtml())


# =============================================================================
# Circuit Visualization Helpers
# =============================================================================

def create_single_gate_circuit(gate_name, n_qubits=1, qubit_idx=0):
    """
    Create a simple circuit with a single gate.
    
    Parameters:
    -----------
    gate_name : str
        Name of the gate (x, y, z, h, s, t, etc.)
    n_qubits : int
        Number of qubits in the circuit
    qubit_idx : int
        Index of the qubit to apply the gate to
        
    Returns:
    --------
    QuantumCircuit : The created circuit
    """
    qc = QuantumCircuit(n_qubits)
    
    gate_map = {
        'x': qc.x, 'y': qc.y, 'z': qc.z,
        'h': qc.h, 's': qc.s, 't': qc.t,
        'sdg': qc.sdg, 'tdg': qc.tdg,
        'i': qc.id, 'id': qc.id
    }
    
    if gate_name.lower() in gate_map:
        gate_map[gate_name.lower()](qubit_idx)
    
    return qc


def create_rotation_circuit(gate_type, theta, n_qubits=1, qubit_idx=0):
    """
    Create a circuit with a rotation gate.
    
    Parameters:
    -----------
    gate_type : str
        Type of rotation: 'rx', 'ry', 'rz', or 'p' (phase)
    theta : float
        Rotation angle in radians
    n_qubits : int
        Number of qubits
    qubit_idx : int
        Qubit index
        
    Returns:
    --------
    QuantumCircuit : The created circuit
    """
    qc = QuantumCircuit(n_qubits)
    
    if gate_type.lower() == 'rx':
        qc.rx(theta, qubit_idx)
    elif gate_type.lower() == 'ry':
        qc.ry(theta, qubit_idx)
    elif gate_type.lower() == 'rz':
        qc.rz(theta, qubit_idx)
    elif gate_type.lower() == 'p':
        qc.p(theta, qubit_idx)
    
    return qc


def simulate_circuit(qc, initial_state=None, shots=1024):
    """
    Simulate a quantum circuit and return results.
    
    Parameters:
    -----------
    qc : QuantumCircuit
        The circuit to simulate
    initial_state : array-like, optional
        Initial state vector
    shots : int
        Number of measurement shots
        
    Returns:
    --------
    dict : Simulation results including statevector and counts
    """
    # Create a copy for statevector simulation
    qc_sv = qc.copy()
    
    if initial_state is not None:
        sv = Statevector(initial_state)
    else:
        sv = Statevector.from_label('0' * qc.num_qubits)
    
    # Evolve the state
    final_sv = sv.evolve(qc_sv)
    
    # Get measurement results if circuit has measurements
    counts = None
    if qc.num_clbits > 0:
        simulator = AerSimulator()
        compiled = transpile(qc, simulator)
        result = simulator.run(compiled, shots=shots).result()
        counts = result.get_counts()
    
    return {
        'statevector': final_sv,
        'counts': counts,
        'probabilities': final_sv.probabilities_dict()
    }


def display_state_info(state, name="State"):
    """
    Display comprehensive information about a quantum state.
    
    Parameters:
    -----------
    state : array-like or Statevector
        The quantum state
    name : str
        Name to display
    """
    if isinstance(state, Statevector):
        state_array = state.data
    else:
        state_array = np.array(state, dtype=complex)
    
    print(f"=== {name} ===")
    print(f"State vector: {state_to_string(state_array)}")
    
    if len(state_array) == 2:
        x, y, z = state_to_bloch(state_array)
        print(f"Bloch coordinates: (x={x:.4f}, y={y:.4f}, z={z:.4f})")
    
    # Probabilities
    probs = np.abs(state_array)**2
    n_qubits = int(np.log2(len(state_array)))
    print("Probabilities:")
    for i, p in enumerate(probs):
        if p > 1e-10:
            basis = format(i, f'0{n_qubits}b')
            print(f"  |{basis}⟩: {p:.4f} ({p*100:.1f}%)")
    print()


# =============================================================================
# Educational Display Helpers
# =============================================================================

def display_matrix(matrix, name="Matrix"):
    """
    Display a matrix in a formatted way.
    
    Parameters:
    -----------
    matrix : array-like
        The matrix to display
    name : str
        Name of the matrix
    """
    print(f"{name}:")
    matrix = np.array(matrix)
    for row in matrix:
        row_str = "  ["
        for val in row:
            if np.abs(val.imag) < 1e-10:
                row_str += f" {val.real:7.4f}"
            elif np.abs(val.real) < 1e-10:
                row_str += f" {val.imag:6.4f}i"
            else:
                row_str += f" {val.real:+.3f}{val.imag:+.3f}i"
        row_str += " ]"
        print(row_str)
    print()


def display_truth_table(gate_matrix, n_qubits):
    """
    Display a truth table for a multi-qubit gate.
    
    Parameters:
    -----------
    gate_matrix : array-like
        The gate matrix
    n_qubits : int
        Number of qubits
    """
    print("Truth Table:")
    print("-" * (n_qubits * 2 + 10))
    print(f"{'Input':<{n_qubits+2}} | {'Output':<{n_qubits+2}}")
    print("-" * (n_qubits * 2 + 10))
    
    for i in range(2**n_qubits):
        input_state = np.zeros(2**n_qubits, dtype=complex)
        input_state[i] = 1
        output_state = gate_matrix @ input_state
        
        input_str = format(i, f'0{n_qubits}b')
        
        # Find output basis state
        output_idx = np.argmax(np.abs(output_state))
        output_str = format(output_idx, f'0{n_qubits}b')
        phase = output_state[output_idx]
        
        if np.abs(phase - 1) < 1e-10:
            phase_str = ""
        elif np.abs(phase + 1) < 1e-10:
            phase_str = "-"
        elif np.abs(phase - 1j) < 1e-10:
            phase_str = "i"
        elif np.abs(phase + 1j) < 1e-10:
            phase_str = "-i"
        else:
            phase_str = f"e^(i{np.angle(phase):.2f})"
        
        print(f"|{input_str}⟩    | {phase_str}|{output_str}⟩")
    
    print("-" * (n_qubits * 2 + 10))
    print()


def create_exercise_cell(question, hint=None):
    """
    Create a formatted exercise cell content.
    
    Parameters:
    -----------
    question : str
        The exercise question
    hint : str, optional
        A hint for the exercise
        
    Returns:
    --------
    str : Formatted markdown string
    """
    content = f"**Exercise:** {question}\n\n"
    if hint:
        content += f"*Hint: {hint}*\n\n"
    content += "```python\n# Your code here\n\n```"
    return content


def create_solution_cell(solution_code, explanation=None):
    """
    Create a formatted solution cell content.
    
    Parameters:
    -----------
    solution_code : str
        The solution code
    explanation : str, optional
        Explanation of the solution
        
    Returns:
    --------
    str : Formatted string
    """
    content = "# Solution\n"
    content += "# " + "=" * 50 + "\n"
    content += solution_code
    if explanation:
        content += f"\n\n# Explanation:\n# {explanation}"
    return content


# =============================================================================
# Interactive Widget Helpers (for Jupyter)
# =============================================================================

def create_angle_slider_plot(gate_type='rz', initial_state=None):
    """
    Create an interactive plot with angle slider for rotation gates.
    Note: Requires ipywidgets to be installed.
    
    Parameters:
    -----------
    gate_type : str
        Type of rotation gate: 'rx', 'ry', 'rz', or 'p'
    initial_state : array-like
        Initial state (defaults to |0⟩)
    """
    try:
        from ipywidgets import interact, FloatSlider
        
        if initial_state is None:
            initial_state = ket_0
        
        def update_plot(theta):
            fig = plt.figure(figsize=(10, 8))
            ax = fig.add_subplot(111, projection='3d')
            draw_bloch_sphere(ax)
            
            # Get rotation gate
            if gate_type.lower() == 'rx':
                gate = Rx_gate(theta)
                title = f'Rx({theta:.2f})'
            elif gate_type.lower() == 'ry':
                gate = Ry_gate(theta)
                title = f'Ry({theta:.2f})'
            elif gate_type.lower() == 'rz':
                gate = Rz_gate(theta)
                title = f'Rz({theta:.2f})'
            else:
                gate = Phase_gate(theta)
                title = f'P({theta:.2f})'
            
            final_state = apply_gate(gate, initial_state)
            
            draw_state_vector(ax, initial_state, color=COLORS['initial'], 
                            label='Initial', alpha=0.3)
            draw_state_vector(ax, final_state, color=COLORS['final'], 
                            label='Final')
            
            ax.set_title(f'{title}\nAngle: {np.degrees(theta):.1f}°', 
                        fontsize=14, pad=20)
            plt.show()
        
        slider = FloatSlider(value=0, min=0, max=2*np.pi, step=0.1,
                            description='θ (rad):')
        interact(update_plot, theta=slider)
        
    except ImportError:
        print("ipywidgets not installed. Run: pip install ipywidgets")


# =============================================================================
# Utility Functions
# =============================================================================

def verify_unitary(matrix, name="Matrix"):
    """
    Verify that a matrix is unitary.
    
    Parameters:
    -----------
    matrix : array-like
        The matrix to verify
    name : str
        Name for display
        
    Returns:
    --------
    bool : True if unitary
    """
    matrix = np.array(matrix, dtype=complex)
    product = matrix @ matrix.conj().T
    identity = np.eye(len(matrix))
    is_unitary = np.allclose(product, identity)
    
    print(f"{name} is {'unitary' if is_unitary else 'NOT unitary'}")
    return is_unitary


def compute_eigenvalues(matrix, name="Matrix"):
    """
    Compute and display eigenvalues and eigenvectors of a matrix.
    
    Parameters:
    -----------
    matrix : array-like
        The matrix
    name : str
        Name for display
    """
    eigenvalues, eigenvectors = np.linalg.eig(matrix)
    
    print(f"Eigenvalues of {name}:")
    for i, (val, vec) in enumerate(zip(eigenvalues, eigenvectors.T)):
        print(f"  λ_{i+1} = {val:.4f}")
        print(f"  |v_{i+1}⟩ = {state_to_string(vec)}")
    print()


def gate_commutator(A, B):
    """
    Compute the commutator [A, B] = AB - BA.
    
    Parameters:
    -----------
    A, B : array-like
        Gate matrices
        
    Returns:
    --------
    array : The commutator matrix
    """
    A, B = np.array(A), np.array(B)
    return A @ B - B @ A


def gates_commute(A, B, tol=1e-10):
    """
    Check if two gates commute.
    
    Parameters:
    -----------
    A, B : array-like
        Gate matrices
    tol : float
        Tolerance for comparison
        
    Returns:
    --------
    bool : True if gates commute
    """
    comm = gate_commutator(A, B)
    return np.allclose(comm, np.zeros_like(comm), atol=tol)


if __name__ == "__main__":
    # Quick test
    print("Quantum Gates 360° - Utils Module")
    print("=" * 40)
    
    # Test state conversion
    print("\nTesting state_to_bloch:")
    print(f"|0⟩ -> {state_to_bloch(ket_0)}")
    print(f"|1⟩ -> {state_to_bloch(ket_1)}")
    print(f"|+⟩ -> {state_to_bloch(ket_plus)}")
    
    # Test gate application
    print("\nTesting gate application:")
    print(f"X|0⟩ = {state_to_string(apply_gate(X_gate, ket_0))}")
    print(f"H|0⟩ = {state_to_string(apply_gate(H_gate, ket_0))}")
    
    print("\nUtils module loaded successfully!")

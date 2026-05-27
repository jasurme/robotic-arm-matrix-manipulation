"""
robot_math.py
-------------
Pure math functions for the 2D robot arm simulation.

Everything here is plain linear algebra:
  - 2D rotation matrices
  - matrix-vector multiplication
  - vector addition (chaining the two arm segments)

Keeping the math in its own module makes it easy to test, reuse,
and show to the audience during the presentation.
"""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np


# ---------------------------------------------------------------------------
# Core building block: the 2D rotation matrix
# ---------------------------------------------------------------------------
def rotation_matrix(theta_rad: float) -> np.ndarray:
    """Return the 2x2 rotation matrix R(theta) for a given angle in RADIANS.

    R(theta) = [[ cos(theta), -sin(theta) ],
                [ sin(theta),  cos(theta) ]]

    Multiplying a column vector by this matrix rotates it counter-clockwise
    by `theta` radians about the origin.
    """
    c, s = np.cos(theta_rad), np.sin(theta_rad)
    return np.array([[c, -s],
                     [s,  c]], dtype=float)


def rotation_matrix_deg(theta_deg: float) -> np.ndarray:
    """Convenience wrapper: same as `rotation_matrix` but accepts degrees."""
    return rotation_matrix(np.deg2rad(theta_deg))


# ---------------------------------------------------------------------------
# Result container
# ---------------------------------------------------------------------------
@dataclass
class ArmState:
    """Holds every quantity computed for a single arm configuration.

    Storing intermediate matrices/vectors (not just the final positions)
    lets the Streamlit UI display the *full* matrix algebra step-by-step,
    which is the whole point of the assignment.
    """
    L1: float
    L2: float
    theta1_deg: float
    theta2_deg: float

    # Base segment vectors (before rotation), expressed in the arm's local frame
    v1: np.ndarray            # shape (2,)
    v2: np.ndarray            # shape (2,)

    # Rotation matrices used in the calculation
    R1: np.ndarray            # R(theta1)
    R12: np.ndarray           # R(theta1 + theta2)

    # Key positions in world coordinates
    base: np.ndarray          # (0, 0)
    joint1: np.ndarray        # elbow position p1
    hand: np.ndarray          # end-effector position p2

    # Useful derived quantities
    reach: float              # distance from base to hand
    max_reach: float          # L1 + L2 (arm fully extended)
    min_reach: float          # |L1 - L2| (arm folded back on itself)


# ---------------------------------------------------------------------------
# Forward kinematics for the 2-link planar arm
# ---------------------------------------------------------------------------
def compute_robot_arm(L1: float,
                      L2: float,
                      theta1_deg: float,
                      theta2_deg: float) -> ArmState:
    """Compute every position and matrix for a 2-link planar arm.

    Math used (the linear-algebra core of the project):

        v1 = [L1, 0]                  # arm segment 1 in its local frame
        v2 = [L2, 0]                  # arm segment 2 in its local frame

        p1 = R(theta1) @ v1                       # elbow position
        p2 = p1 + R(theta1 + theta2) @ v2         # hand position

    `theta2` is measured RELATIVE to segment 1, which is why the second
    rotation uses the sum (theta1 + theta2) -- the rotations compose.
    """
    # 1. Local-frame vectors for each arm segment.
    v1 = np.array([L1, 0.0])
    v2 = np.array([L2, 0.0])

    # 2. Convert angles to radians for numpy's trig functions.
    t1 = np.deg2rad(theta1_deg)
    t2 = np.deg2rad(theta2_deg)

    # 3. Build the two rotation matrices we need.
    R1  = rotation_matrix(t1)
    R12 = rotation_matrix(t1 + t2)

    # 4. Apply the transformations.
    base   = np.array([0.0, 0.0])
    joint1 = R1 @ v1                  # p1
    hand   = joint1 + R12 @ v2        # p2

    # 5. Useful scalars for the UI.
    reach     = float(np.linalg.norm(hand - base))
    max_reach = float(L1 + L2)
    min_reach = float(abs(L1 - L2))

    return ArmState(
        L1=L1, L2=L2,
        theta1_deg=theta1_deg, theta2_deg=theta2_deg,
        v1=v1, v2=v2,
        R1=R1, R12=R12,
        base=base, joint1=joint1, hand=hand,
        reach=reach, max_reach=max_reach, min_reach=min_reach,
    )


# ---------------------------------------------------------------------------
# Path / workspace helpers (used for the visualisation)
# ---------------------------------------------------------------------------
def inverse_kinematics(target_x: float,
                       target_y: float,
                       L1: float,
                       L2: float,
                       elbow_up: bool = True) -> tuple[float, float]:
    """Given a target hand position (x, y), return (theta1_deg, theta2_deg)
    that place the end-effector there.

    Targets outside the reachable annulus [|L1-L2|, L1+L2] are clamped to the
    nearest reachable point along the same direction, so the user can drag
    anywhere on the plot and still get a sensible arm pose.
    """
    x, y = float(target_x), float(target_y)
    r = float(np.hypot(x, y))
    r_max = L1 + L2
    r_min = abs(L1 - L2)

    eps = 1e-6
    if r < eps:
        # Degenerate: nudge along +x to stay inside the annulus.
        x, y = r_min + eps, 0.0
        r = r_min + eps
    elif r > r_max:
        scale = (r_max - eps) / r
        x, y = x * scale, y * scale
        r = r_max - eps
    elif r < r_min:
        scale = (r_min + eps) / r
        x, y = x * scale, y * scale
        r = r_min + eps

    # Law of cosines.
    D = (x * x + y * y - L1 * L1 - L2 * L2) / (2.0 * L1 * L2)
    D = float(np.clip(D, -1.0, 1.0))

    sign = 1.0 if elbow_up else -1.0
    theta2 = float(np.arctan2(sign * np.sqrt(1.0 - D * D), D))
    theta1 = float(np.arctan2(y, x)
                   - np.arctan2(L2 * np.sin(theta2),
                                L1 + L2 * np.cos(theta2)))

    return float(np.rad2deg(theta1)), float(np.rad2deg(theta2))


def sweep_hand_path(L1: float,
                    L2: float,
                    theta1_deg: float,
                    theta2_deg: float,
                    steps: int = 60) -> np.ndarray:
    """Trace the hand position while the angles ramp linearly from 0 to their
    current value. Returns an (N, 2) array of (x, y) points.

    This is purely a visual aid -- it lets the student show how the
    end-effector *moves* as the joints rotate.
    """
    ts1 = np.linspace(0.0, theta1_deg, steps)
    ts2 = np.linspace(0.0, theta2_deg, steps)
    pts = np.zeros((steps, 2))
    for i, (a1, a2) in enumerate(zip(ts1, ts2)):
        pts[i] = compute_robot_arm(L1, L2, a1, a2).hand
    return pts


def workspace_circle(radius: float, n: int = 200) -> np.ndarray:
    """Return (n, 2) points on a circle of the given radius, centred at origin.
    Used to draw the reachable-workspace boundary in the plot.
    """
    angles = np.linspace(0.0, 2 * np.pi, n)
    return np.column_stack([radius * np.cos(angles), radius * np.sin(angles)])


# ---------------------------------------------------------------------------
# Pretty-printing helpers (for the matrix-display panel)
# ---------------------------------------------------------------------------
def format_matrix_latex(M: np.ndarray, digits: int = 3) -> str:
    """Return a LaTeX `bmatrix` string for a 2x2 matrix, used with st.latex."""
    fmt = lambda x: f"{x:.{digits}f}"
    rows = " \\\\ ".join(" & ".join(fmt(v) for v in row) for row in M)
    return r"\begin{bmatrix}" + rows + r"\end{bmatrix}"


def format_vector_latex(v: np.ndarray, digits: int = 3) -> str:
    """Return a LaTeX `bmatrix` string for a length-2 column vector."""
    fmt = lambda x: f"{x:.{digits}f}"
    rows = " \\\\ ".join(fmt(x) for x in v)
    return r"\begin{bmatrix}" + rows + r"\end{bmatrix}"

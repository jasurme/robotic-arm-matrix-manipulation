# Robot Arm Motion Using Matrix Transformations

An interactive Python simulation of a 2-link planar **robotic arm**
controlled entirely with **matrix algebra**.  Built for a group
presentation on *Linear Transformation Applications Using Matrix
Algebra*.

![demo placeholder — screenshot the app for your slides](docs/screenshot.png)

---

## What this project does

The app simulates a robot arm with two rotating joints.  As the user
moves sliders for the joint angles and segment lengths, the app:

1. **Represents each arm segment as a 2-D vector.**
2. **Builds a 2×2 rotation matrix** for each joint angle.
3. **Multiplies the matrices by the vectors** to compute the new
   position of the elbow and the hand.
4. **Adds the transformed vectors** to chain the two segments together.
5. **Displays every matrix, vector, and intermediate result on screen**
   so the matrix algebra is fully visible.
6. Draws the resulting arm in a clean, interactive 2-D plot, complete
   with the reachable workspace and an optional path of the hand.

In robotics this calculation is called **forward kinematics**, and it
is one of the simplest practical uses of linear transformations.

---

## Why this satisfies the assignment

The assignment says:

> Students can perform any linear transformation of their choice for a
> practical application scenario using vectors and matrices.

This project does exactly that:

| Assignment requirement | How this project meets it |
|---|---|
| Use a linear transformation | 2-D **rotation matrices** applied to vectors |
| Practical application | **Forward kinematics** of a robotic arm |
| Use vectors and matrices  | Each arm segment is a vector; each joint is a matrix |
| Use Python / software tools | Python + NumPy + Streamlit + Plotly |
| Different from image examples | This is robotics, *not* image editing or encryption |

---

## The math

For a 2-link planar arm with segment lengths $L_1$, $L_2$ and joint
angles $\theta_1$, $\theta_2$ (with $\theta_2$ measured relative to
segment 1):

$$
R(\theta)=\begin{bmatrix}\cos\theta & -\sin\theta\\
\sin\theta & \cos\theta\end{bmatrix},\qquad
v_1=\begin{bmatrix}L_1\\0\end{bmatrix},\qquad
v_2=\begin{bmatrix}L_2\\0\end{bmatrix}.
$$

**Elbow position:**

$$
p_1 \;=\; R(\theta_1)\,v_1.
$$

**Hand / end-effector position:**

$$
p_2 \;=\; p_1 + R(\theta_1+\theta_2)\,v_2.
$$

Because rotations compose ($R(\alpha)R(\beta)=R(\alpha+\beta)$), the
second segment is rotated by the *sum* of the two joint angles in the
world frame.

---

## File structure

```
robot-arm-matrix-project/
├── app.py                 # Streamlit UI
├── robot_math.py          # pure math: rotation_matrix, compute_robot_arm, …
├── requirements.txt       # Python dependencies
├── README.md              # this file
└── presentation_notes.md  # slide-by-slide plan for the talk
```

---

## Installing and running

```bash
# 1. install dependencies
pip install -r requirements.txt

# 2. launch the app
streamlit run app.py
```

Streamlit will print a local URL (usually <http://localhost:8501>);
open it in a browser.

> **Tip for the presentation.** Maximise the browser window before you
> start — the app is laid out so the visualisation, matrix display,
> and numeric output are all readable on a projector.

---

## What you can do in the app

- **Sliders** for $L_1$, $L_2$, $\theta_1$, $\theta_2$ — change them
  live during the presentation.
- **Three preset configurations** (Examples 1–3) for clean,
  reproducible demo points.
- **Show hand path** checkbox — overlays the trajectory of the hand as
  the joints sweep from 0° to their current angle.
- **Show reachable workspace** checkbox — draws the maximum / minimum
  reach circles (an annulus).
- **Run animation** button — sweeps the joints automatically so the
  audience can see continuous motion.
- **Step-by-step matrix algebra panel** — every matrix, every vector,
  every intermediate product is rendered in LaTeX.
- **Numeric output panel** — base, joint 1, hand coordinates, current
  reach, and maximum reach, all at a glance.

---

## Suggested screenshots for the slides

1. The main app with sliders at $\theta_1 = 60°, \theta_2 = -40°$ (the
   arm looks like a bent finger pointing up-right).
2. The “Matrix algebra, step by step” section — this is the slide that
   makes the linear-algebra content obvious to the teacher.
3. The “Presentation mode — three preset examples” grid.

---

## Credits / dependencies

- [NumPy](https://numpy.org) — vector & matrix math
- [Streamlit](https://streamlit.io) — interactive UI
- [Plotly](https://plotly.com/python/) — interactive 2-D plotting

# Presentation notes — Robot Arm Motion Using Matrix Transformations

A 9-slide plan for the group presentation.  Each slide includes a
short title, the talking points, and a “what to show” cue so the
person at the laptop knows exactly what to do.

---

## Slide 1 — Title

**Title:** *Robot Arm Motion Using Matrix Transformations*

**Subtitle:** A practical application of linear transformations using
vectors and 2×2 rotation matrices.

**Group members:** _<add names here>_

**Talking points (≈30 s):**
- Introduce the team.
- State the assignment in one sentence:
  *“We chose to model how a robotic arm moves, because it is a real
  engineering problem that is solved entirely with matrix algebra.”*

**Show:** Title slide only.

---

## Slide 2 — Real-world problem

**Title:** *Why does a robot need matrix algebra?*

**Talking points:**
- A robot arm in a **factory** picks parts off a conveyor.
- A **surgical robot** must place a scalpel within a millimetre.
- A **space robot** (e.g. Canadarm) grabs satellites in orbit.
- A **prosthetic limb** moves the hand to where the user wants it.
- In every case the robot must answer the same question:

  > “Given the current angles of my joints, **where is my hand?**”

- That question is answered with **forward kinematics**, and forward
  kinematics is just **matrix–vector multiplication and addition**.

**Show:** A few real-world photos of robot arms (factory robot,
Canadarm, da Vinci surgical robot).

---

## Slide 3 — Robot arm model

**Title:** *Our 2-D, 2-joint model*

**Talking points:**
- We use the simplest non-trivial case: a **planar arm** with two
  rotating joints (a “shoulder” and an “elbow”).
- Two arm segments of length $L_1$ and $L_2$.
- Two angles $\theta_1$ (base joint) and $\theta_2$ (elbow, measured
  relative to segment 1).
- The base is fixed at the origin.

**Show:** A clean diagram of the arm with $L_1, L_2, \theta_1, \theta_2$
labelled.  (You can screenshot the app with the example preset.)

---

## Slide 4 — Vectors

**Title:** *Each arm segment is a vector*

**Talking points:**
- Before any rotation, segment 1 points along the x-axis:
  $v_1 = \begin{bmatrix}L_1 \\ 0\end{bmatrix}$.
- Same for segment 2: $v_2 = \begin{bmatrix}L_2 \\ 0\end{bmatrix}$.
- These vectors live in each segment’s **local frame** — they describe
  the segment *before* it has been rotated into place.
- The base position is just $\begin{bmatrix}0\\0\end{bmatrix}$.

**Show:** A small visual showing $v_1$ and $v_2$ as arrows along the
x-axis, “before” any rotation is applied.

---

## Slide 5 — Rotation matrix

**Title:** *The 2×2 rotation matrix*

$$
R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\
\sin\theta & \cos\theta \end{bmatrix}
$$

**Talking points:**
- Multiplying any 2-D vector by $R(\theta)$ rotates it
  **counter-clockwise** by $\theta$ about the origin.
- Important property: $R(\alpha)\,R(\beta) = R(\alpha + \beta)$ — two
  rotations stacked are the same as one rotation through the summed
  angle.  This is **why** we use $R(\theta_1 + \theta_2)$ for the
  second segment instead of $R(\theta_2)$.
- Try a quick check: $R(90°)\,\begin{bmatrix}1\\0\end{bmatrix} = \begin{bmatrix}0\\1\end{bmatrix}$. ✅

**Show:** The matrix on screen, then run the app and watch $R(\theta_1)$
update live as you drag the $\theta_1$ slider.

---

## Slide 6 — Matrix calculations

**Title:** *Putting it together*

**Step 1 — elbow position $p_1$:**

$$
p_1 \;=\; R(\theta_1)\,v_1
$$

**Step 2 — hand position $p_2$:**

$$
p_2 \;=\; p_1 + R(\theta_1+\theta_2)\,v_2
$$

**Talking points:**
- One matrix–vector multiply per joint, plus one vector addition to
  chain them together.
- That is *all* the math involved — the rest of the system is just
  software to draw it.
- This same recipe scales to 3-D arms with many joints; you just use
  4×4 homogeneous transforms and multiply more of them.

**Show:** The **“Matrix algebra, step by step”** panel in the app.
Drag a slider so the matrices and vectors update live.  This is the
moment to emphasise that *every number on screen is the result of
matrix–vector multiplication*.

---

## Slide 7 — Python simulation demo

**Title:** *Live demo*

**Talking points / script:**
1. Start with the **Custom** preset, sliders at $\theta_1=45°, \theta_2=30°$.
2. Walk through the matrix panel for that pose:
   *“Here is $R(45°)$, here is $v_1$, here is $p_1$.”*
3. Drag $\theta_2$ slowly from −90° to +90° — point out how
   $R(\theta_1+\theta_2)$ changes but $R(\theta_1)$ does **not**.
4. Tick **Show hand path** and **Show reachable workspace** — explain
   that the workspace is an *annulus* between $|L_1-L_2|$ and $L_1+L_2$.
5. Press **Run animation** so the audience sees a continuous sweep.
6. Switch to **Example 1**, **Example 2**, **Example 3** to show three
   different reachable points.

**Show:** The running Streamlit app.

---

## Slide 8 — Results and applications

**Title:** *What this gives us, and where it is used*

**Results from the app (for Example 2: $L_1{=}2,\,L_2{=}1.5,\,\theta_1{=}60°,\,\theta_2{=}{-}40°$):**
- Joint 1: ≈ (1.00, 1.73)
- Hand:    ≈ (2.41, 2.25)
- Reach from base: ≈ 3.29 (out of a maximum of 3.50)

**Applications:**
- **Manufacturing** — pick-and-place robots on assembly lines.
- **Surgery** — da Vinci surgical system.
- **Prosthetics** — controlling a robotic hand from muscle signals.
- **Space** — Canadarm and similar robotic manipulators.
- **Animation / video games** — character rigs use the same math.

**Show:** A grid of real-world photos and the **preset gallery** in the
app side by side, to show that the same math produces all three
example poses.

---

## Slide 9 — Conclusion

**Title:** *Conclusion*

> **This project shows how matrix algebra can be used to simulate the
> movement of a robotic arm. By representing arm segments as vectors
> and applying rotation matrices, we can calculate the position of
> each joint and the final hand position. This same idea is used in
> real robotics, manufacturing, surgery, prosthetics, and space
> exploration.**

**Talking points (close):**
- The whole simulation runs on **2×2 matrices**, the simplest objects
  in linear algebra.
- The same idea, scaled up to bigger matrices, runs real robots today.
- Thank the audience and invite questions.

**Show:** Conclusion slide; leave the Streamlit app running in the
background so the audience can see the arm if they have questions.

---

## Q&A — likely questions and short answers

- **Why is $\theta_2$ measured relative to segment 1?**
  Because that is the natural variable a robot’s elbow encoder
  reports.  In world coordinates the second segment is rotated by
  $\theta_1+\theta_2$, which is exactly what we plug into $R(\cdot)$.

- **What if there were three or more joints?**
  Same idea: each extra joint adds another rotation matrix and another
  vector addition.  In 3-D we use 3×3 rotation matrices, or 4×4
  homogeneous transforms when we also want to encode translation.

- **What about going the other way — given the hand position, find the
  angles?**
  That is called **inverse kinematics**, and it is harder because the
  inverse of a non-linear function may have no solution or many
  solutions.  Our app does **forward** kinematics, which is the linear
  part.

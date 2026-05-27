"""
app.py
------
Streamlit shell for the robot-arm matrix-transformation demo.

The actual interactive demo is a single self-contained HTML/SVG/JavaScript
file ([robot_arm.html](robot_arm.html)) running entirely in the browser:

  - **No external chart library** — all rendering is hand-written SVG, so
    the iframe loads instantly and there is no flicker.
  - **Drag the elbow or the hand** directly with the cursor. The arm
    follows in real time (no Streamlit round-trip per frame).
  - **Click empty space** on the plot to send the hand there.
  - **Built-in animations** (Wave, Hello, Circle, Big sweep, Run) play
    locally at 60 fps. Independent **Duration** and **Speed** sliders
    let you set the cycle time and slow-mo / fast-forward.
  - **Two arms toggle** shows two independent arms side-by-side, each
    fully draggable.

Run with:
    streamlit run app.py
"""

from __future__ import annotations

from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="Robot Arm — Matrix Transformations",
    page_icon="🤖",
    layout="wide",
)


def main() -> None:
    st.title("🤖  Robot Arm Motion Using Matrix Transformations")
    st.markdown(
        """**What this app is.**  This is a *matrix-algebra simulation*.  We model a 2-link planar arm with two rotating joints.
Each arm segment is a **vector**; each joint rotation is a **2×2 matrix**.
Multiplying the matrices by the vectors — and adding the results —
gives the exact position of the hand.  This is called **forward
kinematics**, and it is the simplest non-trivial use of linear
transformations in robotics."""
    )

    html_path = Path(__file__).parent / "robot_arm.html"
    st.iframe(html_path, height="content")


if __name__ == "__main__":
    main()

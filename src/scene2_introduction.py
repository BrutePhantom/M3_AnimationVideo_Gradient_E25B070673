"""
Scene 2 - Concept Introduction   (nominal length 52 s)
Render:  manim -r 1920,1080 --fps 30 src/scene2_introduction.py IntroScene
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa: E402,F401,F403


class IntroScene(Scene3D):
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES)
        axes = make_axes3d(x_length=5.0, z_length=3.6)
        surface = make_surface(axes)

        # ---- Part A (0 - 19 s): the function and its inputs / output
        f_eq = MathTex(r"f(x,y)=x^2+y^2", font_size=64).to_edge(UP, buff=0.9)
        self.fixed(f_eq)
        self.play(Write(f_eq), run_time=2.0)

        self.cue(8.0)
        z_eq = MathTex(r"z=f(x,y)=x^2+y^2", font_size=44, color=CYAN_SURF)
        z_eq.next_to(f_eq, DOWN, buff=0.4)
        self.fixed(z_eq)
        self.play(Write(z_eq), run_time=1.5)

        # input pair -> f -> output, drawn as a small machine
        inp = MathTex("(", "x", ",", "y", ")", font_size=56)
        inp[1].set_color(ORANGE_X)
        inp[3].set_color(PINK_Y)
        rect = RoundedRectangle(width=1.5, height=1.1, corner_radius=0.15, color=WHITE)
        f_lab = MathTex("f", font_size=56).move_to(rect)
        box = VGroup(rect, f_lab)
        out = MathTex("z", font_size=56, color=CYAN_SURF)
        a1 = Arrow(LEFT * 0.7, RIGHT * 0.7, buff=0, color=WHITE)
        a2 = Arrow(LEFT * 0.7, RIGHT * 0.7, buff=0, color=WHITE)
        diagram = VGroup(inp, a1, box, a2, out).arrange(RIGHT, buff=0.45)
        diagram.move_to(DOWN * 1.2)
        cap_in = Text("two inputs", font_size=26, color=MUTED).next_to(inp, DOWN, buff=0.4)
        cap_out = Text("one output: the height", font_size=26, color=MUTED)
        cap_out.next_to(out, DOWN, buff=0.4)

        self.cue(12.5)
        self.fixed(inp, cap_in)
        self.play(Write(inp), FadeIn(cap_in), run_time=1.2)
        self.fixed(a1, box, a2, out, cap_out)
        self.play(GrowArrow(a1), Create(box), GrowArrow(a2),
                  Write(out), FadeIn(cap_out), run_time=2.5)

        # ---- Part B (19 - 33 s): the surface
        self.cue(19.0)
        self.play(FadeOut(VGroup(inp, cap_in, a1, box, a2, out, cap_out, z_eq)),
                  run_time=0.6)
        self.play(FadeIn(axes), FadeIn(surface), run_time=2.0)
        labels = add_axis_labels(self, axes)
        self.play(Write(labels), run_time=0.8)
        self.begin_ambient_camera_rotation(rate=0.1)
        self.cue(21.5)
        cap = self.caption("A bowl-shaped surface: a paraboloid", color=CYAN_SURF)

        # ---- Part C (33 - 52 s): the gradient definition
        self.cue(32.5)
        self.stop_ambient_camera_rotation()
        self.play(FadeOut(Group(axes, surface, labels, cap, f_eq)), run_time=0.8)

        defn = MathTex(r"\nabla f(x,y)=", r"(", r"\frac{\partial f}{\partial x}",
                       r",\ ", r"\frac{\partial f}{\partial y}", r")", font_size=60)
        defn[0].set_color(YELLOW_GRAD)
        defn[2].set_color(ORANGE_X)
        defn[4].set_color(PINK_Y)
        defn.move_to(UP * 1.6)

        row1 = VGroup(
            MathTex(r"\frac{\partial f}{\partial x}", font_size=48, color=ORANGE_X),
            Tex(r"how fast $f$ changes as $x$ changes, while $y$ is held fixed",
                font_size=32),
        ).arrange(RIGHT, buff=0.5)
        row2 = VGroup(
            MathTex(r"\frac{\partial f}{\partial y}", font_size=48, color=PINK_Y),
            Tex(r"how fast $f$ changes as $y$ changes, while $x$ is held fixed",
                font_size=32),
        ).arrange(RIGHT, buff=0.5)
        rows = VGroup(row1, row2).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        rows.move_to(DOWN * 0.6)
        note = Tex(r"$\nabla f$ (read ``del f'') is a \textbf{vector}: "
                   r"both rates of change packed into one object",
                   font_size=32, color=YELLOW_GRAD)
        fit(note, 12.0).move_to(DOWN * 2.8)

        self.cue(33.8)
        self.fixed(defn)
        self.play(Write(defn), run_time=2.5)
        self.cue(36.5)
        self.fixed(row1)
        self.play(FadeIn(row1, shift=RIGHT * 0.3), run_time=1.2)
        self.cue(42.5)
        self.fixed(row2)
        self.play(FadeIn(row2, shift=RIGHT * 0.3), run_time=1.2)
        self.cue(48.5)
        self.fixed(note)
        self.play(Write(note), run_time=2.0)
        self.finish(52)

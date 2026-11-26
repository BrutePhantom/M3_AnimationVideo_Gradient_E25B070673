"""
Scene 3 - Visual Intuition   (nominal length 58 s)
Render:  manim -r 1920,1080 --fps 30 src/scene3_visual_intuition.py IntuitionScene
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa: E402,F401,F403


class IntuitionScene(Scene3D):
    def section(self, axes, fix_y, color, theta, label_tex, hold_until):
        """Show the cross-section y = 1 (fix_y=True) or x = 1 (fix_y=False),
        the curve it cuts out of the surface, and its tangent at P."""
        if fix_y:
            place = lambda t, z: axes.c2p(t, 1, z)  # noqa: E731
        else:
            place = lambda t, z: axes.c2p(1, t, z)  # noqa: E731

        plane = Surface(lambda u, v: place(u, v), u_range=[-2, 2], v_range=[0, 8],
                        resolution=(8, 8), fill_color=color, fill_opacity=0.18,
                        checkerboard_colors=False, stroke_width=0)
        # On this slice f = t^2 + 1 (since the other variable is fixed at 1)
        curve = ParametricFunction(lambda t: place(t, t ** 2 + 1),
                                   t_range=[-2, 2, 0.02], color=color, stroke_width=7)
        # tangent at t = 1 has slope 2 (so +-0.6 in t gives +-1.2 in z)
        tangent = Line3D(place(0.4, 0.8), place(1.6, 3.2), color=WHITE)
        label = MathTex(label_tex, font_size=36, color=color).to_corner(UL, buff=0.5)

        self.move_camera(phi=75 * DEGREES, theta=theta, run_time=1.6)
        self.play(FadeIn(plane), Create(curve), run_time=1.6)
        self.play(FadeIn(tangent), run_time=0.8)
        self.fixed(label)
        self.play(Write(label), run_time=1.4)
        self.cue(hold_until)
        self.play(FadeOut(plane), FadeOut(curve), FadeOut(tangent), FadeOut(label),
                  run_time=0.7)

    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-55 * DEGREES)
        axes = make_axes3d()
        surface = make_surface(axes)

        # ---- surface + axes (0 s)
        self.play(FadeIn(axes), FadeIn(surface), run_time=1.5)
        labels = add_axis_labels(self, axes)
        self.play(Write(labels), run_time=0.8)
        cap = self.caption("The surface  z = f(x, y)  and a chosen point P")

        # ---- the point P = (1, 1) and its height f(1, 1) = 2  (3 s)
        self.cue(3.0)
        P0 = axes.c2p(1, 1, 0)
        P2 = axes.c2p(1, 1, 2)
        dot0 = Dot3D(P0, radius=0.09, color=GREEN_PT)
        dot2 = Dot3D(P2, radius=0.09, color=GREEN_PT)
        drop = DashedLine(P0, P2, color=GREEN_PT)
        self.play(FadeIn(dot0), Create(drop), FadeIn(dot2), run_time=1.6)
        lab_p = self.label3d(MathTex(r"P=(1,1)", font_size=34, color=GREEN_PT),
                             axes.c2p(1.9, 0.5, 0))
        lab_h = self.label3d(MathTex(r"f(1,1)=2", font_size=34),
                             axes.c2p(0.0, 1.8, 2.9))
        self.play(Write(lab_p), Write(lab_h), run_time=1.2)

        # ---- cross-section 1: fix y = 1, vary x   (15.5 s)
        self.cue(15.5)
        cap = self.caption("Cross-section 1: fix y = 1 and vary x", old=cap)
        self.section(axes, True, ORANGE_X, -90 * DEGREES,
                     r"\text{slope}=\frac{\partial f}{\partial x}(1,1)=2", 22.0)

        # ---- cross-section 2: fix x = 1, vary y   (22.7 s)
        cap = self.caption("Cross-section 2: fix x = 1 and vary y", old=cap)
        self.section(axes, False, PINK_Y, 0 * DEGREES,
                     r"\text{slope}=\frac{\partial f}{\partial y}(1,1)=2", 29.0)
        self.move_camera(phi=62 * DEGREES, theta=-50 * DEGREES, run_time=1.8)

        # ---- many directions, compared by their rates of increase  (33.5 s)
        self.cue(33.5)
        cap = self.caption("Many directions from P: how fast does f increase?", old=cap)
        header = Tex(r"angle: climb rate $D_{\mathbf u}f$", font_size=28)
        header.to_corner(UR, buff=0.4)
        self.fixed(header)
        self.play(FadeIn(header), run_time=0.5)

        directions = [
            (0, ORANGE_X, r"0^\circ:\ \ 2"),
            (90, PINK_Y, r"90^\circ:\ \ 2"),
            (135, WHITE, r"135^\circ:\ \ 0"),
            (180, MUTED, r"180^\circ:\ -2"),
            (270, PURPLE_U, r"270^\circ:\ -2"),
        ]
        prev = header
        for angle, color, tex in directions:
            row = MathTex(tex, font_size=32, color=color)
            row.next_to(prev, DOWN, aligned_edge=LEFT, buff=0.22)
            arrow = tangent_arrow(axes, angle, color)
            self.fixed(row)
            self.play(FadeIn(arrow), Write(row), run_time=1.4)
            prev = row

        # ---- the gradient: largest rate of increase  (47 s)
        self.cue(47.0)
        grad_plane = Arrow3D(P0, axes.c2p(2, 2, 0), color=YELLOW_GRAD, thickness=0.03)
        grad_tan = tangent_arrow(axes, 45, YELLOW_GRAD, L=0.7, thickness=0.035)
        row45 = MathTex(r"45^\circ:\ 2\sqrt{2}\approx 2.83", font_size=34,
                        color=YELLOW_GRAD)
        row45.next_to(prev, DOWN, aligned_edge=LEFT, buff=0.3)
        lab_g = self.label3d(
            MathTex(r"\nabla f(1,1)=(2,2)", font_size=34, color=YELLOW_GRAD),
            axes.c2p(2.0, 2.5, 0))
        lab_s = self.label3d(
            Tex(r"(drawn at half length)", font_size=24, color=MUTED),
            axes.c2p(2.0, 3.0, 0))
        self.fixed(row45)
        self.play(FadeIn(grad_plane), FadeIn(grad_tan), Write(row45),
                  Write(lab_g), Write(lab_s), run_time=2.0)
        cap = self.caption("The gradient points where the climb rate is largest", old=cap)
        self.finish(58)

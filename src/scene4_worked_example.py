"""
Scene 4 - Worked Mathematical Example   (nominal length 128 s)
Render:  manim -r 1920,1080 --fps 30 src/scene4_worked_example.py WorkedExampleScene
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa: E402,F401,F403


class WorkedExampleScene(Scene2D):
    def construct(self):
        LEFT_W = 7.4  # width available for the derivation on the left

        def mt(s, size=36, color=WHITE):
            return fit(MathTex(s, font_size=size, color=color), LEFT_W)

        # ---- right-hand side: the xy-plane (1 graph unit = 1 screen unit)
        plane = NumberPlane(
            x_range=[-1, 4, 1], y_range=[-1, 4, 1], x_length=5.0, y_length=5.0,
            background_line_style={"stroke_color": MUTED, "stroke_opacity": 0.3,
                                   "stroke_width": 1},
            axis_config={"stroke_color": LIGHT, "stroke_width": 2},
        )
        plane.shift(RIGHT * 4.0 + DOWN * 0.3)
        plane.add_coordinates()
        ax_labels = plane.get_axis_labels(x_label="x", y_label="y")
        P_dot = Dot(plane.c2p(1, 1), color=GREEN_PT, radius=0.1)
        P_lab = MathTex(r"P=(1,1)", font_size=30, color=GREEN_PT)
        P_lab.next_to(P_dot, DR, buff=0.08)

        f_def = MathTex(r"f(x,y)=x^2+y^2", font_size=46).to_corner(UL, buff=0.5)
        self.play(Write(f_def), FadeIn(plane), FadeIn(ax_labels), run_time=2.0)
        self.play(FadeIn(P_dot), Write(P_lab), run_time=0.8)

        # ================= Stage A (4.7 - 37 s): the two partial derivatives
        px1 = mt(r"\frac{\partial f}{\partial x}=\frac{\partial}{\partial x}(x^2)"
                 r"+\frac{\partial}{\partial x}(y^2)", 38)
        pxn = fit(Tex(r"$y$ is treated as a constant, so "
                      r"$\frac{\partial}{\partial x}(y^2)=0$",
                      font_size=28, color=MUTED), LEFT_W)
        px2 = mt(r"=2x+0=2x", 40, ORANGE_X)
        py1 = mt(r"\frac{\partial f}{\partial y}=\frac{\partial}{\partial y}(x^2)"
                 r"+\frac{\partial}{\partial y}(y^2)", 38)
        pyn = fit(Tex(r"$x$ is treated as a constant, so "
                      r"$\frac{\partial}{\partial y}(x^2)=0$",
                      font_size=28, color=MUTED), LEFT_W)
        py2 = mt(r"=0+2y=2y", 40, PINK_Y)
        block_x = VGroup(px1, pxn, px2).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        block_y = VGroup(py1, pyn, py2).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        blocks = VGroup(block_x, block_y).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        blocks.next_to(f_def, DOWN, aligned_edge=LEFT, buff=0.5)

        self.cue(4.7)
        self.play(Write(px1), run_time=3.0)
        self.cue(10.0)
        self.play(FadeIn(pxn), run_time=1.0)
        self.cue(14.0)
        self.play(Write(px2), run_time=2.0)
        self.cue(22.7)
        self.play(Write(py1), run_time=3.0)
        self.cue(28.0)
        self.play(FadeIn(pyn), run_time=1.0)
        self.cue(32.0)
        self.play(Write(py2), run_time=2.0)

        # ================= Stage B (37.4 - 81 s): gradient, value at P, magnitude
        self.cue(37.0)
        self.play(FadeOut(blocks), run_time=0.6)

        g1 = mt(r"\nabla f(x,y)=\left(\frac{\partial f}{\partial x},\ "
                r"\frac{\partial f}{\partial y}\right)=(2x,\ 2y)", 36)
        g2 = mt(r"\nabla f(1,1)=(2\cdot 1,\ 2\cdot 1)=(2,\ 2)", 36, YELLOW_GRAD)
        g2n = Tex(r"the direction of steepest increase at $P$", font_size=30,
                  color=MUTED)
        g3a = mt(r"|\nabla f(1,1)|=\sqrt{2^2+2^2}", 36)
        g3b = mt(r"=\sqrt{4+4}=\sqrt{8}", 36)
        g3c = mt(r"=2\sqrt{2}\approx 2.83", 36, YELLOW_GRAD)
        lines = VGroup(g1, g2, g2n, g3a, g3b, g3c).arrange(DOWN, aligned_edge=LEFT,
                                                          buff=0.3)
        lines.next_to(f_def, DOWN, aligned_edge=LEFT, buff=0.6)

        # the gradient vector drawn at full length from P = (1,1) to (3,3)
        grad_arrow = Arrow(plane.c2p(1, 1), plane.c2p(3, 3), buff=0,
                           color=YELLOW_GRAD, stroke_width=6,
                           max_tip_length_to_length_ratio=0.15)
        grad_lab = MathTex(r"\nabla f(1,1)=(2,2)", font_size=30, color=YELLOW_GRAD)
        grad_lab.next_to(grad_arrow.get_end(), UL, buff=0.1)

        self.cue(37.4)
        self.play(Write(g1), run_time=3.0)
        self.cue(44.7)
        self.play(Write(g2), run_time=2.5)
        self.cue(55.3)
        self.play(GrowArrow(grad_arrow), Write(grad_lab), FadeIn(g2n), run_time=2.0)
        self.cue(62.3)
        self.play(Write(g3a), run_time=3.0)
        self.cue(67.0)
        self.play(Write(g3b), run_time=2.5)
        self.cue(72.0)
        self.play(Write(g3c), run_time=2.5)
        self.cue(76.0)
        box = SurroundingRectangle(g3c, color=YELLOW_GRAD, buff=0.12)
        self.play(Create(box), run_time=1.0)

        # ================= Stage C (81 - 128 s): directional derivative
        self.cue(81.0)
        self.play(FadeOut(VGroup(g1, g2, g2n, g3a, g3b, g3c, box, f_def)),
                  run_time=0.6)

        d1 = mt(r"D_{\mathbf u}f=\nabla f\cdot\mathbf u,\qquad |\mathbf u|=1", 36)
        d2 = mt(r"\mathbf u_1=\left(\tfrac{1}{\sqrt2},\tfrac{1}{\sqrt2}\right),\ \ "
                r"|\mathbf u_1|=\sqrt{\tfrac12+\tfrac12}=1", 32, ORANGE_X)
        d3 = mt(r"D_{\mathbf u_1}f=(2,2)\cdot\left(\tfrac{1}{\sqrt2},"
                r"\tfrac{1}{\sqrt2}\right)=\tfrac{4}{\sqrt2}=2\sqrt2", 32, ORANGE_X)
        d4 = mt(r"\mathbf u_2=(1,0):\ \ D_{\mathbf u_2}f=(2,2)\cdot(1,0)=2", 32,
                PURPLE_U)
        d5 = mt(r"2\sqrt2\approx 2.83\ >\ 2", 36, YELLOW_GRAD)
        d6 = mt(r"D_{\mathbf u}f=|\nabla f|\cos\theta=2\sqrt2\,\cos\theta", 36)
        d7 = Tex(r"largest when $\theta=0$: $\mathbf u$ points along $\nabla f$",
                 font_size=30, color=YELLOW_GRAD)
        dl = VGroup(d1, d2, d3, d4, d5, d6, d7).arrange(DOWN, aligned_edge=LEFT,
                                                        buff=0.3)
        if dl.height > 6.4:
            dl.scale_to_fit_height(6.4)
        dl.to_corner(UL, buff=0.5)

        # unit circle of all possible directions u around P, plus u1 and u2
        unit = plane.c2p(1, 0)[0] - plane.c2p(0, 0)[0]
        circle = DashedVMobject(
            Circle(radius=unit, color=MUTED, stroke_width=2).move_to(plane.c2p(1, 1)),
            num_dashes=48)
        circ_lab = Tex(r"all unit directions $\mathbf u$", font_size=24, color=MUTED)
        circ_lab.move_to(plane.c2p(3.0, 0.45))
        r = 1 / np.sqrt(2)
        u1_arrow = Arrow(plane.c2p(1, 1), plane.c2p(1 + r, 1 + r), buff=0,
                         color=ORANGE_X, stroke_width=7,
                         max_tip_length_to_length_ratio=0.3)
        u1_lab = MathTex(r"\mathbf u_1", font_size=30, color=ORANGE_X)
        u1_lab.next_to(u1_arrow.get_end(), DR, buff=0.05)
        u2_arrow = Arrow(plane.c2p(1, 1), plane.c2p(2, 1), buff=0, color=PURPLE_U,
                         stroke_width=7, max_tip_length_to_length_ratio=0.3)
        u2_lab = MathTex(r"\mathbf u_2", font_size=30, color=PURPLE_U)
        u2_lab.next_to(u2_arrow.get_end(), DOWN, buff=0.08)

        self.cue(81.7)
        self.play(Write(d1), Create(circle), FadeIn(circ_lab), run_time=2.5)
        self.cue(95.0)
        self.play(Write(d2), GrowArrow(u1_arrow), Write(u1_lab), run_time=2.5)
        self.cue(101.0)
        self.play(Write(d3), run_time=3.5)
        self.cue(108.8)
        self.play(Write(d4), GrowArrow(u2_arrow), Write(u2_lab), run_time=3.0)
        self.cue(118.0)
        self.play(Write(d5), run_time=1.5)
        self.cue(122.0)
        self.play(Write(d6), run_time=2.0)
        self.cue(125.0)
        self.play(FadeIn(d7), run_time=1.0)
        self.finish(128)

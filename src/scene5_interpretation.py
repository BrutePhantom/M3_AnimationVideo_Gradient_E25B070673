"""
Scene 5 - Geometric Interpretation   (nominal length 58 s)
Render:  manim -r 1920,1080 --fps 30 src/scene5_interpretation.py InterpretationScene
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa: E402,F401,F403


class InterpretationScene(Scene3D):
    def mathline(self, tex, old=None, size=32, width=12.5):
        """Equation pinned to the top of the screen; cross-fades from `old`."""
        new = fit(MathTex(tex, font_size=size), width).to_edge(UP, buff=0.35)
        self.add_fixed_in_frame_mobjects(new)
        anims = [FadeIn(new)]
        if old is not None:
            anims.insert(0, FadeOut(old))
        self.play(*anims, run_time=0.7)
        return new

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES)
        axes = make_axes3d(x_length=4.8, z_length=3.6)  # 1.2 screen units per unit
        surface = make_surface(axes)

        # contour circles x^2 + y^2 = c for c = 1, 2, 3, 4 (radius sqrt(c))
        radii = [1.0, np.sqrt(2), np.sqrt(3), 2.0]
        contours_3d = VGroup(*[
            ParametricFunction(
                lambda t, r=r: axes.c2p(r * np.cos(t), r * np.sin(t), r * r),
                t_range=[0, TAU, 0.05], color=LIGHT, stroke_width=5)
            for r in radii])
        contours_flat = VGroup(*[
            ParametricFunction(
                lambda t, r=r: axes.c2p(r * np.cos(t), r * np.sin(t), 0),
                t_range=[0, TAU, 0.05], color=LIGHT, stroke_width=5)
            for r in radii])
        plane = NumberPlane(
            x_range=[-2.5, 2.5, 1], y_range=[-2.5, 2.5, 1], x_length=6.0, y_length=6.0,
            background_line_style={"stroke_color": MUTED, "stroke_opacity": 0.3,
                                   "stroke_width": 1},
            axis_config={"stroke_color": LIGHT, "stroke_width": 2})
        plane.shift(axes.c2p(0, 0, 0))  # same depth as the flat contours
        plane.add_coordinates()
        ax_labels = plane.get_axis_labels(x_label="x", y_label="y")

        # ---- (0 s) the surface, then contour lines drawn at each height
        self.play(FadeIn(axes), FadeIn(surface), run_time=1.5)
        self.begin_ambient_camera_rotation(rate=0.04)
        self.cue(2.0)
        self.play(LaggedStart(*[Create(c) for c in contours_3d], lag_ratio=0.4),
                  run_time=3.5)

        # ---- (6.5 s) drop the contours onto the xy-plane, look from above
        self.cue(6.5)
        cap = self.caption("A contour joins all points where f has the same value")
        self.stop_ambient_camera_rotation()
        self.play(Transform(contours_3d, contours_flat), FadeOut(surface),
                  FadeOut(axes), FadeIn(plane), run_time=2.5)
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=2.0)

        level_labels = VGroup()
        for c, r in zip([1, 2, 3, 4], radii):
            ang = np.deg2rad(157.5)
            lab = MathTex(rf"f={c}", font_size=24, color=LIGHT)
            lab.move_to(axes.c2p(r * np.cos(ang), r * np.sin(ang), 0) + UP * 0.18)
            level_labels.add(lab)
        self.play(Write(level_labels), FadeIn(ax_labels), run_time=1.2)
        top = self.mathline(r"x^2+y^2=c\ \Rightarrow\ \text{circles of radius }\sqrt{c}"
                            r"\text{ centred at the origin}")

        # ---- (18 s) gradient vectors at several points: outward from the centre
        K = 0.3  # arrows are drawn at 0.3 of their true length
        pts = [(1, 0), (0, 1), (-1, 0), (0, -1),
               (1, 1), (-1, 1), (-1, -1), (1, -1),
               (2, 0), (0, 2), (-2, 0), (0, -2)]
        dots = VGroup(*[Dot(axes.c2p(x, y, 0), color=GREEN_PT, radius=0.06)
                        for x, y in pts])
        arrows = [
            Arrow(axes.c2p(x, y, 0),
                  axes.c2p(x + K * 2 * x, y + K * 2 * y, 0),
                  buff=0, color=YELLOW_GRAD, stroke_width=5,
                  max_tip_length_to_length_ratio=0.3)
            for x, y in pts]
        scale_note = Tex(r"arrows drawn at $0.3\times$ their true length",
                         font_size=22, color=MUTED).to_corner(DR, buff=0.3)
        self.cue(18.0)
        cap = self.caption("Gradient vectors point outward, away from the centre",
                           old=cap)
        self.fixed(scale_note)
        self.play(FadeIn(dots), LaggedStart(*[GrowArrow(a) for a in arrows],
                                            lag_ratio=0.12),
                  FadeIn(scale_note), run_time=4.5)

        # ---- (23.3 s) at P = (1,1): tangent to the contour and a right angle
        self.cue(23.3)
        cap = self.caption("The gradient is perpendicular to the contour", old=cap)
        g_hat = np.array([1.0, 1.0]) / np.sqrt(2)
        t_hat = np.array([-1.0, 1.0]) / np.sqrt(2)
        P = np.array([1.0, 1.0])

        def pt(v):
            return axes.c2p(v[0], v[1], 0)

        tangent = DashedLine(pt(P - 1.2 * t_hat), pt(P + 1.2 * t_hat),
                             color=WHITE, stroke_width=3)
        s = 0.18
        right_angle = VMobject(color=WHITE, stroke_width=3)
        right_angle.set_points_as_corners([pt(P + s * t_hat),
                                           pt(P + s * t_hat + s * g_hat),
                                           pt(P + s * g_hat)])
        big_P = Dot(pt(P), color=GREEN_PT, radius=0.1)
        lab_P = MathTex(r"P=(1,1)", font_size=26, color=GREEN_PT)
        lab_P.move_to(pt(P + np.array([0.55, -0.5])))
        lab_t = MathTex(r"\mathbf t", font_size=30)
        lab_t.next_to(pt(P + 1.2 * t_hat), UL, buff=0.05)
        lab_g = MathTex(r"\nabla f", font_size=30, color=YELLOW_GRAD)
        lab_g.next_to(pt(P + K * 2 * P), UR, buff=0.05)
        self.play(FadeIn(big_P), Create(tangent), Create(right_angle),
                  Write(lab_P), Write(lab_t), Write(lab_g), run_time=2.0)

        # ---- (31 s) why: no change along the contour => dot product is zero
        self.cue(31.0)
        top = self.mathline(
            r"\mathbf t=\left(-\tfrac{1}{\sqrt2},\ \tfrac{1}{\sqrt2}\right)"
            r"\ \text{is tangent to the contour at }P", old=top)
        self.cue(39.0)
        cap = self.caption("Moving along a contour does not change f", old=cap)
        top = self.mathline(
            r"\nabla f(1,1)\cdot\mathbf t=(2,2)\cdot\left(-\tfrac{1}{\sqrt2},"
            r"\tfrac{1}{\sqrt2}\right)=0", old=top, size=34)
        self.cue(44.5)
        cap = self.caption("So the gradient must be perpendicular to the contour",
                           old=cap, color=YELLOW_GRAD)

        # ---- (49.5 s) the three relationships
        self.cue(49.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
        summary = VGroup(
            Tex(r"Direction of $\nabla f$ $=$ direction of steepest increase",
                font_size=42),
            Tex(r"Magnitude $|\nabla f|$ $=$ maximum rate of increase", font_size=42),
            Tex(r"$\nabla f$ $\perp$ the level curve (where $\nabla f\neq 0$)",
                font_size=42),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(ORIGIN)
        for line, when in zip(summary, [50.4, 53.0, 55.6]):
            self.cue(when)
            self.fixed(line)
            self.play(FadeIn(line, shift=UP * 0.2), run_time=0.8)
        self.finish(58)

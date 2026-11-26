"""
Scene 1 - Hook / Context   (nominal length 38 s)
Render:  manim -r 1920,1080 --fps 30 src/scene1_hook.py HookScene
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa: E402,F401,F403


class HookScene(Scene3D):
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES)
        axes = make_axes3d()
        surface = make_surface(axes)

        # ---- opening frame: title, concept, student name and ID (0 - 3.6 s)
        card = VGroup(
            Text("Understanding the Gradient", font_size=54, weight=BOLD),
            Text("The Mathematics of Steepest Ascent", font_size=32, color=CYAN_SURF),
            Text("Linear Algebra and Calculus (M3)  |  Concept: Gradient",
                 font_size=24, color=MUTED),
            Text("Param Bhalodiya   |   E25B070673", font_size=24, color=MUTED),
        ).arrange(DOWN, buff=0.35)
        self.fixed(card)
        self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.cue(3.0)
        self.play(FadeOut(card), run_time=0.6)

        # ---- the mathematical landscape (3.6 s)
        self.play(FadeIn(axes), FadeIn(surface), run_time=2.0)
        self.begin_ambient_camera_rotation(rate=0.05)

        # a small green point walks up the surface and stops at P = (1, 1)
        x_start, y_start, x_end, y_end = -1.2, -0.4, 1.0, 1.0

        def on_surface(t):
            x = x_start + (x_end - x_start) * t
            y = y_start + (y_end - y_start) * t
            return axes.c2p(x, y, f_xy(x, y) + 0.08)  # tiny lift avoids z-fighting

        path = ParametricFunction(on_surface, t_range=[0, 1, 0.01],
                                  color=GREEN_PT, stroke_width=5)
        trail = path.copy()
        walker = Dot3D(on_surface(0), radius=0.1, color=GREEN_PT)
        self.add(walker)
        self.cue(6.0)
        self.play(Create(trail), MoveAlongPath(walker, path),
                  run_time=6.0, rate_func=linear)

        # ---- the guiding question
        question = Text("Which direction climbs fastest?", font_size=38)
        question.to_edge(UP, buff=0.5)
        self.cue(14.0)
        self.fixed(question)
        self.play(Write(question), run_time=1.5)
        self.stop_ambient_camera_rotation()
        self.move_camera(phi=62 * DEGREES, theta=-42 * DEGREES, run_time=1.5)

        # ---- several possible directions from the same point
        # Each arrow is a step of the same horizontal length; how steeply it
        # rises equals the directional derivative D_u f in that direction.
        directions = [(0, ORANGE_X), (90, PINK_Y), (135, WHITE),
                      (180, MUTED), (270, PURPLE_U)]
        arrows = [tangent_arrow(axes, a, c) for a, c in directions]
        self.cue(17.0)
        for arrow in arrows:
            self.play(FadeIn(arrow), run_time=0.8)
        cap = self.caption("Some directions climb faster than others")

        # ---- introduce the gradient (steepest direction is 45 degrees)
        self.cue(25.0)
        grad_arrow = tangent_arrow(axes, 45, YELLOW_GRAD, L=0.8, thickness=0.035)
        tip = axes.c2p(1 + 0.8 * np.cos(PI / 4), 1 + 0.8 * np.sin(PI / 4),
                       2 + 0.8 * dir_deriv(1, 1, PI / 4) + 0.9)
        grad_label = self.label3d(
            MathTex(r"\nabla f", font_size=48, color=YELLOW_GRAD), tip)
        self.play(FadeIn(grad_arrow), Write(grad_label), run_time=1.5)
        cap = self.caption("The gradient: the direction of steepest ascent", old=cap)

        self.cue(28.5)
        cap = self.caption("It also tells us how steep that climb is", old=cap)

        self.cue(35.5)
        cap = self.caption("Let's see how it works", old=cap, color=CYAN_SURF)
        self.finish(38)

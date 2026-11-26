"""
common.py - shared colours, maths helpers and base scene classes.
M3 Animation Project: Understanding the Gradient.

Colour code (identical in every scene):
    cyan   -> the surface z = f(x, y)
    yellow -> the gradient vector
    green  -> the selected point P = (1, 1)
    orange -> x-direction / partial derivative wrt x
    pink   -> y-direction / partial derivative wrt y
    white  -> equations and explanations
"""
import os
import numpy as np
from manim import *

# ----------------------------------------------------------------- colours
NAVY = "#0B1026"
CYAN_SURF = "#22D3EE"
CYAN_DARK = "#0E7490"
YELLOW_GRAD = "#FACC15"
GREEN_PT = "#4ADE80"
ORANGE_X = "#FB923C"
PINK_Y = "#F472B6"
PURPLE_U = "#A78BFA"
MUTED = "#94A3B8"
LIGHT = "#E2E8F0"

config.background_color = ManimColor(NAVY)

# Stretch (>1) or squeeze (<1) all the *waiting* time between animation beats.
# Set with the environment variable M3_PACE, e.g.  M3_PACE=1.1  (see README).
PACE = float(os.environ.get("M3_PACE", "1.0"))


# ------------------------------------------------------------------- maths
def f_xy(x, y):
    """The function used throughout the video: f(x, y) = x^2 + y^2."""
    return x ** 2 + y ** 2


def grad_f(x, y):
    """Gradient of f: (df/dx, df/dy) = (2x, 2y)."""
    return np.array([2.0 * x, 2.0 * y])


def dir_deriv(x, y, theta):
    """Directional derivative D_u f at (x, y) for u = (cos theta, sin theta)."""
    u = np.array([np.cos(theta), np.sin(theta)])
    return float(np.dot(grad_f(x, y), u))


# --------------------------------------------------------------- utilities
def fit(mob, max_width):
    """Scale a mobject down (never up) so it is at most max_width wide."""
    if mob.width > max_width:
        mob.scale_to_fit_width(max_width)
    return mob


def make_axes3d(x_length=5.0, z_length=4.0):
    """3D axes for x, y in [-2, 2] and z in [0, 8]."""
    return ThreeDAxes(
        x_range=[-2, 2, 1],
        y_range=[-2, 2, 1],
        z_range=[0, 8, 2],
        x_length=x_length,
        y_length=x_length,
        z_length=z_length,
        axis_config={"color": MUTED, "stroke_width": 2},
    )


def make_surface(axes, opacity=0.65):
    """The paraboloid z = x^2 + y^2 drawn on the given axes (cyan)."""
    return Surface(
        lambda u, v: axes.c2p(u, v, f_xy(u, v)),
        u_range=[-2, 2],
        v_range=[-2, 2],
        resolution=(24, 24),
        fill_opacity=opacity,
        checkerboard_colors=[CYAN_SURF, CYAN_DARK],
        stroke_color="#BAE6FD",
        stroke_width=0.3,
    )


def tangent_arrow(axes, theta_deg, color, L=0.6, thickness=0.02, x0=1.0, y0=1.0):
    """
    Arrow starting on the surface at P = (x0, y0, f(x0, y0)) that points in
    the direction u = (cos t, sin t) in the xy-plane and rises with slope
    D_u f.  It is a first-order (tangent-plane) step of horizontal length L,
    so its steepness is exactly the directional derivative.
    """
    th = np.deg2rad(theta_deg)
    rate = dir_deriv(x0, y0, th)
    z0 = f_xy(x0, y0)
    start = axes.c2p(x0, y0, z0)
    end = axes.c2p(x0 + L * np.cos(th), y0 + L * np.sin(th), z0 + L * rate)
    return Arrow3D(start, end, color=color, thickness=thickness,
                   height=0.25, base_radius=0.07)


def add_axis_labels(scene, axes):
    """x, y, z labels that always face the camera. Call right before a play()."""
    labels = VGroup(
        MathTex("x", font_size=34).move_to(axes.c2p(2.5, 0, 0)),
        MathTex("y", font_size=34).move_to(axes.c2p(0, 2.5, 0)),
        MathTex("z", font_size=34).move_to(axes.c2p(0, 0, 8.8)),
    )
    scene.add_fixed_orientation_mobjects(*labels)
    return labels


# ------------------------------------------------------------ base classes
class TimedMixin:
    """cue(t) waits until t seconds (x PACE) after the start of the scene,
    so every animation beat lines up with the narration script."""

    def cue(self, t):
        remaining = t * PACE - self.renderer.time
        if remaining > 1e-3:
            self.wait(remaining)

    def finish(self, total, fade=0.8):
        """Hold until `total` seconds, then fade everything out."""
        self.cue(total - fade)
        self.play(FadeOut(Group(*self.mobjects)), run_time=fade)


class Scene2D(TimedMixin, Scene):
    pass


class Scene3D(TimedMixin, ThreeDScene):
    # NOTE: add_fixed_* adds the mobject to the scene immediately, so these
    # helpers are always called directly before the play() that reveals them.
    def fixed(self, *mobs):
        """Pin 2D text to the screen (it does not rotate with the camera)."""
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else VGroup(*mobs)

    def label3d(self, mob, point):
        """A label at a 3D point that always faces the camera."""
        mob.move_to(point)
        self.add_fixed_orientation_mobjects(mob)
        return mob

    def caption(self, text, old=None, size=30, color=WHITE):
        """Bottom-of-screen caption; cross-fades from the previous one."""
        new = Text(text, font_size=size, color=color).to_edge(DOWN, buff=0.45)
        self.add_fixed_in_frame_mobjects(new)
        anims = [FadeIn(new)]
        if old is not None:
            anims.insert(0, FadeOut(old))
        self.play(*anims, run_time=0.6)
        return new

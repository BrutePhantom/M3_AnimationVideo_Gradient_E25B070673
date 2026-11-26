"""
Scene 6 - Summary and Credits   (nominal length 44 s)
Render:  manim -r 1920,1080 --fps 30 src/scene6_summary.py SummaryScene

EDIT THE CREDITS BLOCK (student name/ID, references, AI disclosure, music)
so that it states exactly what YOU used.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa: E402,F401,F403

# ------------------------------------------------------------ edit these
STUDENT_NAME = "Param Bhalodiya"
STUDENT_ID = "E25B070673"
REFERENCES = [
    "Stewart, J. - Calculus: Early Transcendentals - directional derivatives "
    "and the gradient vector",
    "Thomas' Calculus (Pearson) - gradient vectors and level curves",
    "Manim Community Edition documentation - docs.manim.community",
]
AI_DISCLOSURE = ("AI disclosure: Claude (Anthropic) helped draft the storyboard and "
                 "the Manim code; the narration was recorded by the student, "
                 "and the student checked all the mathematics.")
MUSIC_CREDIT = "Music: none used."


class SummaryScene(Scene2D):
    def construct(self):
        # ---- key takeaways (0 - 29 s)
        title = Text("Key Takeaways", font_size=46, weight=BOLD)
        title.to_edge(UP, buff=0.5)
        items = VGroup(
            Tex(r"\textbf{1.}\ The gradient is made of partial derivatives: "
                r"$\nabla f=\left(\frac{\partial f}{\partial x},"
                r"\frac{\partial f}{\partial y}\right)$", font_size=34),
            Tex(r"\textbf{2.}\ $\nabla f$ points in the direction of "
                r"\textbf{steepest increase}", font_size=34),
            Tex(r"\textbf{3.}\ $|\nabla f|$ is the \textbf{maximum rate of change}: "
                r"$|\nabla f(1,1)|=2\sqrt{2}$", font_size=34),
            Tex(r"Also: $\nabla f\perp$ level curves wherever $\nabla f\neq 0$",
                font_size=30, color=MUTED),
        )
        for it in items:
            fit(it, 12.0)
        items.arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(UP * 0.5)
        quote = VGroup(
            Text("Whenever you want to know which direction increases",
                 font_size=34, color=YELLOW_GRAD),
            Text("a function the fastest, follow the gradient.",
                 font_size=34, color=YELLOW_GRAD),
        ).arrange(DOWN, buff=0.15).move_to(DOWN * 2.9)

        self.play(Write(title), run_time=1.2)
        for item, when in zip(items, [3.0, 8.3, 12.0, 17.2]):
            self.cue(when)
            self.play(FadeIn(item, shift=RIGHT * 0.3), run_time=1.0)
        self.cue(22.5)
        self.play(Write(quote), run_time=3.0)

        # ---- closing frame: title, student, references, AI disclosure (30 s)
        self.cue(29.0)
        self.play(FadeOut(Group(title, items, quote)), run_time=0.8)

        head = Text("Understanding the Gradient - The Mathematics of Steepest Ascent",
                    font_size=34, weight=BOLD)
        fit(head, 12.5)
        who = Text(f"Student: {STUDENT_NAME}      Student ID: {STUDENT_ID}",
                   font_size=26, color=CYAN_SURF)
        course = Text("Linear Algebra and Calculus (M3)  |  Internal Assessment",
                      font_size=24, color=MUTED)
        refs_head = Text("References", font_size=26, weight=BOLD)
        refs = VGroup(*[fit(Text("• " + r, font_size=20, color=LIGHT), 12.0)
                        for r in REFERENCES]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        ai = fit(Text(AI_DISCLOSURE, font_size=20, color=LIGHT), 12.0)
        music = Text(MUSIC_CREDIT, font_size=20, color=LIGHT)

        head_block = VGroup(head, who, course).arrange(DOWN, buff=0.25)
        refs_block = VGroup(refs_head, refs, ai, music).arrange(
            DOWN, aligned_edge=LEFT, buff=0.3)
        credits = VGroup(head_block, refs_block).arrange(DOWN, buff=0.6)
        credits.move_to(ORIGIN)

        self.cue(30.0)
        self.play(FadeIn(head_block, shift=UP * 0.2), run_time=1.0)
        self.cue(32.0)
        self.play(FadeIn(refs_block), run_time=1.2)
        self.finish(44)

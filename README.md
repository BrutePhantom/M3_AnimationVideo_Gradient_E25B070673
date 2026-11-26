# Understanding the Gradient - The Mathematics of Steepest Ascent

**Course:** Linear Algebra and Calculus (M3) - Internal Assessment, Project Option 1 (Animation Video)
**Student:** Param Bhalodiya| **Student ID:** E25B070673
**Tool:** Manim Community Edition (Python)

**Learning objective:** By the end of the video, the viewer can explain what the gradient of f(x, y) is,
how the partial derivatives form it, why it points in the direction of steepest increase, and why it is
perpendicular to the contour lines, using the example f(x, y) = x^2 + y^2 at P = (1, 1).

## Status of this repository (read first)

- The Manim source, and maths check are complete.
- **The MP4 has NOT been rendered yet.** The environment this project was written in had no Manim and no internet, so
  the scene code was checked for syntax and logic but never run through Manim itself. You must render it
  (instructions below) and watch it once before submitting. If Manim reports an error, send the error text
  to Claude (or fix the named line) - it will be a small API detail.

## Folder structure

```
M3_Gradient_Animation/
├── video/gradient_animation.mp4      <- created by render_all.py
├── src/
│   ├── common.py                     colours, maths helpers, base classes
│   ├── scene1_hook.py ... scene6_summary.py
├── render_all.py                     render all scenes and join them
├── verify_math.py                    numerical check of every number in the video
├── README.md
└── requirements.txt
```

## Install

1. Python 3.9 or newer.
2. **FFmpeg** (`ffmpeg -version` must work) and a **LaTeX** distribution (MiKTeX on Windows, MacTeX on macOS,
   `texlive-full` or `texlive-latex-extra texlive-fonts-extra dvisvgm` on Linux). Manim needs LaTeX for equations.
3. Manim's system libraries: see https://docs.manim.community/en/stable/installation.html (Cairo and Pango on Linux/macOS).
4. `pip install -r requirements.txt`

No local setup? Google Colab works: in a notebook run
`!sudo apt-get install -y libcairo2-dev libpango1.0-dev ffmpeg texlive-latex-extra texlive-fonts-extra texlive-science dvisvgm`
then `!pip install manim`, upload this folder, and run `!python render_all.py`.

## Render

```bash
python verify_math.py                 # optional: prints PASS for every calculation in the video
python render_all.py --preview        # quick 480p check of all six scenes (a few minutes)
python render_all.py                  # final 1920x1080, 30 fps  -> video/gradient_animation.mp4
python render_all.py --only 4         # re-render one scene and re-join
```

Single scene by hand: `manim -r 1920,1080 --fps 30 src/scene3_visual_intuition.py IntuitionScene`

use `--preview` while you are checking things.

Colour code: cyan = surface, yellow = gradient, green = point P, orange/pink = x/y directions, white = equations.

## Mathematics used

Let \(f(x, y) = x^2 + y^2\).

- Partial derivatives: \(\frac{\partial f}{\partial x} = 2x\), \(\frac{\partial f}{\partial y} = 2y\)
- Gradient: \(\nabla f = (2x, 2y)\)
- At \((1, 1)\): \(\nabla f(1, 1) = (2, 2)\)
- Gradient magnitude: \(\|\nabla f(1, 1)\| = 2\sqrt{2}\)

**Directional Derivatives**

- \(D_{\mathbf{u}}f = \nabla f \cdot \mathbf{u} = \|\nabla f\|\cos(\theta)\)
- Maximum directional derivative: \(2\sqrt{2}\), when \(\theta = 0\) and \(\mathbf{u} = \left(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\right)\).
- For \(\mathbf{u} = (1, 0)\), \(D_{\mathbf{u}}f = 2\).

**Contours and Gradient**

- The contours \(x^2 + y^2 = c\) are circles.
- Along a contour, \(D_{\mathbf{t}}f = \nabla f \cdot \mathbf{t} = 0\), so the gradient is perpendicular to the contour.

**Visualization Note**

In the 3D and plane views, gradient arrows are drawn shorter than their true length when they would not fit on the screen. Each shortened arrow is labelled with its true magnitude.

## References and AI disclosure

- Stewart, J., *Calculus: Early Transcendentals* - directional derivatives and the gradient vector.
- *Thomas' Calculus* (Pearson) - gradient vectors and level curves.
- Manim Community Edition documentation, https://docs.manim.community
- AI tools: Claude (Anthropic) helped draft the storyboard, the maths verification script and the Manim code.
  The voice-over is recorded by the student. (Edit this to be accurate.)
- Music: https://youtu.be/mH_TbiuucEI?si=JZtxlciSoJc8QZqT.

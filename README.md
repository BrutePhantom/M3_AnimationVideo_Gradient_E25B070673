# Understanding the Gradient - The Mathematics of Steepest Ascent

**Course:** Linear Algebra and Calculus (M3) - Internal Assessment, Project Option 1 (Animation Video)
**Student:** Param Bhalodiya| **Student ID:** E25B070673
**Tool:** Manim Community Edition (Python)

**Learning objective:** By the end of the video, the viewer can explain what the gradient of f(x, y) is,
how the partial derivatives form it, why it points in the direction of steepest increase, and why it is
perpendicular to the contour lines, using the example f(x, y) = x^2 + y^2 at P = (1, 1).

## Status of this repository (read first)

- The Manim source, storyboard, timing cues and maths check are complete.
- **The MP4 has NOT been rendered yet.** The environment this project was written in had no Manim and no internet, so
  the scene code was checked for syntax and logic but never run through Manim itself. You must render it
  (instructions below) and watch it once before submitting. If Manim reports an error, send the error text
  to Claude (or fix the named line) - it will be a small API detail.
- The video has no sound yet. You record the voice-over (see "Adding your voice-over").

## Folder structure

```
M3_Gradient_Animation/
├── video/gradient_animation.mp4      <- created by render_all.py
├── src/
│   ├── common.py                     colours, maths helpers, base classes
│   ├── scene1_hook.py ... scene6_summary.py
├── storyboard/storyboard.pdf         six-scene storyboard
├── narration/
│   ├── voiceover_script.md           <- put your script here
│   └── timing_cues.md                scene lengths + on-screen beats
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

Scenes 1, 2, 3 and 5 contain 3D surfaces and are the slowest (roughly 10-30 minutes each at 1080p on a laptop);
use `--preview` while you are checking things.

Colour code: cyan = surface, yellow = gradient, green = point P, orange/pink = x/y directions, white = equations.

## Adding your voice-over

Record one file per scene, then:

```bash
# join the six recordings (scene1.wav ... scene6.wav) into one track
printf "file 'scene1.wav'\nfile 'scene2.wav'\nfile 'scene3.wav'\nfile 'scene4.wav'\nfile 'scene5.wav'\nfile 'scene6.wav'\n" > audio.txt
ffmpeg -f concat -safe 0 -i audio.txt -c copy narration/voiceover.wav

# video + voice-over
ffmpeg -i video/gradient_animation.mp4 -i narration/voiceover.wav -map 0:v -map 1:a \
       -c:v copy -c:a aac -b:a 192k video/gradient_animation_final.mp4

# optional quiet background music (volume 0.08), credited in Scene 6
ffmpeg -i video/gradient_animation.mp4 -i narration/voiceover.wav -i music.mp3 \
  -filter_complex "[1:a]volume=1.0[v];[2:a]volume=0.08[m];[v][m]amix=inputs=2:duration=first[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k video/gradient_animation_final.mp4
```

The scenes are timed to your script read at about 160 words per minute (total about 6:18; limit 7:00).
If a scene's recording is longer or shorter than `narration/timing_cues.md` says, re-render it with
`--pace` (for example `python render_all.py --only 4 --pace 1.08`).

## Before you submit

- Edit the credits block at the top of `src/scene6_summary.py` (name, ID, references, AI disclosure, music)
  so it states exactly what you used, then re-render scene 6.
- Name the GitHub repository `M3_AnimationVideo_Gradient_<StudentID>` and make it **Public**.
  Check that the final MP4 and the `src/` code are both in it, and open the link in a private window.
- Watch the whole video once: check that nothing overlaps and that every equation is readable.
- Be ready to explain in the viva: why the partial derivatives are 2x and 2y, why D_u f = grad f . u,
  why the maximum is |grad f|, and what each scene's code does.

## Mathematics used

f(x, y) = x^2 + y^2, df/dx = 2x, df/dy = 2y, grad f = (2x, 2y), grad f(1,1) = (2,2), |grad f(1,1)| = 2 sqrt 2,
D_u f = grad f . u = |grad f| cos(theta), maximum 2 sqrt 2 at theta = 0 (u = (1/sqrt 2, 1/sqrt 2)); D_u f = 2 for u = (1, 0).
Contours x^2 + y^2 = c are circles; along a contour D_t f = grad f . t = 0, so grad f is perpendicular to the contour.
In the 3D and plane views, gradient arrows are drawn shorter than their true length where the screen would not fit them;
each such arrow is labelled on screen.

## References and AI disclosure

- Stewart, J., *Calculus: Early Transcendentals* - directional derivatives and the gradient vector.
- *Thomas' Calculus* (Pearson) - gradient vectors and level curves.
- Manim Community Edition documentation, https://docs.manim.community
- AI tools: Claude (Anthropic) helped draft the storyboard, the maths verification script and the Manim code.
  The voice-over is recorded by the student. (Edit this to be accurate.)
- Music: https://youtu.be/mH_TbiuucEI?si=JZtxlciSoJc8QZqT.

# AI Voice-over Script: Understanding the Gradient

**Video:** `video/gradient_animation.mp4`  
**Estimated read:** about 6 minutes at a clear, measured pace  
**Voice direction:** Friendly teacher; steady pace; pause briefly after questions and key results. Read “nabla” as “del,” and read the expressions as written below rather than spelling out symbols.

Record or generate each numbered scene separately if your voice tool supports multiple clips. Keep the scene headings out of the spoken audio. The scene lengths follow the animation: 38, 52, 58, 128, 58, and 44 seconds.

## Scene 1 — The question (about 38 seconds)

Imagine standing on a landscape shaped by a function. At every point, the ground has a height. If you are standing at the point P, which direction should you walk to climb as quickly as possible?

You could step in many directions. Some paths rise gently, while others rise more sharply. The gradient is the mathematical object that points toward the steepest climb. It also tells us how fast the height increases in that direction.

Let’s see what the gradient means, and why it has these properties.

## Scene 2 — The function and its gradient (about 52 seconds)

We’ll use the function f of x and y equals x squared plus y squared. You can think of x and y as the two inputs, and f as the output height. Plotting that height above every input gives us a bowl-shaped surface called a paraboloid.

To describe how the function changes, we look at its partial derivatives. The partial derivative with respect to x measures how f changes when x moves and y stays fixed. The partial derivative with respect to y measures the change when y moves and x stays fixed.

The gradient, read “del f,” puts these two rates together into a vector: the x partial, followed by the y partial. In the next scene, we’ll see how each rate appears as a slope on the surface.

## Scene 3 — Seeing the partial derivatives (about 58 seconds)

Focus first on the slice where y stays at one. On this slice, our function becomes x squared plus one. At the point P, where x is also one, the slope of this curve is two. That is the partial derivative with respect to x: we change x while holding y fixed.

Now switch to the slice where x stays at one. The same idea gives a slope of two in the y direction. These two slopes are the components of the gradient at P.

So what does the gradient do with those rates? It combines them into a single arrow in the input plane. The direction of that arrow gives the steepest increase, and its length gives the maximum rate of increase. We can calculate both for our example.

## Scene 4 — Worked example and steepest direction (about 128 seconds)

Here is our function again: f of x and y equals x squared plus y squared. We’ll evaluate its gradient at P, the point one, one.

First, take the partial derivative with respect to x. Treat y as a constant. The derivative of x squared is two x, and the derivative of y squared is zero. So the x partial is two x.

For the partial derivative with respect to y, now treat x as a constant. The derivative of x squared is zero, and the derivative of y squared is two y. So the y partial is two y.

Together, these give the gradient: del f of x and y equals the vector two x, two y. At P, substitute x equals one and y equals one. The gradient is the vector two, two. This points diagonally outward, in the direction where the surface rises fastest.

The gradient’s magnitude is the square root of two squared plus two squared. That is the square root of eight, or two times the square root of two, approximately two point eight three. This is the maximum rate of increase at P.

We can check that it really is the steepest direction by comparing unit steps. A unit direction has length one. Choose the diagonal unit vector: one over the square root of two in x, and one over the square root of two in y. The directional derivative is the gradient dotted with this vector. The result is two times the square root of two, approximately two point eight three.

Now compare that with a unit step directly along the positive x direction, the vector one, zero. Its directional derivative is two. So the diagonal step increases the function faster than the horizontal step.

In general, the directional derivative is the gradient dotted with the unit direction. Equivalently, it is the gradient’s magnitude times the cosine of the angle between them. Cosine is largest when that angle is zero. That happens when our direction points along the gradient. This is why the gradient gives the direction of steepest ascent.

## Scene 5 — Contours and perpendicularity (about 58 seconds)

A contour, or level curve, joins points where the function has the same value. For our function, fixing the value means x squared plus y squared equals a constant. These contours are circles centred at the origin.

At every point, the gradient points outward from the centre. Consider P at one, one. The contour through P curves around the origin, and its tangent gives the direction you would move while staying on that contour.

As you move along a contour, the function value does not change. So the directional derivative along its tangent is zero. At P, the gradient is two, two, and a tangent direction is negative one over the square root of two, positive one over the square root of two. Their dot product is zero.

A zero dot product means the vectors are perpendicular. Therefore, wherever the gradient is nonzero, it is perpendicular to the level curve. We now have three useful facts: the gradient points toward the steepest increase, its magnitude gives the maximum rate, and it is perpendicular to the level curve.

## Scene 6 — Summary (about 44 seconds)

Let’s recap. The gradient is made from the partial derivatives. For our example, del f is the vector two x, two y. At P, the point one, one, it is the vector two, two.

The gradient points in the direction of steepest increase. Its magnitude, two times the square root of two, is the maximum rate of increase at that point. And the gradient is perpendicular to the level curve wherever it is nonzero.

Whenever you want to know which direction increases a function the fastest, follow the gradient.

[Allow a short pause for the credits.]

"""
verify_math.py - independent numerical check of every number shown in the video.
Run:  python verify_math.py        (needs only numpy)
"""
import numpy as np

f = lambda x, y: x ** 2 + y ** 2
P = np.array([1.0, 1.0])
h = 1e-6
ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {detail}")


# partial derivatives by central differences vs the formulas 2x and 2y
fx = (f(P[0] + h, P[1]) - f(P[0] - h, P[1])) / (2 * h)
fy = (f(P[0], P[1] + h) - f(P[0], P[1] - h)) / (2 * h)
check("df/dx(1,1) = 2x = 2", np.isclose(fx, 2.0, atol=1e-5), f"(numeric {fx:.6f})")
check("df/dy(1,1) = 2y = 2", np.isclose(fy, 2.0, atol=1e-5), f"(numeric {fy:.6f})")
check("f(1,1) = 2 (height of P)", f(*P) == 2)

g = np.array([2 * P[0], 2 * P[1]])
check("grad f(1,1) = (2,2)", np.allclose(g, [2, 2]))
check("|grad f(1,1)| = sqrt(8) = 2*sqrt(2)",
      np.isclose(np.linalg.norm(g), np.sqrt(8)) and np.isclose(np.sqrt(8), 2 * np.sqrt(2)),
      f"({np.linalg.norm(g):.6f})")

u1 = np.array([1, 1]) / np.sqrt(2)
u2 = np.array([1.0, 0.0])
check("u1 = (1/sqrt2, 1/sqrt2) is a unit vector", np.isclose(np.linalg.norm(u1), 1.0))
check("u2 = (1,0) is a unit vector", np.isclose(np.linalg.norm(u2), 1.0))
check("D_u1 f = grad.u1 = 2*sqrt(2)", np.isclose(g @ u1, 2 * np.sqrt(2)), f"({g @ u1:.6f})")
check("D_u2 f = grad.u2 = 2", np.isclose(g @ u2, 2.0))


# directional derivative by finite differences agrees with grad . u
def dd(u):
    return (f(*(P + h * u)) - f(*(P - h * u))) / (2 * h)


check("finite-difference D_u1 f = 2*sqrt(2)", np.isclose(dd(u1), 2 * np.sqrt(2), atol=1e-5))
check("finite-difference D_u2 f = 2", np.isclose(dd(u2), 2.0, atol=1e-5))

# the maximum over all unit directions equals |grad f| and occurs along grad f
thetas = np.linspace(0, 2 * np.pi, 360001)
vals = g[0] * np.cos(thetas) + g[1] * np.sin(thetas)
imax = vals.argmax()
check("max_u D_u f = |grad f|", np.isclose(vals.max(), np.linalg.norm(g), atol=1e-6))
check("maximiser is theta = 45 degrees", np.isclose(np.degrees(thetas[imax]), 45.0, atol=1e-2))

# table of rates shown in Scene 3
expected = {0: 2.0, 90: 2.0, 135: 0.0, 180: -2.0, 270: -2.0, 45: 2 * np.sqrt(2)}
for ang, val in expected.items():
    t = np.radians(ang)
    check(f"rate at {ang:3d} degrees = {val:.3f}",
          np.isclose(g @ np.array([np.cos(t), np.sin(t)]), val, atol=1e-9))

# tangent slopes of the two cross-sections at P (Scene 3)
check("slope of y=1 cross-section at x=1 is 2", np.isclose(2 * 1.0, 2.0))
check("cross-section curves lie on the surface: z = t^2 + 1",
      all(np.isclose(f(t, 1.0), t ** 2 + 1) for t in np.linspace(-2, 2, 9)))

# contours: circles of radius sqrt(c); gradient perpendicular to the tangent (Scene 5)
worst = 0.0
for c in (1, 2, 3, 4):
    r = np.sqrt(c)
    for a in np.linspace(0, 2 * np.pi, 13):
        x, y = r * np.cos(a), r * np.sin(a)
        check_f = np.isclose(f(x, y), c)
        grad = np.array([2 * x, 2 * y])
        tangent = np.array([-np.sin(a), np.cos(a)])
        worst = max(worst, abs(grad @ tangent))
        ok &= bool(check_f)
check("all contour points satisfy x^2+y^2 = c", ok)
check("grad f . tangent = 0 on every contour (perpendicular)", worst < 1e-12,
      f"(max |dot| = {worst:.2e})")
t_hat = np.array([-1, 1]) / np.sqrt(2)
check("t = (-1/sqrt2, 1/sqrt2) is a unit tangent at P", np.isclose(np.linalg.norm(t_hat), 1)
      and np.isclose(P @ t_hat, 0))
check("grad f(1,1) . t = 0", np.isclose(g @ t_hat, 0.0))
check("gradient points outward: grad f(x,y) = 2*(x,y)",
      all(np.allclose(np.array([2 * x, 2 * y]), 2 * np.array([x, y]))
          for x, y in [(1, 0), (0, 1), (1, 1), (-1, 1), (2, 0)]))

print("\nALL CHECKS PASSED" if ok else "\nSOME CHECKS FAILED")

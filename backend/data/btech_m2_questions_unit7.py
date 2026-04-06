UNIT_7_8_QUESTIONS = {
    "14-28": [
        {
            "question": "What is the modulus of the complex number z = 3 + 4i?",
            "options": ["5", "7", "25", "1"],
            "answer": 0,
            "explanation": "|z| = sqrt(3^2 + 4^2) = sqrt(9 + 16) = sqrt(25) = 5."
        },
        {
            "question": "Express e^(i*pi) in rectangular form.",
            "options": ["-1", "1", "i", "-i"],
            "answer": 0,
            "explanation": "By Euler's formula, e^(i*theta) = cos(theta) + i*sin(theta). So e^(i*pi) = cos(pi) + i*sin(pi) = -1 + 0i = -1."
        },
        {
            "question": "The argument of the complex number z = -1 + i is:",
            "options": ["pi/4", "3*pi/4", "-pi/4", "5*pi/4"],
            "answer": 1,
            "explanation": "z = -1 + i lies in the second quadrant. arg(z) = pi - arctan(1/1) = pi - pi/4 = 3*pi/4."
        },
        {
            "question": "If f(z) = u(x,y) + i*v(x,y) is a function of the complex variable z = x + iy, what are u and v called?",
            "options": ["Analytic components", "Real and imaginary parts", "Harmonic conjugates (when f is analytic)", "Complex derivatives"],
            "answer": 2,
            "explanation": "When f(z) is analytic, u and v are called harmonic conjugates. Both satisfy Laplace's equation and are related by the Cauchy-Riemann equations."
        },
        {
            "question": "What are the cube roots of unity?",
            "options": ["1, -1, i", "1, (-1+i*sqrt(3))/2, (-1-i*sqrt(3))/2", "1, i, -i", "1, -1/2, 1/2"],
            "answer": 1,
            "explanation": "The cube roots of unity are e^(2*pi*i*k/3) for k = 0, 1, 2. These are 1, e^(2*pi*i/3) = (-1+i*sqrt(3))/2, and e^(4*pi*i/3) = (-1-i*sqrt(3))/2."
        },
        {
            "question": "If z = r*e^(i*theta), what is z^n according to De Moivre's theorem?",
            "options": ["r^n * e^(i*theta)", "r * e^(i*n*theta)", "r^n * e^(i*n*theta)", "n*r * e^(i*theta)"],
            "answer": 2,
            "explanation": "De Moivre's theorem states (r*e^(i*theta))^n = r^n * e^(i*n*theta), or equivalently (cos(theta) + i*sin(theta))^n = cos(n*theta) + i*sin(n*theta)."
        },
        {
            "question": "The function f(z) = |z|^2 is:",
            "options": ["Analytic everywhere", "Analytic only at z = 0", "Differentiable everywhere but analytic nowhere", "Differentiable only at z = 0 but not analytic anywhere"],
            "answer": 3,
            "explanation": "f(z) = |z|^2 = x^2 + y^2 = z*conj(z). The Cauchy-Riemann equations du/dx = dv/dy and du/dy = -dv/dx give 2x = 0 and 2y = 0, satisfied only at the origin. Since it is differentiable at an isolated point, it is not analytic anywhere."
        },
        {
            "question": "Compute (1 + i)^8.",
            "options": ["16", "-16", "16i", "-16i"],
            "answer": 0,
            "explanation": "1 + i = sqrt(2)*e^(i*pi/4). So (1+i)^8 = (sqrt(2))^8 * e^(i*8*pi/4) = 16 * e^(i*2*pi) = 16 * 1 = 16."
        },
        {
            "question": "The mapping w = 1/z maps the circle |z| = 2 to:",
            "options": ["|w| = 2", "|w| = 1/2", "|w| = 4", "|w| = 1"],
            "answer": 1,
            "explanation": "If |z| = 2, then |w| = |1/z| = 1/|z| = 1/2. The inversion map w = 1/z maps a circle of radius R centered at the origin to a circle of radius 1/R centered at the origin."
        },
        {
            "question": "The principal value of log(-1) is:",
            "options": ["i*pi", "-i*pi", "1", "undefined"],
            "answer": 0,
            "explanation": "-1 = e^(i*pi), so Log(-1) = ln|-1| + i*Arg(-1) = ln(1) + i*pi = i*pi, where Arg denotes the principal argument in (-pi, pi]."
        }
    ],
    "14-29": [
        {
            "question": "The Cauchy-Riemann equations in Cartesian form are:",
            "options": ["du/dx = dv/dx and du/dy = dv/dy", "du/dx = dv/dy and du/dy = -dv/dx", "du/dx = -dv/dy and du/dy = dv/dx", "du/dx + dv/dy = 0 and du/dy + dv/dx = 0"],
            "answer": 1,
            "explanation": "For f(z) = u + iv to be analytic, the Cauchy-Riemann equations must hold: du/dx = dv/dy and du/dy = -dv/dx."
        },
        {
            "question": "If f(z) = z^2, verify it is analytic by checking: u = x^2 - y^2, v = 2xy. What is du/dx?",
            "options": ["2x", "2y", "-2y", "2xy"],
            "answer": 0,
            "explanation": "u = x^2 - y^2, so du/dx = 2x. Also dv/dy = d(2xy)/dy = 2x. Since du/dx = dv/dy = 2x and du/dy = -2y = -dv/dx, the C-R equations are satisfied."
        },
        {
            "question": "A function f(z) is said to be analytic in a domain D if:",
            "options": ["It is continuous in D", "It is differentiable at every point of D", "It is bounded in D", "It has no zeros in D"],
            "answer": 1,
            "explanation": "A function f(z) is analytic (holomorphic) in a domain D if it is differentiable at every point of D. Analyticity is differentiability throughout an open set."
        },
        {
            "question": "If u = e^x * cos(y) is the real part of an analytic function, find the imaginary part v.",
            "options": ["e^x * sin(y)", "-e^x * sin(y)", "e^x * cos(y)", "e^y * sin(x)"],
            "answer": 0,
            "explanation": "From C-R equations: dv/dy = du/dx = e^x*cos(y), so v = e^x*sin(y) + g(x). Also dv/dx = -du/dy = e^x*sin(y), which gives v = e^x*sin(y) + c. Hence v = e^x*sin(y) (up to a constant)."
        },
        {
            "question": "Which of the following functions is NOT analytic anywhere?",
            "options": ["f(z) = z^3", "f(z) = e^z", "f(z) = conj(z)", "f(z) = sin(z)"],
            "answer": 2,
            "explanation": "f(z) = conj(z) = x - iy, so u = x, v = -y. Check C-R: du/dx = 1 but dv/dy = -1. Since 1 != -1, the C-R equations fail everywhere, so conj(z) is nowhere analytic."
        },
        {
            "question": "The Cauchy-Riemann equations in polar form (z = r*e^(i*theta)) are:",
            "options": ["du/dr = (1/r)*dv/dtheta and dv/dr = -(1/r)*du/dtheta", "du/dr = dv/dtheta and dv/dr = -du/dtheta", "r*du/dr = dv/dtheta and r*dv/dr = du/dtheta", "du/dtheta = r*dv/dr and dv/dtheta = -r*du/dr"],
            "answer": 0,
            "explanation": "In polar coordinates, the C-R equations become du/dr = (1/r)*dv/dtheta and dv/dr = -(1/r)*du/dtheta."
        },
        {
            "question": "An entire function is defined as a function that is analytic:",
            "options": ["Only at the origin", "On the real axis only", "In the entire complex plane", "Everywhere except at isolated points"],
            "answer": 2,
            "explanation": "An entire function is analytic everywhere in the complex plane C. Examples include polynomials, e^z, sin(z), cos(z)."
        },
        {
            "question": "If f(z) is analytic and f'(z) = 0 everywhere in a domain D, then f(z) is:",
            "options": ["A polynomial", "A constant", "Zero", "Undefined"],
            "answer": 1,
            "explanation": "If f'(z) = 0 for all z in a connected domain D, then f(z) must be constant. This follows from the Cauchy-Riemann equations: du/dx = du/dy = dv/dx = dv/dy = 0."
        },
        {
            "question": "Given u(x,y) = x^3 - 3xy^2, is u harmonic? If so, find the harmonic conjugate v.",
            "options": ["Not harmonic", "v = 3x^2y - y^3", "v = x^3 + y^3", "v = 3xy^2 - x^3"],
            "answer": 1,
            "explanation": "d^2u/dx^2 = 6x, d^2u/dy^2 = -6x. Laplacian = 6x + (-6x) = 0, so u is harmonic. Using C-R: dv/dy = du/dx = 3x^2 - 3y^2 => v = 3x^2y - y^3 + g(x). dv/dx = 6xy + g'(x) = -du/dy = 6xy, so g'(x) = 0. Hence v = 3x^2y - y^3."
        },
        {
            "question": "The function f(z) = z * conj(z) satisfies the Cauchy-Riemann equations at:",
            "options": ["All points", "No points", "Only at z = 0", "Only on the real axis"],
            "answer": 2,
            "explanation": "f(z) = z*conj(z) = |z|^2 = x^2 + y^2. So u = x^2 + y^2, v = 0. C-R: du/dx = 2x = dv/dy = 0 gives x = 0, and du/dy = 2y = -dv/dx = 0 gives y = 0. C-R hold only at the origin z = 0."
        }
    ],
    "14-30": [
        {
            "question": "A mapping w = f(z) is conformal at a point z0 if:",
            "options": ["f(z0) = 0", "f'(z0) != 0 and f is analytic at z0", "f is continuous at z0", "f maps circles to circles"],
            "answer": 1,
            "explanation": "A mapping by an analytic function is conformal (angle-preserving and sense-preserving) at every point where the derivative is non-zero."
        },
        {
            "question": "The bilinear (Mobius) transformation has the general form:",
            "options": ["w = az + b", "w = (az + b)/(cz + d) with ad - bc != 0", "w = z^2 + c", "w = e^z"],
            "answer": 1,
            "explanation": "A Mobius transformation is w = (az + b)/(cz + d) where a, b, c, d are complex constants with ad - bc != 0 to ensure the map is non-degenerate."
        },
        {
            "question": "The mapping w = z^2 maps the first quadrant of the z-plane onto:",
            "options": ["The first quadrant of the w-plane", "The upper half of the w-plane", "The entire w-plane", "The right half of the w-plane"],
            "answer": 1,
            "explanation": "If z = r*e^(i*theta) with 0 < theta < pi/2 (first quadrant), then w = r^2*e^(i*2*theta) with 0 < 2*theta < pi, which is the upper half-plane."
        },
        {
            "question": "Under the Joukowski transformation w = z + 1/z, a circle |z| = R (R > 1) maps to:",
            "options": ["A circle", "An ellipse", "A straight line", "A parabola"],
            "answer": 1,
            "explanation": "For |z| = R with R > 1, substituting z = R*e^(i*theta): w = (R + 1/R)*cos(theta) + i*(R - 1/R)*sin(theta). This parametrizes an ellipse with semi-axes a = R + 1/R and b = R - 1/R."
        },
        {
            "question": "The fixed points of the transformation w = (2z + 3)/(z + 2) are:",
            "options": ["z = 3 and z = -1", "z = sqrt(3) and z = -sqrt(3)", "z = 1 and z = -3", "z = 0 and z = 1"],
            "answer": 1,
            "explanation": "Fixed points satisfy z = (2z + 3)/(z + 2), so z(z + 2) = 2z + 3, giving z^2 + 2z = 2z + 3, hence z^2 = 3. Thus z = sqrt(3) and z = -sqrt(3)."
        },
        {
            "question": "The mapping w = e^z transforms horizontal lines y = c in the z-plane to:",
            "options": ["Horizontal lines in the w-plane", "Vertical lines in the w-plane", "Rays from the origin in the w-plane", "Circles centered at the origin in the w-plane"],
            "answer": 2,
            "explanation": "If z = x + ic, then w = e^x * e^(ic) = e^x*(cos(c) + i*sin(c)). As x varies, this traces a ray from the origin at angle c to the positive real axis."
        },
        {
            "question": "A conformal mapping preserves:",
            "options": ["Distances between points", "Areas of regions", "Angles between curves at their point of intersection", "Lengths of curves"],
            "answer": 2,
            "explanation": "A conformal mapping preserves angles between curves at their intersection point, both in magnitude and sense (orientation). It does not in general preserve distances, areas, or lengths."
        },
        {
            "question": "How many points determine a unique Mobius transformation?",
            "options": ["2", "3", "4", "Infinitely many"],
            "answer": 1,
            "explanation": "A Mobius transformation has three independent complex parameters (since we can normalize ad - bc = 1). Three distinct point correspondences z1->w1, z2->w2, z3->w3 uniquely determine the transformation."
        },
        {
            "question": "The critical points of the mapping w = z^2 (where the mapping is NOT conformal) are:",
            "options": ["z = 1", "z = -1", "z = 0", "z = i"],
            "answer": 2,
            "explanation": "w = z^2 gives dw/dz = 2z. The derivative is zero at z = 0, so the mapping fails to be conformal there. At z = 0, angles are doubled by the squaring map."
        },
        {
            "question": "The cross-ratio (z1, z2; z3, z4) is invariant under:",
            "options": ["Translation only", "Rotation only", "Any Mobius transformation", "Only the identity map"],
            "answer": 2,
            "explanation": "The cross-ratio (z1-z3)(z2-z4)/((z1-z4)(z2-z3)) is preserved by all Mobius transformations. This is a fundamental invariant of the Mobius group."
        }
    ],
    "14-31": [
        {
            "question": "Cauchy's integral theorem states that if f(z) is analytic inside and on a simple closed contour C, then:",
            "options": ["int_C f(z) dz = 2*pi*i", "int_C f(z) dz = 0", "int_C f(z) dz = f(0)", "int_C f(z) dz = f'(0)"],
            "answer": 1,
            "explanation": "Cauchy's theorem: If f(z) is analytic everywhere inside and on a simple closed contour C, then int_C f(z) dz = 0."
        },
        {
            "question": "Evaluate int_C (1/z) dz where C is the unit circle |z| = 1 traversed counterclockwise.",
            "options": ["0", "2*pi*i", "pi*i", "-2*pi*i"],
            "answer": 1,
            "explanation": "By Cauchy's integral formula with f(z) = 1 (a constant) and z0 = 0: int_C 1/z dz = int_C f(z)/(z-0) dz = 2*pi*i*f(0) = 2*pi*i. Alternatively, parametrize z = e^(it), dz = i*e^(it) dt, and integrate from 0 to 2*pi."
        },
        {
            "question": "Cauchy's integral formula gives f(z0) for an analytic function as:",
            "options": ["f(z0) = (1/(2*pi*i)) * int_C f(z)/(z - z0) dz", "f(z0) = int_C f(z) dz", "f(z0) = (1/(pi*i)) * int_C f(z)/(z - z0)^2 dz", "f(z0) = (1/(2*pi)) * int_C f(z) dz"],
            "answer": 0,
            "explanation": "Cauchy's integral formula: f(z0) = (1/(2*pi*i)) * int_C f(z)/(z - z0) dz, where C encloses z0 and f is analytic inside and on C."
        },
        {
            "question": "Evaluate int_C e^z/(z - 1) dz where C is the circle |z| = 2.",
            "options": ["0", "2*pi*i*e", "pi*i*e", "2*pi*i"],
            "answer": 1,
            "explanation": "The singularity z = 1 lies inside |z| = 2. By Cauchy's integral formula with f(z) = e^z and z0 = 1: int_C e^z/(z-1) dz = 2*pi*i*f(1) = 2*pi*i*e."
        },
        {
            "question": "If C is the circle |z| = 1 and f(z) = z^3, what is int_C f(z) dz?",
            "options": ["0", "2*pi*i", "pi*i", "1"],
            "answer": 0,
            "explanation": "f(z) = z^3 is entire (analytic everywhere). By Cauchy's theorem, the integral of an analytic function over a closed contour is zero."
        },
        {
            "question": "The generalized Cauchy integral formula for the n-th derivative is:",
            "options": ["f^(n)(z0) = (n!/(2*pi*i)) * int_C f(z)/(z - z0)^(n+1) dz", "f^(n)(z0) = (1/(2*pi*i)) * int_C f(z)/(z - z0)^n dz", "f^(n)(z0) = (2*pi*i/n!) * int_C f(z)/(z - z0)^(n+1) dz", "f^(n)(z0) = int_C f^(n)(z)/(z - z0) dz"],
            "answer": 0,
            "explanation": "The generalized formula is f^(n)(z0) = (n!/(2*pi*i)) * int_C f(z)/(z - z0)^(n+1) dz. This shows that all derivatives of an analytic function can be expressed as contour integrals."
        },
        {
            "question": "Evaluate int_C sin(z)/z^3 dz where C is the unit circle.",
            "options": ["0", "-pi*i", "pi*i", "2*pi*i"],
            "answer": 0,
            "explanation": "Using the generalized Cauchy formula: int_C f(z)/(z-0)^3 dz = (2*pi*i/2!)*f''(0) where f(z) = sin(z). f'(z) = cos(z), f''(z) = -sin(z), f''(0) = 0. So the integral = (2*pi*i/2)*0 = 0."
        },
        {
            "question": "Evaluate int_C cos(z)/(z - pi/2)^2 dz where C is the circle |z - pi/2| = 1.",
            "options": ["0", "-2*pi*i", "2*pi*i", "pi*i"],
            "answer": 1,
            "explanation": "By the generalized Cauchy formula with n = 1: int_C f(z)/(z - z0)^2 dz = 2*pi*i*f'(z0) where f(z) = cos(z), z0 = pi/2. f'(z) = -sin(z), f'(pi/2) = -1. So the integral = 2*pi*i*(-1) = -2*pi*i."
        },
        {
            "question": "Cauchy's inequality states that if f is analytic inside and on |z - z0| = R with |f(z)| <= M on the circle, then:",
            "options": ["|f^(n)(z0)| <= M*R^n/n!", "|f^(n)(z0)| <= n!*M/R^n", "|f^(n)(z0)| <= M/R", "|f^(n)(z0)| <= M*n!*R^n"],
            "answer": 1,
            "explanation": "Cauchy's inequality: |f^(n)(z0)| <= n!*M/R^n. This is derived directly from the generalized Cauchy integral formula by taking absolute values and bounding."
        },
        {
            "question": "Liouville's theorem states that every bounded entire function is:",
            "options": ["Zero", "A constant", "A polynomial", "Periodic"],
            "answer": 1,
            "explanation": "Liouville's theorem: If f(z) is entire (analytic on all of C) and bounded, then f is constant. This follows from Cauchy's inequality for f'(z0) with R -> infinity."
        }
    ],
    "14-32": [
        {
            "question": "The Taylor series of e^z about z = 0 is:",
            "options": ["sum_{n=0}^{inf} z^n", "sum_{n=0}^{inf} z^n/n!", "sum_{n=1}^{inf} z^n/n", "sum_{n=0}^{inf} (-1)^n * z^n/n!"],
            "answer": 1,
            "explanation": "e^z = sum_{n=0}^{inf} z^n/n! = 1 + z + z^2/2! + z^3/3! + ... This converges for all z in C."
        },
        {
            "question": "The Taylor series of f(z) about z = z0 converges in the largest disk centered at z0 that:",
            "options": ["Has radius 1", "Contains no zeros of f", "Contains no singularity of f", "Is contained in the real axis"],
            "answer": 2,
            "explanation": "The Taylor series converges in the largest open disk centered at z0 that lies entirely within the domain of analyticity of f. The radius of convergence equals the distance from z0 to the nearest singularity."
        },
        {
            "question": "Find the Laurent series of f(z) = 1/(z(z-1)) about z = 0 in the region 0 < |z| < 1.",
            "options": ["-1/z - 1 - z - z^2 - ...", "1/z + 1 + z + z^2 + ...", "-1/z + 1 - z + z^2 - ...", "1/z - 1 + z - z^2 + ..."],
            "answer": 0,
            "explanation": "Using partial fractions: 1/(z(z-1)) = -1/z + 1/(z-1) = -1/z - 1/(1-z). For |z| < 1: 1/(1-z) = 1 + z + z^2 + ... So f(z) = -1/z - (1 + z + z^2 + ...) = -1/z - 1 - z - z^2 - ..."
        },
        {
            "question": "A Laurent series that has no terms with negative powers of (z - z0) is actually a:",
            "options": ["Fourier series", "Taylor series", "Maclaurin series only", "Power series with no constant term"],
            "answer": 1,
            "explanation": "If the Laurent series has no negative powers (the principal part is zero), it reduces to sum_{n=0}^{inf} a_n*(z - z0)^n, which is a Taylor series."
        },
        {
            "question": "The principal part of a Laurent series refers to:",
            "options": ["The terms with non-negative powers", "The terms with negative powers of (z - z0)", "The constant term only", "The first term of the series"],
            "answer": 1,
            "explanation": "The Laurent series is sum_{n=-inf}^{inf} a_n*(z-z0)^n. The principal part consists of the terms with negative powers: sum_{n=1}^{inf} a_{-n}*(z-z0)^{-n}. The analytic part has non-negative powers."
        },
        {
            "question": "Find the Laurent series of f(z) = e^(1/z) about z = 0.",
            "options": ["1 + 1/z + 1/(2*z^2) + 1/(6*z^3) + ...", "1 + z + z^2/2 + z^3/6 + ...", "1/z + 1/z^2 + 1/z^3 + ...", "1 - 1/z + 1/(2*z^2) - 1/(6*z^3) + ..."],
            "answer": 0,
            "explanation": "Replace z by 1/z in the Taylor series e^w = sum w^n/n!: e^(1/z) = sum_{n=0}^{inf} (1/z)^n/n! = 1 + 1/z + 1/(2!*z^2) + 1/(3!*z^3) + ... This has infinitely many negative powers."
        },
        {
            "question": "The coefficient a_{-1} in the Laurent series expansion of f(z) about an isolated singularity z0 is called:",
            "options": ["The pole order", "The residue of f at z0", "The principal value", "The essential coefficient"],
            "answer": 1,
            "explanation": "The coefficient a_{-1} in the Laurent expansion f(z) = sum a_n*(z-z0)^n is called the residue of f at z0, denoted Res(f, z0). It plays a central role in the residue theorem."
        },
        {
            "question": "What is the radius of convergence of the Taylor series of f(z) = 1/(1 + z^2) about z = 0?",
            "options": ["1", "2", "infinity", "1/2"],
            "answer": 0,
            "explanation": "The singularities of f(z) = 1/(1+z^2) are at z = +/-i. The distance from z = 0 to the nearest singularity is |i| = 1. So the radius of convergence is 1."
        },
        {
            "question": "The Laurent expansion of f(z) = 1/((z-1)(z-2)) valid for 1 < |z| < 2 is obtained by:",
            "options": ["Expanding both factors for |z| > 2", "Expanding 1/(z-1) for |z| > 1 and 1/(z-2) for |z| < 2", "Expanding both factors for |z| < 1", "Using Taylor series only"],
            "answer": 1,
            "explanation": "In the annulus 1 < |z| < 2, we need 1/(z-1) expanded for |z| > 1 (as a series in 1/z) and 1/(z-2) expanded for |z| < 2 (as a series in z/2). Different annular regions require different expansions."
        },
        {
            "question": "The Taylor series of sin(z) about z = 0 contains:",
            "options": ["Only even powers of z", "Only odd powers of z", "Both even and odd powers", "Only the linear term"],
            "answer": 1,
            "explanation": "sin(z) = z - z^3/3! + z^5/5! - z^7/7! + ... = sum_{n=0}^{inf} (-1)^n * z^(2n+1)/(2n+1)!. Since sin is an odd function, only odd powers of z appear."
        }
    ],
    "14-33": [
        {
            "question": "A point z0 is called an isolated singularity of f(z) if:",
            "options": ["f is not defined at z0", "f is not analytic at z0 but is analytic in some punctured disk 0 < |z - z0| < R", "f has a zero at z0", "f is continuous but not differentiable at z0"],
            "answer": 1,
            "explanation": "An isolated singularity is a point z0 where f is not analytic, but there exists R > 0 such that f is analytic in the punctured disk 0 < |z - z0| < R (no other singularities nearby)."
        },
        {
            "question": "Classify the singularity of f(z) = sin(z)/z at z = 0.",
            "options": ["Pole of order 1", "Essential singularity", "Removable singularity", "Branch point"],
            "answer": 2,
            "explanation": "sin(z)/z = (z - z^3/3! + z^5/5! - ...)/z = 1 - z^2/3! + z^4/5! - ... The Laurent series has no negative powers, so z = 0 is a removable singularity. We can define f(0) = 1 to make f entire."
        },
        {
            "question": "The function f(z) = 1/(z - 1)^3 has at z = 1:",
            "options": ["A removable singularity", "A simple pole", "A pole of order 3", "An essential singularity"],
            "answer": 2,
            "explanation": "f(z) = (z-1)^{-3}. The Laurent series about z = 1 is just a_{-3}*(z-1)^{-3} with a_{-3} = 1. The highest negative power is -3, so z = 1 is a pole of order 3."
        },
        {
            "question": "The function f(z) = e^(1/z) has at z = 0:",
            "options": ["A removable singularity", "A pole of order 1", "A pole of order 2", "An essential singularity"],
            "answer": 3,
            "explanation": "e^(1/z) = 1 + 1/z + 1/(2!z^2) + 1/(3!z^3) + ... has infinitely many terms with negative powers. By definition, when the principal part of the Laurent series has infinitely many terms, the singularity is essential."
        },
        {
            "question": "According to the Casorati-Weierstrass theorem, near an essential singularity z0, the function f(z):",
            "options": ["Tends to infinity", "Tends to zero", "Comes arbitrarily close to every complex value", "Is bounded"],
            "answer": 2,
            "explanation": "The Casorati-Weierstrass theorem: In every neighborhood of an essential singularity, f(z) comes arbitrarily close to every complex number. The stronger Picard theorem says f actually takes every value, with at most one exception."
        },
        {
            "question": "Classify the singularity of f(z) = (z^2 - 1)/(z - 1) at z = 1.",
            "options": ["Pole of order 1", "Essential singularity", "Removable singularity", "Not a singularity"],
            "answer": 2,
            "explanation": "f(z) = (z-1)(z+1)/(z-1) = z+1 for z != 1. The limit as z->1 exists and equals 2. So z = 1 is a removable singularity; defining f(1) = 2 makes f analytic."
        },
        {
            "question": "The function f(z) = 1/(z^2 + 1) has singularities at:",
            "options": ["z = 1 and z = -1", "z = i and z = -i", "z = 0 only", "z = 1 only"],
            "answer": 1,
            "explanation": "z^2 + 1 = 0 gives z^2 = -1, so z = i and z = -i. These are simple poles (poles of order 1) since z^2 + 1 = (z - i)(z + i) and each factor vanishes to first order."
        },
        {
            "question": "At a pole of order m, the function f(z) satisfies:",
            "options": ["lim_{z->z0} f(z) = 0", "lim_{z->z0} |f(z)| = infinity", "lim_{z->z0} f(z) exists and is finite", "f(z) oscillates near z0"],
            "answer": 1,
            "explanation": "At a pole of order m, f(z) = g(z)/(z - z0)^m where g is analytic and g(z0) != 0. As z -> z0, the denominator -> 0 while the numerator -> g(z0) != 0, so |f(z)| -> infinity."
        },
        {
            "question": "The function f(z) = z*sin(1/z) has at z = 0:",
            "options": ["A removable singularity", "A simple pole", "A pole of order 2", "An essential singularity"],
            "answer": 3,
            "explanation": "sin(1/z) = 1/z - 1/(3!z^3) + 1/(5!z^5) - ..., so z*sin(1/z) = 1 - 1/(3!z^2) + 1/(5!z^4) - ... The principal part has infinitely many terms, so z = 0 is an essential singularity."
        },
        {
            "question": "If f(z) has a pole of order m at z0, then (z - z0)^m * f(z) has at z0:",
            "options": ["A pole of order 2m", "An essential singularity", "A removable singularity (with non-zero limit)", "A zero of order m"],
            "answer": 2,
            "explanation": "If f has a pole of order m at z0, then f(z) = a_{-m}/(z-z0)^m + ... + a_{-1}/(z-z0) + analytic part. Multiplying by (z-z0)^m gives a function analytic at z0 with value a_{-m} != 0. So z0 is a removable singularity."
        }
    ],
    "14-34": [
        {
            "question": "The residue theorem states that if f is analytic inside and on C except at isolated singularities z1, ..., zn inside C, then int_C f(z) dz equals:",
            "options": ["sum of residues", "2*pi*i times the sum of residues", "pi*i times the sum of residues", "The sum of Laurent coefficients"],
            "answer": 1,
            "explanation": "The Residue Theorem: int_C f(z) dz = 2*pi*i * sum_{k=1}^{n} Res(f, z_k), where the sum is over all singularities enclosed by C."
        },
        {
            "question": "Find the residue of f(z) = 1/(z^2 + 1) at z = i.",
            "options": ["1/(2i)", "-1/(2i)", "i/2", "1"],
            "answer": 0,
            "explanation": "f(z) = 1/((z-i)(z+i)). At the simple pole z = i: Res(f, i) = lim_{z->i} (z-i)*f(z) = lim_{z->i} 1/(z+i) = 1/(2i)."
        },
        {
            "question": "If f(z) has a simple pole at z0, the residue is given by:",
            "options": ["lim_{z->z0} f(z)", "lim_{z->z0} (z - z0)*f(z)", "lim_{z->z0} (z - z0)^2*f(z)", "f'(z0)"],
            "answer": 1,
            "explanation": "For a simple pole (order 1) at z0: Res(f, z0) = lim_{z->z0} (z - z0)*f(z). This isolates the a_{-1} coefficient in the Laurent expansion."
        },
        {
            "question": "Evaluate int_C 1/(z^2 + 1) dz where C is the circle |z| = 2 traversed counterclockwise.",
            "options": ["0", "2*pi*i", "pi*i", "4*pi*i"],
            "answer": 0,
            "explanation": "Both poles z = i and z = -i lie inside |z| = 2. Res(f, i) = 1/(2i), Res(f, -i) = -1/(2i). Sum = 1/(2i) - 1/(2i) = 0. By the residue theorem, int_C f dz = 2*pi*i * 0 = 0."
        },
        {
            "question": "For a pole of order m at z0, the residue formula is:",
            "options": ["Res(f, z0) = (1/(m-1)!) * lim_{z->z0} d^(m-1)/dz^(m-1) [(z-z0)^m * f(z)]", "Res(f, z0) = lim_{z->z0} (z-z0)^m * f(z)", "Res(f, z0) = (1/m!) * lim_{z->z0} d^m/dz^m [(z-z0)^m * f(z)]", "Res(f, z0) = f^(m)(z0)/m!"],
            "answer": 0,
            "explanation": "For a pole of order m: Res(f, z0) = (1/(m-1)!) * lim_{z->z0} d^(m-1)/dz^(m-1) [(z - z0)^m * f(z)]. For m=1, this reduces to lim (z-z0)*f(z)."
        },
        {
            "question": "Find the residue of f(z) = e^z/z^2 at z = 0.",
            "options": ["0", "1", "e", "1/2"],
            "answer": 1,
            "explanation": "z = 0 is a pole of order 2. Res(f, 0) = (1/1!) * lim_{z->0} d/dz [z^2 * e^z/z^2] = lim_{z->0} d/dz[e^z] = lim_{z->0} e^z = 1."
        },
        {
            "question": "Using residues, evaluate the real integral int_0^{2*pi} 1/(2 + cos(theta)) d(theta).",
            "options": ["2*pi/sqrt(3)", "pi/sqrt(3)", "2*pi", "pi"],
            "answer": 0,
            "explanation": "Substituting z = e^(i*theta), cos(theta) = (z + 1/z)/2, d(theta) = dz/(iz). The integral becomes int_C 1/(2 + (z+1/z)/2) * dz/(iz) = int_C 2/(iz(4+z+1/z)) dz = int_C 2/(i(z^2+4z+1)) dz. Poles at z = -2+sqrt(3) (inside |z|=1) and z = -2-sqrt(3) (outside). Residue at z = -2+sqrt(3) is 1/(i*2*sqrt(3)). Result = 2*pi*i * 1/(i*2*sqrt(3)) * 2 = 2*pi/sqrt(3)."
        },
        {
            "question": "Evaluate int_C z*e^(1/z) dz where C is the unit circle |z| = 1.",
            "options": ["0", "2*pi*i", "pi*i", "2*pi*i/2"],
            "answer": 2,
            "explanation": "z*e^(1/z) = z*(1 + 1/z + 1/(2!z^2) + 1/(3!z^3) + ...) = z + 1 + 1/(2!z) + 1/(3!z^2) + ... The residue (coefficient of 1/z) is 1/2! = 1/2. By the residue theorem: int_C = 2*pi*i * (1/2) = pi*i."
        },
        {
            "question": "If f(z) = p(z)/q(z) where p and q are analytic, q has a simple zero at z0, and p(z0) != 0, then Res(f, z0) equals:",
            "options": ["p(z0)/q(z0)", "p(z0)/q'(z0)", "p'(z0)/q(z0)", "p'(z0)/q'(z0)"],
            "answer": 1,
            "explanation": "For f(z) = p(z)/q(z) with a simple pole at z0 (simple zero of q): Res(f, z0) = lim_{z->z0} (z-z0)*p(z)/q(z) = p(z0)/q'(z0) by L'Hopital's rule or direct computation."
        },
        {
            "question": "Evaluate int_{-inf}^{inf} 1/(x^2 + 1)^2 dx using residues.",
            "options": ["pi", "pi/2", "2*pi", "pi/4"],
            "answer": 1,
            "explanation": "f(z) = 1/(z^2+1)^2 has a pole of order 2 at z = i in the upper half-plane. Res(f, i) = lim_{z->i} d/dz[(z-i)^2/(z^2+1)^2] = lim d/dz[1/(z+i)^2] = lim -2/(z+i)^3 = -2/(2i)^3 = -2/(-8i) = 1/(4i). The integral = 2*pi*i * 1/(4i) = pi/2."
        }
    ],
    "14-35": [
        {
            "question": "The Argument Principle states that for f analytic inside and on C (except for poles), (1/(2*pi*i)) * int_C f'(z)/f(z) dz equals:",
            "options": ["The number of zeros of f inside C", "N - P, where N = number of zeros and P = number of poles (counted with multiplicity)", "The number of poles of f inside C", "The sum of residues of f inside C"],
            "answer": 1,
            "explanation": "The Argument Principle: (1/(2*pi*i)) * int_C f'(z)/f(z) dz = N - P, where N is the number of zeros and P is the number of poles of f inside C, each counted with multiplicity."
        },
        {
            "question": "In the Argument Principle, the integral (1/(2*pi*i)) * int_C f'(z)/f(z) dz also equals:",
            "options": ["The winding number of f(C) around the origin", "The maximum of |f| on C", "The minimum of |f| on C", "The average value of f on C"],
            "answer": 0,
            "explanation": "The integral (1/(2*pi*i)) * int_C f'(z)/f(z) dz = (1/(2*pi*i)) * int_C d(log f(z)) equals the change in arg(f(z))/(2*pi) as z traverses C, which is the winding number of the image curve f(C) around w = 0."
        },
        {
            "question": "Rouche's theorem states that if |f(z) - g(z)| < |f(z)| on contour C, then:",
            "options": ["f and g have the same number of poles inside C", "f and g have the same number of zeros inside C", "f + g has no zeros inside C", "g has no zeros inside C"],
            "answer": 1,
            "explanation": "Rouche's Theorem: If f and g are analytic inside and on C, and |f(z) - g(z)| < |f(z)| for all z on C, then f and g have the same number of zeros (counted with multiplicity) inside C."
        },
        {
            "question": "Using Rouche's theorem, determine how many roots of p(z) = z^5 + 3z + 1 lie inside |z| = 1.",
            "options": ["0", "1", "3", "5"],
            "answer": 1,
            "explanation": "On |z| = 1: let f(z) = 3z and g(z) = z^5 + 3z + 1. Then |g(z) - f(z)| = |z^5 + 1| <= |z|^5 + 1 = 2 < 3 = |f(z)| = |3z|. By Rouche's theorem, g and f have the same number of zeros inside |z| = 1. f(z) = 3z has exactly 1 zero (at z = 0), so p(z) has 1 root inside |z| = 1."
        },
        {
            "question": "How many roots of z^4 - 6z + 3 = 0 lie inside |z| = 2?",
            "options": ["1", "2", "3", "4"],
            "answer": 3,
            "explanation": "On |z| = 2: let f(z) = z^4 and g(z) = z^4 - 6z + 3. |g(z) - f(z)| = |-6z + 3| <= 6|z| + 3 = 15 < 16 = |z|^4 = |f(z)|. By Rouche's theorem, g has the same number of zeros as f(z) = z^4 inside |z| = 2, which is 4."
        },
        {
            "question": "The Fundamental Theorem of Algebra can be proved using:",
            "options": ["Cauchy's theorem only", "Liouville's theorem or Rouche's theorem", "The maximum modulus principle only", "The mean value theorem"],
            "answer": 1,
            "explanation": "The FTA (every non-constant polynomial has a root in C) can be proved via Liouville's theorem (if p(z) != 0 for all z, then 1/p(z) is bounded and entire, hence constant -- contradiction) or via Rouche's theorem (comparing p(z) with its leading term on a large circle)."
        },
        {
            "question": "If f(z) has a zero of order k at z0, then f'(z)/f(z) has at z0:",
            "options": ["A removable singularity", "A simple pole with residue k", "A pole of order k", "An essential singularity"],
            "answer": 1,
            "explanation": "If f(z) = (z - z0)^k * h(z) with h(z0) != 0, then f'/f = k/(z - z0) + h'(z)/h(z). The second term is analytic at z0, so f'/f has a simple pole with residue k at z0."
        },
        {
            "question": "Using Rouche's theorem, how many roots of e^z = 4z + 1 lie inside |z| = 1?",
            "options": ["0", "1", "2", "3"],
            "answer": 1,
            "explanation": "Rewrite as g(z) = e^z - 4z - 1 = 0. On |z| = 1: let f(z) = -4z and h(z) = e^z - 1. |h(z)| = |e^z - 1| <= e - 1 < 4 = |f(z)| on |z| = 1 (since |e^z| <= e for |z| <= 1). Hmm, more carefully: consider f(z) = -4z with |f| = 4 on |z|=1. |g(z) - f(z)| = |e^z - 1| <= e^1 - 1 = 1.718 < 4 = |f|. So g(z) and f(z) = -4z have the same number of zeros inside |z| = 1, which is 1."
        },
        {
            "question": "The Maximum Modulus Principle states that if f is analytic and non-constant in a domain D, then |f(z)|:",
            "options": ["Attains its maximum in the interior of D", "Cannot attain its maximum in the interior of D", "Is constant on D", "Has no maximum"],
            "answer": 1,
            "explanation": "The Maximum Modulus Principle: If f is analytic and non-constant in a domain D, then |f(z)| has no maximum in the interior of D. The maximum of |f| on a closed bounded region must occur on the boundary."
        },
        {
            "question": "If f(z) = z^7 + 5z^3 - z + 2, how many zeros does f have in the annulus 1 < |z| < 2?",
            "options": ["2", "3", "4", "6"],
            "answer": 2,
            "explanation": "First count zeros in |z| < 2: on |z| = 2, let g = z^7, |f - g| = |5z^3 - z + 2| <= 5*8 + 2 + 2 = 44 < 128 = |z^7|. So 7 zeros inside |z| = 2. Now count zeros in |z| < 1: on |z| = 1, let g = 5z^3, |f - g| = |z^7 - z + 2| <= 1 + 1 + 2 = 4 < 5 = |5z^3|. So 3 zeros inside |z| = 1. In the annulus: 7 - 3 = 4 zeros."
        }
    ]
}

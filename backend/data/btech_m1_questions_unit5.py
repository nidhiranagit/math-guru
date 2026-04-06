UNIT_5_6_QUESTIONS = {
    "13-19": [
        {
            "id": "q13-19-1",
            "question": "Using De Moivre's theorem, what is (1 + i)^8?",
            "options": ["16", "-16", "16i", "-16i"],
            "answer": 0,
            "explanation": "|1+i| = sqrt(2), arg(1+i) = pi/4. By De Moivre's theorem, (1+i)^8 = (sqrt(2))^8 * (cos(8*pi/4) + i*sin(8*pi/4)) = 16*(cos(2*pi) + i*sin(2*pi)) = 16*(1 + 0) = 16."
        },
        {
            "id": "q13-19-2",
            "question": "How many distinct 5th roots does a nonzero complex number have?",
            "options": ["1", "2", "5", "Infinitely many"],
            "answer": 2,
            "explanation": "By the fundamental theorem, z^(1/n) has exactly n distinct values. The 5th roots are z_k = r^(1/5) * e^(i*(theta + 2*k*pi)/5) for k = 0, 1, 2, 3, 4, giving 5 distinct roots equally spaced on a circle."
        },
        {
            "id": "q13-19-3",
            "question": "If f(z) = z^3, which of the following is true?",
            "options": [
                "f is analytic only at z = 0",
                "f is analytic everywhere (entire)",
                "f is analytic nowhere",
                "f is analytic only on the real axis"
            ],
            "answer": 1,
            "explanation": "f(z) = z^3 is a polynomial in z and all polynomials are entire functions (analytic everywhere in the complex plane)."
        },
        {
            "id": "q13-19-4",
            "question": "For f(z) = u + iv to be analytic, the Cauchy-Riemann equations require:",
            "options": [
                "du/dx = dv/dx and du/dy = dv/dy",
                "du/dx = dv/dy and du/dy = -dv/dx",
                "du/dx = -dv/dy and du/dy = dv/dx",
                "du/dx + dv/dy = 0 and du/dy + dv/dx = 0"
            ],
            "answer": 1,
            "explanation": "The Cauchy-Riemann equations state du/dx = dv/dy and du/dy = -dv/dx. These are necessary and sufficient (with continuity of partials) for analyticity."
        },
        {
            "id": "q13-19-5",
            "question": "Find the harmonic conjugate of u(x, y) = 2x(1 - y).",
            "options": [
                "v = x^2 - y^2 + 2y + C",
                "v = x^2 - y^2 + y^2 + C",
                "v = 2y - x^2 + y^2 + C",
                "v = x^2 + y^2 - 2y + C"
            ],
            "answer": 0,
            "explanation": "u = 2x - 2xy. du/dx = 2 - 2y, du/dy = -2x. By C-R: dv/dy = du/dx = 2 - 2y, so v = 2y - y^2 + g(x). Also dv/dx = -du/dy = 2x, so g'(x) = 2x, g(x) = x^2 + C. Thus v = x^2 - y^2 + 2y + C."
        },
        {
            "id": "q13-19-6",
            "question": "Which of the following functions is NOT analytic anywhere?",
            "options": ["f(z) = e^z", "f(z) = sin(z)", "f(z) = z-bar (complex conjugate of z)", "f(z) = z^2 + 3z"],
            "answer": 2,
            "explanation": "f(z) = z-bar = x - iy gives u = x, v = -y. Check C-R: du/dx = 1, dv/dy = -1. Since 1 != -1, the C-R equations are never satisfied, so f(z) = z-bar is nowhere analytic."
        },
        {
            "id": "q13-19-7",
            "question": "The bilinear transformation w = (z - 1)/(z + 1) maps the imaginary axis (Re(z) = 0) to:",
            "options": [
                "The real axis",
                "The unit circle |w| = 1",
                "The imaginary axis",
                "The line Re(w) = 1"
            ],
            "answer": 1,
            "explanation": "Let z = iy. Then w = (iy - 1)/(iy + 1). Computing |w| = |iy - 1|/|iy + 1| = sqrt(1 + y^2)/sqrt(1 + y^2) = 1. So every point on the imaginary axis maps to a point on the unit circle."
        },
        {
            "id": "q13-19-8",
            "question": "If u = x^2 - y^2, verify it is harmonic and identify the analytic function f(z):",
            "options": [
                "f(z) = z^2",
                "f(z) = z^2 + iz",
                "f(z) = z^3",
                "f(z) = e^z"
            ],
            "answer": 0,
            "explanation": "d^2u/dx^2 = 2, d^2u/dy^2 = -2, sum = 0, so u is harmonic. The harmonic conjugate: dv/dy = du/dx = 2x, v = 2xy + C. So f(z) = (x^2 - y^2) + i(2xy) = z^2."
        },
        {
            "id": "q13-19-9",
            "question": "The mapping w = e^z maps the horizontal strip 0 < Im(z) < pi to:",
            "options": [
                "The unit disk |w| < 1",
                "The upper half-plane Im(w) > 0",
                "The right half-plane Re(w) > 0",
                "The entire w-plane"
            ],
            "answer": 1,
            "explanation": "Let z = x + iy. Then w = e^x(cos y + i sin y). For 0 < y < pi, sin y > 0, so Im(w) = e^x sin y > 0. Also |w| = e^x covers (0, infinity) and arg(w) = y covers (0, pi), so the strip maps onto the upper half-plane."
        },
        {
            "id": "q13-19-10",
            "question": "The cube roots of unity are 1, omega, omega^2. What is the value of 1 + omega + omega^2?",
            "options": ["0", "1", "-1", "3"],
            "answer": 0,
            "explanation": "The cube roots of unity are roots of z^3 - 1 = 0, i.e., (z-1)(z^2+z+1) = 0. Since omega and omega^2 are roots of z^2+z+1 = 0, by Vieta's formulas omega + omega^2 = -1. Hence 1 + omega + omega^2 = 0."
        }
    ],
    "13-20": [
        {
            "id": "q13-20-1",
            "question": "Evaluate the integral of z-bar dz around the unit circle |z| = 1 traversed counterclockwise.",
            "options": ["0", "2*pi*i", "pi*i", "-2*pi*i"],
            "answer": 1,
            "explanation": "On |z| = 1, z-bar = 1/z. So the integral of z-bar dz = integral of (1/z) dz = 2*pi*i by Cauchy's integral formula (or direct computation with z = e^(it))."
        },
        {
            "id": "q13-20-2",
            "question": "By Cauchy's theorem, the integral of an analytic function f(z) over a closed contour C in a simply connected domain is:",
            "options": ["2*pi*i", "pi*i", "0", "f'(0)"],
            "answer": 2,
            "explanation": "Cauchy's theorem states that if f(z) is analytic inside and on a simple closed contour C in a simply connected domain, then the contour integral of f(z) dz = 0."
        },
        {
            "id": "q13-20-3",
            "question": "Using Cauchy's integral formula, evaluate the integral of e^z / (z - 1) dz around |z| = 2.",
            "options": ["2*pi*i*e", "pi*i*e", "0", "2*pi*i"],
            "answer": 0,
            "explanation": "By Cauchy's integral formula, integral of f(z)/(z - a) dz = 2*pi*i*f(a). Here f(z) = e^z, a = 1 (inside |z| = 2). So the integral = 2*pi*i*e^1 = 2*pi*i*e."
        },
        {
            "id": "q13-20-4",
            "question": "What type of singularity does f(z) = sin(z)/z have at z = 0?",
            "options": ["Pole of order 1", "Pole of order 2", "Removable singularity", "Essential singularity"],
            "answer": 2,
            "explanation": "sin(z)/z = 1 - z^2/3! + z^4/5! - ... The Laurent series has no negative powers of z. So z = 0 is a removable singularity; defining f(0) = 1 makes f entire."
        },
        {
            "id": "q13-20-5",
            "question": "Find the residue of f(z) = 1/(z^2 + 1) at z = i.",
            "options": ["1/(2i)", "-1/(2i)", "i/2", "1"],
            "answer": 0,
            "explanation": "f(z) = 1/((z-i)(z+i)). z = i is a simple pole. Residue = lim(z->i) (z-i)*f(z) = 1/(i+i) = 1/(2i)."
        },
        {
            "id": "q13-20-6",
            "question": "The Laurent series of f(z) = 1/(z(z-1)) valid for 0 < |z| < 1 has the principal part:",
            "options": ["-1/z", "1/z", "-1/z + 1/z^2", "1/(z-1)"],
            "answer": 0,
            "explanation": "Using partial fractions: 1/(z(z-1)) = -1/z + 1/(z-1). For |z| < 1, 1/(z-1) = -1/(1-z) = -(1 + z + z^2 + ...). So f(z) = -1/z - 1 - z - z^2 - ... The principal part (negative powers) is -1/z."
        },
        {
            "id": "q13-20-7",
            "question": "By the residue theorem, the integral of f(z) around a closed contour equals:",
            "options": [
                "Sum of all residues of f(z) inside the contour",
                "2*pi*i times the sum of all residues inside the contour",
                "pi*i times the sum of all residues inside the contour",
                "Product of all residues inside the contour"
            ],
            "answer": 1,
            "explanation": "The Residue Theorem states: integral of f(z) dz over C = 2*pi*i * (sum of residues of f at all isolated singularities inside C)."
        },
        {
            "id": "q13-20-8",
            "question": "The function f(z) = e^(1/z) has what type of singularity at z = 0?",
            "options": ["Removable singularity", "Pole of order 1", "Pole of order 2", "Essential singularity"],
            "answer": 3,
            "explanation": "e^(1/z) = 1 + 1/z + 1/(2!z^2) + 1/(3!z^3) + ... The Laurent series has infinitely many negative powers of z, so z = 0 is an essential singularity."
        },
        {
            "id": "q13-20-9",
            "question": "The Taylor series of f(z) = 1/(1-z) about z = 0 converges for:",
            "options": ["|z| < 1", "|z| > 1", "All z", "|z| = 1"],
            "answer": 0,
            "explanation": "1/(1-z) = 1 + z + z^2 + z^3 + ... (geometric series). This converges for |z| < 1. The radius of convergence is 1, the distance from center z = 0 to the nearest singularity z = 1."
        },
        {
            "id": "q13-20-10",
            "question": "Using the residue theorem, evaluate the integral of 1/((z-1)(z-3)) dz around the circle |z| = 2.",
            "options": ["-pi*i", "pi*i", "2*pi*i", "0"],
            "answer": 0,
            "explanation": "The poles are z = 1 and z = 3. Only z = 1 lies inside |z| = 2. The residue at z = 1 is lim(z->1)(z-1)/((z-1)(z-3)) = 1/(1-3) = -1/2. By the residue theorem, the integral = 2*pi*i*(-1/2) = -pi*i."
        }
    ],
    "13-21": [
        {
            "id": "q13-21-1",
            "question": "Find the Laplace transform of f(t) = t^2 * e^(-3t).",
            "options": ["2/(s+3)^3", "2/(s-3)^3", "1/(s+3)^3", "2/(s+3)^2"],
            "answer": 0,
            "explanation": "L{t^n} = n!/s^(n+1). By the first shifting theorem, L{e^(-at)*f(t)} = F(s+a). So L{t^2 * e^(-3t)} = 2!/(s+3)^(2+1) = 2/(s+3)^3."
        },
        {
            "id": "q13-21-2",
            "question": "The Laplace transform of sin(at) is:",
            "options": ["a/(s^2 + a^2)", "s/(s^2 + a^2)", "a/(s^2 - a^2)", "1/(s^2 + a^2)"],
            "answer": 0,
            "explanation": "By definition and standard result, L{sin(at)} = a/(s^2 + a^2) for s > 0."
        },
        {
            "id": "q13-21-3",
            "question": "What is the Laplace transform of the unit step function u(t - a) for a > 0?",
            "options": ["e^(-as)/s", "e^(as)/s", "1/s", "e^(-as)"],
            "answer": 0,
            "explanation": "L{u(t-a)} = integral from a to infinity of e^(-st) dt = e^(-as)/s. This is the second shifting property in the s-domain."
        },
        {
            "id": "q13-21-4",
            "question": "The inverse Laplace transform of F(s) = 1/(s^2 + 4s + 13) is:",
            "options": [
                "(1/3)*e^(-2t)*sin(3t)",
                "e^(-2t)*cos(3t)",
                "(1/3)*e^(2t)*sin(3t)",
                "e^(-2t)*sin(3t)"
            ],
            "answer": 0,
            "explanation": "Complete the square: s^2 + 4s + 13 = (s+2)^2 + 9 = (s+2)^2 + 3^2. So F(s) = 1/((s+2)^2 + 3^2). Using L^(-1){a/((s+a_0)^2 + a^2)} = e^(-a_0*t)*sin(at), we get L^(-1){F} = (1/3)*e^(-2t)*sin(3t)."
        },
        {
            "id": "q13-21-5",
            "question": "The convolution theorem for Laplace transforms states that L{f * g}(s) equals:",
            "options": ["F(s) + G(s)", "F(s) * G(s)", "F(s) / G(s)", "F(s) - G(s)"],
            "answer": 1,
            "explanation": "The convolution theorem states L{(f * g)(t)} = F(s) * G(s), where (f * g)(t) = integral from 0 to t of f(tau)*g(t-tau) d(tau). Convolution in time domain corresponds to multiplication in the s-domain."
        },
        {
            "id": "q13-21-6",
            "question": "Find the Laplace transform of f(t) = t * cos(2t).",
            "options": [
                "(s^2 - 4)/(s^2 + 4)^2",
                "2s/(s^2 + 4)^2",
                "(s^2 + 4)/(s^2 - 4)^2",
                "s/(s^2 + 4)"
            ],
            "answer": 0,
            "explanation": "Using the property L{t*f(t)} = -d/ds[F(s)]. Here F(s) = L{cos(2t)} = s/(s^2+4). So L{t*cos(2t)} = -d/ds[s/(s^2+4)] = -[(s^2+4) - s*2s]/(s^2+4)^2 = -(4 - s^2)/(s^2+4)^2 = (s^2 - 4)/(s^2 + 4)^2."
        },
        {
            "id": "q13-21-7",
            "question": "If L{f(t)} = F(s), then L{e^(at) * f(t)} equals:",
            "options": ["F(s + a)", "F(s - a)", "e^(as) * F(s)", "F(s) / (s - a)"],
            "answer": 1,
            "explanation": "This is the first shifting theorem (s-shifting): L{e^(at)*f(t)} = F(s - a). The exponential multiplier shifts the transform by 'a' in the s-domain."
        },
        {
            "id": "q13-21-8",
            "question": "Solve y' + 2y = e^(-t), y(0) = 1 using Laplace transforms. What is Y(s)?",
            "options": [
                "(s + 2)/((s + 1)(s + 2))",
                "(s + 2)/((s + 1)(s + 2)) = 1/(s + 1)",
                "(1/(s+1) + 1)/(s + 2)",
                "s/((s+1)(s+2))"
            ],
            "answer": 2,
            "explanation": "Taking Laplace transform: sY - 1 + 2Y = 1/(s+1). So (s+2)Y = 1/(s+1) + 1 = (s+2)/(s+1). Thus Y(s) = (1/(s+1) + 1)/(s+2). Equivalently Y = (s+2)/((s+1)(s+2)) = 1/(s+1), giving y(t) = e^(-t)."
        },
        {
            "id": "q13-21-9",
            "question": "The Laplace transform of the Dirac delta function delta(t - a) for a > 0 is:",
            "options": ["e^(-as)", "e^(as)", "1/s", "a*e^(-as)"],
            "answer": 0,
            "explanation": "L{delta(t - a)} = integral from 0 to infinity of e^(-st)*delta(t-a) dt = e^(-as) by the sifting property of the delta function."
        },
        {
            "id": "q13-21-10",
            "question": "Find L{sinh(3t)}.",
            "options": ["3/(s^2 - 9)", "s/(s^2 - 9)", "3/(s^2 + 9)", "s/(s^2 + 9)"],
            "answer": 0,
            "explanation": "sinh(3t) = (e^(3t) - e^(-3t))/2. L{sinh(3t)} = (1/2)[1/(s-3) - 1/(s+3)] = (1/2)*(2*3)/((s-3)(s+3)) = 3/(s^2 - 9) for s > 3."
        }
    ],
    "13-22": [
        {
            "id": "q13-22-1",
            "question": "The Fourier transform of f(t) = e^(-a|t|) (a > 0) is:",
            "options": [
                "2a/(a^2 + omega^2)",
                "a/(a^2 + omega^2)",
                "2a/(a^2 - omega^2)",
                "1/(a + i*omega)"
            ],
            "answer": 0,
            "explanation": "F(omega) = integral from -inf to inf of e^(-a|t|)*e^(-i*omega*t) dt. Splitting into (-inf,0) and (0,inf) and computing: F(omega) = 1/(a - i*omega) + 1/(a + i*omega) = 2a/(a^2 + omega^2)."
        },
        {
            "id": "q13-22-2",
            "question": "Parseval's identity for Fourier transforms states:",
            "options": [
                "integral |f(t)|^2 dt = (1/(2*pi)) * integral |F(omega)|^2 d(omega)",
                "integral |f(t)|^2 dt = integral |F(omega)|^2 d(omega)",
                "integral f(t) dt = F(0)",
                "integral |f(t)| dt = integral |F(omega)| d(omega)"
            ],
            "answer": 0,
            "explanation": "Parseval's theorem states that integral from -inf to inf of |f(t)|^2 dt = (1/(2*pi)) * integral from -inf to inf of |F(omega)|^2 d(omega). This expresses energy conservation between time and frequency domains."
        },
        {
            "id": "q13-22-3",
            "question": "If F(omega) is the Fourier transform of f(t), then the Fourier transform of f(t - t_0) is:",
            "options": [
                "e^(-i*omega*t_0) * F(omega)",
                "e^(i*omega*t_0) * F(omega)",
                "F(omega - t_0)",
                "F(omega) / t_0"
            ],
            "answer": 0,
            "explanation": "The time-shifting property states that a delay of t_0 in the time domain corresponds to multiplication by e^(-i*omega*t_0) in the frequency domain: FT{f(t - t_0)} = e^(-i*omega*t_0) * F(omega)."
        },
        {
            "id": "q13-22-4",
            "question": "The Fourier transform of the derivative f'(t) is:",
            "options": [
                "i*omega * F(omega)",
                "-i*omega * F(omega)",
                "omega^2 * F(omega)",
                "F(omega) / (i*omega)"
            ],
            "answer": 0,
            "explanation": "Differentiation in the time domain corresponds to multiplication by i*omega in the frequency domain: FT{f'(t)} = i*omega * F(omega), assuming f vanishes at infinity."
        },
        {
            "id": "q13-22-5",
            "question": "The Fourier integral theorem states that f(x) can be represented as:",
            "options": [
                "(1/(2*pi)) * integral from -inf to inf of F(omega)*e^(i*omega*x) d(omega)",
                "integral from 0 to inf of F(omega)*cos(omega*x) d(omega)",
                "Sum from n=0 to inf of a_n*cos(n*x)",
                "integral from -inf to inf of f(t)*e^(-i*omega*t) dt"
            ],
            "answer": 0,
            "explanation": "The Fourier integral theorem provides the inversion formula: f(x) = (1/(2*pi)) * integral from -inf to inf of F(omega)*e^(i*omega*x) d(omega), where F(omega) is the Fourier transform of f."
        },
        {
            "id": "q13-22-6",
            "question": "The Fourier cosine transform is used when f(t) is:",
            "options": [
                "An odd function",
                "An even function",
                "A periodic function",
                "A complex-valued function"
            ],
            "answer": 1,
            "explanation": "When f(t) is an even function, f(t)*e^(-i*omega*t) simplifies because the sine part vanishes. The Fourier transform reduces to the Fourier cosine transform: F_c(omega) = 2*integral from 0 to inf of f(t)*cos(omega*t) dt."
        },
        {
            "id": "q13-22-7",
            "question": "Find the Fourier transform of f(t) = e^(-t)*u(t), where u(t) is the unit step function.",
            "options": [
                "1/(1 + i*omega)",
                "1/(1 - i*omega)",
                "1/(i*omega)",
                "1/(1 + omega^2)"
            ],
            "answer": 0,
            "explanation": "F(omega) = integral from 0 to inf of e^(-t)*e^(-i*omega*t) dt = integral from 0 to inf of e^(-(1+i*omega)t) dt = 1/(1 + i*omega)."
        },
        {
            "id": "q13-22-8",
            "question": "If f(t) is a real-valued even function, its Fourier transform F(omega) is:",
            "options": [
                "Real and even",
                "Purely imaginary and odd",
                "Complex with no symmetry",
                "Real and odd"
            ],
            "answer": 0,
            "explanation": "For a real even function, the Fourier transform integral reduces to a cosine integral (imaginary sine part vanishes due to symmetry), yielding a real-valued even function of omega."
        },
        {
            "id": "q13-22-9",
            "question": "The convolution theorem for Fourier transforms states FT{f * g} equals:",
            "options": [
                "F(omega) * G(omega)",
                "F(omega) + G(omega)",
                "F(omega) / G(omega)",
                "(1/(2*pi)) * F(omega) * G(omega)"
            ],
            "answer": 0,
            "explanation": "The convolution theorem states that the Fourier transform of the convolution of two functions equals the product of their individual Fourier transforms: FT{f * g} = F(omega) * G(omega)."
        },
        {
            "id": "q13-22-10",
            "question": "The Fourier sine transform of f(t) = e^(-at) (a > 0) for t > 0 is:",
            "options": [
                "omega/(a^2 + omega^2)",
                "a/(a^2 + omega^2)",
                "omega/(a^2 - omega^2)",
                "1/(a + omega)"
            ],
            "answer": 0,
            "explanation": "F_s(omega) = integral from 0 to inf of e^(-at)*sin(omega*t) dt. Using the standard integral, F_s(omega) = omega/(a^2 + omega^2)."
        }
    ],
    "13-23": [
        {
            "id": "q13-23-1",
            "question": "The Z-transform of the unit step sequence u[n] is:",
            "options": ["z/(z-1)", "1/(z-1)", "z/(z+1)", "1/z"],
            "answer": 0,
            "explanation": "Z{u[n]} = sum from n=0 to inf of z^(-n) = 1/(1 - z^(-1)) = z/(z - 1), valid for |z| > 1."
        },
        {
            "id": "q13-23-2",
            "question": "Find the Z-transform of x[n] = a^n * u[n].",
            "options": ["z/(z - a)", "z/(z + a)", "a/(z - a)", "1/(z - a)"],
            "answer": 0,
            "explanation": "Z{a^n * u[n]} = sum from n=0 to inf of a^n * z^(-n) = sum (a/z)^n = 1/(1 - a/z) = z/(z - a), valid for |z| > |a|."
        },
        {
            "id": "q13-23-3",
            "question": "The time-shifting property of Z-transform states Z{x[n - k]} equals:",
            "options": [
                "z^(-k) * X(z)",
                "z^k * X(z)",
                "X(z - k)",
                "X(z) / z^k + correction terms"
            ],
            "answer": 0,
            "explanation": "For the unilateral Z-transform with zero initial conditions (or bilateral Z-transform), Z{x[n-k]} = z^(-k) * X(z). A delay of k samples corresponds to multiplication by z^(-k)."
        },
        {
            "id": "q13-23-4",
            "question": "Find the inverse Z-transform of X(z) = z/(z - 1)^2.",
            "options": ["n * u[n]", "(n+1) * u[n]", "u[n]", "n^2 * u[n]"],
            "answer": 0,
            "explanation": "Using the standard result Z{n*a^n*u[n]} = az/(z-a)^2. Setting a = 1: Z{n*u[n]} = z/(z-1)^2. Therefore the inverse Z-transform is x[n] = n*u[n]."
        },
        {
            "id": "q13-23-5",
            "question": "A discrete-time LTI system is BIBO stable if all poles of its transfer function H(z) lie:",
            "options": [
                "Inside the unit circle |z| < 1",
                "Outside the unit circle |z| > 1",
                "On the unit circle |z| = 1",
                "In the right half of the z-plane"
            ],
            "answer": 0,
            "explanation": "For a causal discrete-time LTI system, BIBO stability requires all poles of H(z) to be strictly inside the unit circle (|z| < 1), ensuring the impulse response is absolutely summable."
        },
        {
            "id": "q13-23-6",
            "question": "Solve the difference equation y[n] - 3y[n-1] = 0, y[0] = 2 using Z-transforms.",
            "options": ["y[n] = 2 * 3^n", "y[n] = 3 * 2^n", "y[n] = 2^n", "y[n] = 3^(n+1)"],
            "answer": 0,
            "explanation": "Taking Z-transform: Y(z) - 3z^(-1)Y(z) = 2 (using unilateral transform with initial condition). Y(z)(1 - 3/z) = 2, Y(z) = 2z/(z-3). Inverse Z-transform: y[n] = 2*3^n*u[n], or simply y[n] = 2*3^n for n >= 0."
        },
        {
            "id": "q13-23-7",
            "question": "The convolution property of Z-transforms states Z{x[n] * h[n]} equals:",
            "options": [
                "X(z) * H(z)",
                "X(z) + H(z)",
                "X(z) / H(z)",
                "X(z) - H(z)"
            ],
            "answer": 0,
            "explanation": "The convolution of two sequences in the time domain corresponds to multiplication of their Z-transforms: Z{x[n] * h[n]} = X(z) * H(z). This is fundamental to LTI system analysis."
        },
        {
            "id": "q13-23-8",
            "question": "Find the Z-transform of x[n] = n^2 * u[n].",
            "options": [
                "z(z+1)/(z-1)^3",
                "z/(z-1)^3",
                "z^2/(z-1)^3",
                "2z/(z-1)^3"
            ],
            "answer": 0,
            "explanation": "Using Z{n^2 * u[n]}: Start with Z{u[n]} = z/(z-1). Apply the property z*(-d/dz)[X(z)] for multiplication by n, twice. After computation: Z{n^2 * u[n]} = z(z+1)/(z-1)^3."
        },
        {
            "id": "q13-23-9",
            "question": "If X(z) = z^2/((z-1)(z-2)), find x[0] using the initial value theorem.",
            "options": ["1", "0", "2", "Undefined"],
            "answer": 0,
            "explanation": "The initial value theorem states x[0] = lim(z->inf) X(z). Here lim(z->inf) z^2/((z-1)(z-2)) = lim z^2/(z^2 - 3z + 2) = 1. So x[0] = 1."
        },
        {
            "id": "q13-23-10",
            "question": "The region of convergence (ROC) of X(z) = z/(z - a) for the causal sequence a^n * u[n] is:",
            "options": ["|z| > |a|", "|z| < |a|", "|z| = |a|", "All z"],
            "answer": 0,
            "explanation": "For the causal sequence a^n*u[n], the Z-transform series converges when |a/z| < 1, i.e., |z| > |a|. The ROC is the exterior of a circle of radius |a| centered at the origin."
        }
    ]
}

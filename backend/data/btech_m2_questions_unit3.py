UNIT_3_4_QUESTIONS = {
    "14-10": [
        {
            "question": "The Laplace Transform of a function f(t) defined for t >= 0 is given by:",
            "options": [
                "L{f(t)} = int_0^inf e^(-st) f(t) dt",
                "L{f(t)} = int_0^inf e^(st) f(t) dt",
                "L{f(t)} = int_{-inf}^{inf} e^(-st) f(t) dt",
                "L{f(t)} = int_0^inf e^(-st) f'(t) dt"
            ],
            "answer": 0,
            "explanation": "The Laplace Transform is defined as L{f(t)} = int_0^inf e^(-st) f(t) dt, where s is a complex number with sufficiently large real part to ensure convergence."
        },
        {
            "question": "The Laplace Transform L{1} equals:",
            "options": ["1", "s", "1/s", "1/s^2"],
            "answer": 2,
            "explanation": "L{1} = int_0^inf e^(-st) * 1 dt = [-e^(-st)/s]_0^inf = 0 - (-1/s) = 1/s, valid for s > 0."
        },
        {
            "question": "The Laplace Transform L{e^(at)} is:",
            "options": ["1/(s+a)", "1/(s-a)", "s/(s-a)", "a/(s^2-a^2)"],
            "answer": 1,
            "explanation": "L{e^(at)} = int_0^inf e^(-st) e^(at) dt = int_0^inf e^(-(s-a)t) dt = 1/(s-a), valid for s > a."
        },
        {
            "question": "Which of the following is the linearity property of the Laplace Transform?",
            "options": [
                "L{af(t) + bg(t)} = aL{f(t)} + bL{g(t)}",
                "L{af(t) + bg(t)} = abL{f(t)}L{g(t)}",
                "L{f(t)g(t)} = L{f(t)} + L{g(t)}",
                "L{af(t)} = L{f(at)}"
            ],
            "answer": 0,
            "explanation": "The Laplace Transform is a linear operator: L{af(t) + bg(t)} = aL{f(t)} + bL{g(t)} for constants a, b. This follows directly from the linearity of integration."
        },
        {
            "question": "The Laplace Transform L{t^n} for a positive integer n is:",
            "options": ["n!/s^n", "n!/s^(n+1)", "1/s^(n+1)", "s^n/n!"],
            "answer": 1,
            "explanation": "L{t^n} = n!/s^(n+1) for s > 0. This can be derived by repeated integration by parts or using the Gamma function: L{t^n} = Gamma(n+1)/s^(n+1) = n!/s^(n+1)."
        },
        {
            "question": "If L{f(t)} = F(s), then L{e^(at) f(t)} equals:",
            "options": ["F(s+a)", "F(s-a)", "e^(a) F(s)", "F(s)/e^(a)"],
            "answer": 1,
            "explanation": "This is the First Shifting Theorem (s-shifting): L{e^(at) f(t)} = F(s-a). Multiplication by e^(at) in the time domain shifts the transform by a in the s-domain."
        },
        {
            "question": "Compute L{t^2 e^(3t)}.",
            "options": ["2/(s-3)^3", "2/(s+3)^3", "1/(s-3)^3", "6/(s-3)^4"],
            "answer": 0,
            "explanation": "Using the first shifting theorem: L{t^2 e^(3t)} = L{t^2}|_{s replaced by s-3} = 2!/( s-3)^3 = 2/(s-3)^3, valid for s > 3."
        },
        {
            "question": "A sufficient condition for the existence of the Laplace Transform of f(t) is that f(t) is:",
            "options": [
                "Continuous everywhere",
                "Differentiable everywhere",
                "Piecewise continuous and of exponential order",
                "Bounded for all t >= 0"
            ],
            "answer": 2,
            "explanation": "A sufficient condition is that f(t) is piecewise continuous on every finite interval [0, T] and of exponential order, meaning |f(t)| <= Me^(ct) for some constants M, c and all sufficiently large t."
        },
        {
            "question": "The Laplace Transform L{sin(at)} is:",
            "options": ["s/(s^2+a^2)", "a/(s^2+a^2)", "a/(s^2-a^2)", "s/(s^2-a^2)"],
            "answer": 1,
            "explanation": "L{sin(at)} = a/(s^2+a^2) for s > 0. This is derived by integrating e^(-st) sin(at) by parts twice and solving the resulting equation."
        },
        {
            "question": "If L{f(t)} = F(s), what is L{f(ct)} where c > 0?",
            "options": ["cF(cs)", "(1/c)F(s/c)", "F(s/c)", "F(s-c)"],
            "answer": 1,
            "explanation": "This is the change of scale property: L{f(ct)} = (1/c)F(s/c). Substituting u = ct in the integral gives the factor 1/c and replaces s with s/c."
        }
    ],
    "14-11": [
        {
            "question": "If L{f(t)} = F(s), then L{f'(t)} equals:",
            "options": ["sF(s)", "sF(s) - f(0)", "sF(s) + f(0)", "F(s)/s"],
            "answer": 1,
            "explanation": "L{f'(t)} = sF(s) - f(0). This is obtained by integrating by parts: int_0^inf e^(-st) f'(t) dt = [e^(-st) f(t)]_0^inf + s int_0^inf e^(-st) f(t) dt = -f(0) + sF(s)."
        },
        {
            "question": "The Laplace Transform of f''(t) in terms of F(s) = L{f(t)} is:",
            "options": [
                "s^2 F(s) - sf(0) - f'(0)",
                "s^2 F(s) - f(0)",
                "s^2 F(s) + sf(0) + f'(0)",
                "s^2 F(s) - sf'(0) - f(0)"
            ],
            "answer": 0,
            "explanation": "L{f''(t)} = s^2 F(s) - sf(0) - f'(0). This follows by applying the derivative property twice: L{f''(t)} = sL{f'(t)} - f'(0) = s[sF(s) - f(0)] - f'(0)."
        },
        {
            "question": "If L{f(t)} = F(s), then L{t f(t)} equals:",
            "options": ["F'(s)", "-F'(s)", "sF(s)", "-sF(s)"],
            "answer": 1,
            "explanation": "Multiplication by t corresponds to differentiation in the s-domain with a sign change: L{t f(t)} = -F'(s) = -dF/ds. This follows from differentiating the Laplace integral with respect to s."
        },
        {
            "question": "Find L{t sin(2t)}.",
            "options": [
                "4s/(s^2+4)^2",
                "2s/(s^2+4)^2",
                "(s^2-4)/(s^2+4)^2",
                "4/(s^2+4)^2"
            ],
            "answer": 0,
            "explanation": "L{sin(2t)} = 2/(s^2+4). Using L{t f(t)} = -dF/ds: -d/ds[2/(s^2+4)] = -2*(-2s)/(s^2+4)^2 = 4s/(s^2+4)^2."
        },
        {
            "question": "The Laplace Transform of the unit step function u(t-a) for a > 0 is:",
            "options": ["e^(-as)/s", "e^(as)/s", "1/(s-a)", "e^(-as)"],
            "answer": 0,
            "explanation": "L{u(t-a)} = int_a^inf e^(-st) dt = e^(-as)/s for s > 0. The unit step function is 0 for t < a and 1 for t >= a."
        },
        {
            "question": "Find L{t^2 cos(t)}.",
            "options": [
                "2s(s^2-3)/(s^2+1)^3",
                "(2s^3-6s)/(s^2+1)^3",
                "2(s^3-3s)/(s^2+1)^3",
                "All of the above are equivalent"
            ],
            "answer": 3,
            "explanation": "L{cos(t)} = s/(s^2+1). Using L{t^n f(t)} = (-1)^n d^n F/ds^n, we differentiate s/(s^2+1) twice. All three options simplify to the same expression: 2s(s^2-3)/(s^2+1)^3."
        },
        {
            "question": "The Laplace Transform of the Dirac delta function delta(t-a) for a > 0 is:",
            "options": ["1", "e^(-as)", "e^(as)", "1/s"],
            "answer": 1,
            "explanation": "L{delta(t-a)} = int_0^inf e^(-st) delta(t-a) dt = e^(-as) by the sifting property of the delta function."
        },
        {
            "question": "If L{f(t)} = F(s), then L{int_0^t f(u) du} equals:",
            "options": ["sF(s)", "F(s)/s", "F(s) - f(0)/s", "sF(s) - F(0)"],
            "answer": 1,
            "explanation": "Integration in the time domain corresponds to division by s in the s-domain: L{int_0^t f(u) du} = F(s)/s. This is sometimes called the integration property."
        },
        {
            "question": "The Laplace Transform of the function f(t) = t^3 is:",
            "options": ["3/s^4", "6/s^4", "6/s^3", "3!/s^3"],
            "answer": 1,
            "explanation": "L{t^3} = 3!/s^(3+1) = 6/s^4 for s > 0. Using the formula L{t^n} = n!/s^(n+1) with n = 3."
        },
        {
            "question": "If f(t) is a periodic function with period T, then L{f(t)} equals:",
            "options": [
                "int_0^T e^(-st) f(t) dt / (1 - e^(-sT))",
                "int_0^inf e^(-st) f(t) dt / T",
                "T * int_0^T e^(-st) f(t) dt",
                "int_0^T e^(-st) f(t) dt"
            ],
            "answer": 0,
            "explanation": "For a periodic function with period T: L{f(t)} = [1/(1 - e^(-sT))] * int_0^T e^(-st) f(t) dt. This is obtained by splitting the integral into intervals of length T and using the geometric series."
        }
    ],
    "14-12": [
        {
            "question": "The inverse Laplace Transform L^{-1}{1/s} is:",
            "options": ["t", "1", "e^t", "delta(t)"],
            "answer": 1,
            "explanation": "Since L{1} = 1/s, it follows that L^{-1}{1/s} = 1 (the constant function for t >= 0)."
        },
        {
            "question": "Find L^{-1}{1/(s-3)}.",
            "options": ["e^(-3t)", "e^(3t)", "3e^t", "te^(3t)"],
            "answer": 1,
            "explanation": "Since L{e^(at)} = 1/(s-a), we have L^{-1}{1/(s-3)} = e^(3t)."
        },
        {
            "question": "L^{-1}{s/(s^2+9)} equals:",
            "options": ["sin(3t)", "cos(3t)", "3sin(3t)", "(1/3)sin(3t)"],
            "answer": 1,
            "explanation": "Since L{cos(at)} = s/(s^2+a^2), we have L^{-1}{s/(s^2+9)} = cos(3t) where a = 3."
        },
        {
            "question": "The method of partial fractions in inverse Laplace Transform is used when F(s) is a:",
            "options": [
                "Polynomial in s",
                "Rational function (ratio of two polynomials) in s",
                "Transcendental function of s",
                "Constant"
            ],
            "answer": 1,
            "explanation": "Partial fraction decomposition applies to rational functions P(s)/Q(s) where the degree of P is less than the degree of Q. The function is broken into simpler fractions whose inverse transforms are known."
        },
        {
            "question": "Find L^{-1}{5/(s^2+25)}.",
            "options": ["sin(5t)", "cos(5t)", "5sin(5t)", "(1/5)sin(5t)"],
            "answer": 0,
            "explanation": "L^{-1}{a/(s^2+a^2)} = sin(at). Here a = 5, so L^{-1}{5/(s^2+25)} = sin(5t)."
        },
        {
            "question": "Find L^{-1}{(s+1)/((s+1)^2+4)}.",
            "options": ["e^(-t) cos(2t)", "e^(-t) sin(2t)", "e^t cos(2t)", "cos(2t)"],
            "answer": 0,
            "explanation": "Using the first shifting theorem in reverse: L^{-1}{F(s-a)} = e^(at) L^{-1}{F(s)}. Here F(s) = s/(s^2+4), so L^{-1}{(s+1)/((s+1)^2+4)} = e^(-t) cos(2t)."
        },
        {
            "question": "Find L^{-1}{1/(s^2(s+1))} using partial fractions.",
            "options": [
                "t - 1 + e^(-t)",
                "1 - t + e^(-t)",
                "-1 + t + e^(-t)",
                "t + 1 - e^(-t)"
            ],
            "answer": 0,
            "explanation": "Partial fractions: 1/(s^2(s+1)) = A/s + B/s^2 + C/(s+1). Solving: A = -1, B = 1, C = 1. So L^{-1} = -1 + t + e^(-t) = t - 1 + e^(-t)."
        },
        {
            "question": "L^{-1}{2!/(s-4)^3} equals:",
            "options": ["t^2 e^(4t)", "t^2 e^(-4t)", "2t e^(4t)", "t^3 e^(4t)/3"],
            "answer": 0,
            "explanation": "L{t^n e^(at)} = n!/(s-a)^(n+1). Here n = 2, a = 4, so L^{-1}{2!/(s-4)^3} = t^2 e^(4t)."
        },
        {
            "question": "The Heaviside expansion formula is used to find inverse Laplace Transform when Q(s) has:",
            "options": [
                "Repeated roots only",
                "All distinct linear roots",
                "Complex roots only",
                "Quadratic factors only"
            ],
            "answer": 1,
            "explanation": "The Heaviside expansion formula gives L^{-1}{P(s)/Q(s)} = sum_{i=1}^{n} P(a_i)/Q'(a_i) * e^(a_i * t) when Q(s) has n distinct roots a_1, a_2, ..., a_n."
        },
        {
            "question": "Find L^{-1}{(3s+7)/(s^2+2s+5)}.",
            "options": [
                "3e^(-t) cos(2t) + 2e^(-t) sin(2t)",
                "3e^(-t) cos(2t) + e^(-t) sin(2t)",
                "e^(-t)(3cos(2t) + 2sin(2t))",
                "Both A and C"
            ],
            "answer": 3,
            "explanation": "Completing the square: s^2+2s+5 = (s+1)^2+4. Rewrite: (3s+7)/((s+1)^2+4) = (3(s+1)+4)/((s+1)^2+4) = 3(s+1)/((s+1)^2+4) + 4/((s+1)^2+4). Inverse: 3e^(-t)cos(2t) + 2e^(-t)sin(2t). Options A and C are identical."
        }
    ],
    "14-13": [
        {
            "question": "The Convolution of f(t) and g(t), denoted f * g, is defined as:",
            "options": [
                "int_0^t f(u) g(t-u) du",
                "int_0^inf f(u) g(u) du",
                "f(t) * g(t)",
                "int_0^t f(u) g(u) du"
            ],
            "answer": 0,
            "explanation": "The convolution is defined as (f * g)(t) = int_0^t f(u) g(t-u) du. It combines two functions into a single function by integrating the product of one with a shifted and reversed version of the other."
        },
        {
            "question": "The Convolution Theorem states that L{f * g} equals:",
            "options": ["F(s) + G(s)", "F(s) * G(s)", "F(s) / G(s)", "F(s) - G(s)"],
            "answer": 1,
            "explanation": "The Convolution Theorem states that L{f * g} = F(s) * G(s), i.e., convolution in the time domain corresponds to multiplication in the s-domain."
        },
        {
            "question": "The Second Shifting Theorem states that if L{f(t)} = F(s), then L{f(t-a) u(t-a)} equals:",
            "options": ["e^(-as) F(s)", "e^(as) F(s)", "F(s-a)", "F(s+a)"],
            "answer": 0,
            "explanation": "The Second Shifting Theorem (t-shifting): L{f(t-a) u(t-a)} = e^(-as) F(s). Shifting a function by a in time corresponds to multiplication by e^(-as) in the s-domain."
        },
        {
            "question": "Using the Convolution Theorem, find L^{-1}{1/(s(s+1))}.",
            "options": [
                "1 - e^(-t)",
                "e^(-t) - 1",
                "t e^(-t)",
                "1 + e^(-t)"
            ],
            "answer": 0,
            "explanation": "1/(s(s+1)) = (1/s) * (1/(s+1)) = F(s) * G(s). So L^{-1} = f * g = int_0^t 1 * e^(-u) du = [-e^(-u)]_0^t = 1 - e^(-t)."
        },
        {
            "question": "Convolution is commutative, meaning f * g equals:",
            "options": ["g / f", "g * f", "f - g", "f + g"],
            "answer": 1,
            "explanation": "Convolution is commutative: f * g = g * f. This can be proved by substituting v = t - u in the convolution integral."
        },
        {
            "question": "If L{f(t)} = F(s), then L^{-1}{e^(-3s)/s^2} equals:",
            "options": [
                "(t-3) u(t-3)",
                "t^2 u(t-3)/2",
                "t u(t-3)",
                "(t-3)^2 u(t-3)"
            ],
            "answer": 0,
            "explanation": "L^{-1}{1/s^2} = t. By the second shifting theorem, L^{-1}{e^(-3s) F(s)} = f(t-3) u(t-3). So L^{-1}{e^(-3s)/s^2} = (t-3) u(t-3)."
        },
        {
            "question": "Using convolution, evaluate int_0^t sin(u) cos(t-u) du.",
            "options": [
                "(1/2) t sin(t)",
                "sin(t)/2",
                "(1/2) t cos(t)",
                "t sin(t)"
            ],
            "answer": 0,
            "explanation": "This is the convolution sin(t) * cos(t). L{sin(t)} * L{cos(t)} = [1/(s^2+1)] * [s/(s^2+1)] = s/(s^2+1)^2. Using L{t sin(t)} = 2s/(s^2+1)^2, we get L^{-1}{s/(s^2+1)^2} = (1/2) t sin(t)."
        },
        {
            "question": "L^{-1}{e^(-2s) * 3/(s^2+9)} equals:",
            "options": [
                "3sin(3t) u(t-2)",
                "sin(3(t-2)) u(t-2)",
                "3cos(3(t-2)) u(t-2)",
                "3sin(3t-6) u(t-2)"
            ],
            "answer": 1,
            "explanation": "L^{-1}{3/(s^2+9)} = sin(3t). By the second shifting theorem: L^{-1}{e^(-2s) * 3/(s^2+9)} = sin(3(t-2)) u(t-2). Note that 3/(s^2+9) = (3/3) * 3/(s^2+9) already has the form a/(s^2+a^2) with coefficient 1."
        },
        {
            "question": "The convolution integral int_0^t e^u * e^(2(t-u)) du evaluates to:",
            "options": [
                "e^(2t) - e^t",
                "e^(2t)(e^(-t) - 1)",
                "e^t(e^t - 1)",
                "Both A and A"
            ],
            "answer": 0,
            "explanation": "int_0^t e^u * e^(2(t-u)) du = e^(2t) int_0^t e^u * e^(-2u) du = e^(2t) int_0^t e^(-u) du = e^(2t)[-e^(-u)]_0^t = e^(2t)(1 - e^(-t)) = e^(2t) - e^t."
        },
        {
            "question": "If L^{-1}{F(s)} = f(t), then L^{-1}{F(s-a)} equals:",
            "options": [
                "e^(-at) f(t)",
                "e^(at) f(t)",
                "f(t-a) u(t-a)",
                "f(t+a)"
            ],
            "answer": 1,
            "explanation": "This is the inverse form of the First Shifting Theorem: if L{f(t)} = F(s), then L{e^(at) f(t)} = F(s-a), so L^{-1}{F(s-a)} = e^(at) f(t)."
        }
    ],
    "14-14": [
        {
            "question": "To solve the ODE y' + 2y = e^(-t) with y(0) = 1 using Laplace Transform, the first step yields:",
            "options": [
                "sY(s) - 1 + 2Y(s) = 1/(s+1)",
                "sY(s) + 2Y(s) = 1/(s+1)",
                "s^2 Y(s) - 1 + 2Y(s) = 1/(s+1)",
                "sY(s) - 1 + 2Y(s) = 1/(s-1)"
            ],
            "answer": 0,
            "explanation": "Taking the Laplace Transform: L{y'} + 2L{y} = L{e^(-t)} gives sY(s) - y(0) + 2Y(s) = 1/(s+1). With y(0) = 1: sY(s) - 1 + 2Y(s) = 1/(s+1)."
        },
        {
            "question": "Solve y' - y = 0 with y(0) = 3 using Laplace Transform.",
            "options": ["y = 3e^t", "y = 3e^(-t)", "y = e^(3t)", "y = 3t"],
            "answer": 0,
            "explanation": "Taking Laplace Transform: sY - 3 - Y = 0, so Y(s-1) = 3, Y = 3/(s-1). Inverse: y = 3e^t."
        },
        {
            "question": "The main advantage of using Laplace Transform to solve linear ODEs with constant coefficients is:",
            "options": [
                "It always gives exact solutions",
                "It converts the ODE into an algebraic equation in s",
                "It eliminates the need for initial conditions",
                "It works only for homogeneous equations"
            ],
            "answer": 1,
            "explanation": "The Laplace Transform converts a linear ODE with constant coefficients into an algebraic equation in s. Differentiation becomes multiplication by s, making the problem purely algebraic."
        },
        {
            "question": "Solve y'' + 4y = 0 with y(0) = 0, y'(0) = 2 using Laplace Transform.",
            "options": [
                "y = sin(2t)",
                "y = cos(2t)",
                "y = 2sin(2t)",
                "y = 2cos(2t)"
            ],
            "answer": 0,
            "explanation": "Taking Laplace Transform: s^2 Y - 0 - 2 + 4Y = 0, so Y(s^2+4) = 2, Y = 2/(s^2+4). Inverse: y = sin(2t)."
        },
        {
            "question": "For the ODE y'' + y' - 2y = 0 with y(0) = 1 and y'(0) = 0, the Laplace Transform gives Y(s) =:",
            "options": [
                "(s+1)/((s+2)(s-1))",
                "(s+1)/(s^2+s-2)",
                "Both A and B",
                "s/(s^2+s-2)"
            ],
            "answer": 2,
            "explanation": "L: s^2 Y - s - 0 + sY - 1 - 2Y = 0, so Y(s^2+s-2) = s+1, Y = (s+1)/(s^2+s-2) = (s+1)/((s+2)(s-1)). Both forms are equivalent."
        },
        {
            "question": "Solve y' + y = delta(t-2) with y(0) = 0 using Laplace Transform.",
            "options": [
                "y = e^(-(t-2)) u(t-2)",
                "y = e^(-t) u(t-2)",
                "y = e^(-2t)",
                "y = u(t-2)"
            ],
            "answer": 0,
            "explanation": "L{y'} + L{y} = L{delta(t-2)} gives (s+1)Y = e^(-2s). So Y = e^(-2s)/(s+1). Inverse using second shifting: y = e^(-(t-2)) u(t-2)."
        },
        {
            "question": "When solving a second-order ODE y'' + py' + qy = f(t) using Laplace Transform, the initial conditions are:",
            "options": [
                "Ignored and found later",
                "Incorporated automatically during the transform",
                "Applied separately after finding the general solution",
                "Not required"
            ],
            "answer": 1,
            "explanation": "A key advantage of the Laplace Transform method is that initial conditions are automatically incorporated when transforming derivatives: L{y'} = sY - y(0) and L{y''} = s^2 Y - sy(0) - y'(0)."
        },
        {
            "question": "Solve ty'' - y' = 0, t > 0, with y(0) = 0 using Laplace Transform. The transform Y(s) satisfies:",
            "options": [
                "dY/ds + (2s-1)/s * Y = 0 (needs ODE in s)",
                "-(d/ds)(s^2 Y) - sY = 0",
                "s^2 Y - sY = 0",
                "The Laplace method cannot be applied directly"
            ],
            "answer": 0,
            "explanation": "Since L{t f(t)} = -dF/ds, the term ty'' transforms to -d/ds[s^2 Y - sy(0) - y'(0)]. This yields a first-order ODE in Y(s), showing how the Laplace Transform converts variable-coefficient ODEs into simpler equations in s."
        },
        {
            "question": "The transfer function H(s) of a linear system described by y'' + 3y' + 2y = f(t) with zero initial conditions is:",
            "options": [
                "1/(s^2+3s+2)",
                "s^2+3s+2",
                "(s+1)(s+2)",
                "s/(s^2+3s+2)"
            ],
            "answer": 0,
            "explanation": "With zero initial conditions: (s^2+3s+2)Y(s) = F(s). The transfer function H(s) = Y(s)/F(s) = 1/(s^2+3s+2) = 1/((s+1)(s+2))."
        },
        {
            "question": "Solve the system y' + 2y = 4t with y(0) = 0 using Laplace Transform. The solution y(t) is:",
            "options": [
                "2t - 1 + e^(-2t)",
                "2t + 1 - e^(-2t)",
                "4t - 2 + 2e^(-2t)",
                "t^2 - t + e^(-2t)"
            ],
            "answer": 0,
            "explanation": "L: sY + 2Y = 4/s^2, Y = 4/(s^2(s+2)). Partial fractions: 4/(s^2(s+2)) = A/s + B/s^2 + C/(s+2). Solving: A = -1, B = 2, C = 1. So y = -1 + 2t + e^(-2t) = 2t - 1 + e^(-2t)."
        }
    ],
    "14-15": [
        {
            "question": "The Fourier series of a periodic function f(x) with period 2L is given by:",
            "options": [
                "f(x) = a_0 + sum_{n=1}^{inf} [a_n cos(n*pi*x/L) + b_n sin(n*pi*x/L)]",
                "f(x) = a_0/2 + sum_{n=1}^{inf} [a_n cos(n*pi*x/L) + b_n sin(n*pi*x/L)]",
                "f(x) = sum_{n=0}^{inf} a_n cos(n*pi*x/L)",
                "f(x) = sum_{n=1}^{inf} b_n sin(n*pi*x/L)"
            ],
            "answer": 1,
            "explanation": "The Fourier series is f(x) = a_0/2 + sum_{n=1}^{inf} [a_n cos(n*pi*x/L) + b_n sin(n*pi*x/L)]. The factor 1/2 with a_0 comes from the Euler formulas for Fourier coefficients."
        },
        {
            "question": "The Euler formula for the Fourier coefficient a_0 for a function with period 2L is:",
            "options": [
                "a_0 = (1/L) int_{-L}^{L} f(x) dx",
                "a_0 = (2/L) int_{-L}^{L} f(x) dx",
                "a_0 = int_{-L}^{L} f(x) dx",
                "a_0 = (1/2L) int_{-L}^{L} f(x) dx"
            ],
            "answer": 0,
            "explanation": "a_0 = (1/L) int_{-L}^{L} f(x) dx. Since the Fourier series uses a_0/2 as the constant term, the average value of f(x) over one period is a_0/2."
        },
        {
            "question": "For the Fourier series of f(x) = x on (-pi, pi), which coefficients are zero?",
            "options": [
                "All b_n are zero",
                "All a_n are zero (including a_0)",
                "All a_n for n >= 1 are zero but a_0 is not",
                "No coefficients are zero"
            ],
            "answer": 1,
            "explanation": "f(x) = x is an odd function on (-pi, pi). For odd functions, all cosine coefficients a_n = 0 (including a_0) because the integrand f(x)cos(nx) is odd. Only sine terms survive."
        },
        {
            "question": "The Fourier coefficient b_n for f(x) = x on (-pi, pi) with period 2*pi is:",
            "options": [
                "(-1)^(n+1) * 2/n",
                "(-1)^n * 2/n",
                "2/(n*pi)",
                "(-1)^(n+1) / n"
            ],
            "answer": 0,
            "explanation": "b_n = (1/pi) int_{-pi}^{pi} x sin(nx) dx. Integrating by parts: b_n = (1/pi) * 2pi(-1)^(n+1)/n = (-1)^(n+1) * 2/n."
        },
        {
            "question": "A function f(x) has a Fourier series containing only cosine terms when f(x) is:",
            "options": [
                "An odd function",
                "An even function",
                "A periodic function",
                "A continuous function"
            ],
            "answer": 1,
            "explanation": "For an even function f(-x) = f(x), the integrals for b_n vanish because f(x)sin(nx) is odd. Only cosine terms (and the constant a_0/2) remain in the Fourier series."
        },
        {
            "question": "At a point of discontinuity x_0, the Fourier series converges to:",
            "options": [
                "f(x_0)",
                "[f(x_0^+) + f(x_0^-)]/2",
                "f(x_0^+)",
                "f(x_0^-)"
            ],
            "answer": 1,
            "explanation": "By the Dirichlet conditions, at a point of discontinuity the Fourier series converges to the average of the left and right limits: [f(x_0^+) + f(x_0^-)]/2."
        },
        {
            "question": "Find the Fourier coefficient a_0 for f(x) = |x| on (-pi, pi).",
            "options": ["0", "pi/2", "pi", "2"],
            "answer": 2,
            "explanation": "a_0 = (1/pi) int_{-pi}^{pi} |x| dx = (1/pi) * 2 int_0^{pi} x dx = (1/pi) * 2 * [x^2/2]_0^{pi} = (1/pi) * pi^2 = pi."
        },
        {
            "question": "The Dirichlet conditions for the existence of a Fourier series require that f(x):",
            "options": [
                "Is continuous everywhere",
                "Has a finite number of maxima, minima, and discontinuities in one period, and int |f(x)| dx is finite",
                "Is differentiable everywhere",
                "Is a polynomial function"
            ],
            "answer": 1,
            "explanation": "The Dirichlet conditions are: (1) f(x) is single-valued and bounded, (2) f(x) has at most a finite number of maxima, minima, and discontinuities in each period, and (3) int |f(x)| dx over one period is finite."
        },
        {
            "question": "The Fourier series of f(x) = x^2 on (-pi, pi) is:",
            "options": [
                "pi^2/3 + sum_{n=1}^{inf} (4(-1)^n / n^2) cos(nx)",
                "sum_{n=1}^{inf} (2(-1)^(n+1) / n) sin(nx)",
                "pi^2/3 + sum_{n=1}^{inf} (2/n^2) cos(nx)",
                "pi^2/6 + sum_{n=1}^{inf} (-1)^n cos(nx)"
            ],
            "answer": 0,
            "explanation": "f(x) = x^2 is even, so b_n = 0. a_0 = (1/pi) int_{-pi}^{pi} x^2 dx = 2pi^2/3. a_n = (1/pi) int_{-pi}^{pi} x^2 cos(nx) dx = 4(-1)^n/n^2. So f(x) = pi^2/3 + sum 4(-1)^n cos(nx)/n^2."
        },
        {
            "question": "The Euler formula for b_n (for period 2*pi) is:",
            "options": [
                "b_n = (1/pi) int_{-pi}^{pi} f(x) cos(nx) dx",
                "b_n = (1/pi) int_{-pi}^{pi} f(x) sin(nx) dx",
                "b_n = (2/pi) int_0^{pi} f(x) sin(nx) dx",
                "b_n = int_{-pi}^{pi} f(x) sin(nx) dx"
            ],
            "answer": 1,
            "explanation": "The Euler formula for the sine coefficients is b_n = (1/pi) int_{-pi}^{pi} f(x) sin(nx) dx. This follows from the orthogonality of sine and cosine functions."
        }
    ],
    "14-16": [
        {
            "question": "A half-range Fourier cosine series for f(x) on (0, L) represents f(x) as:",
            "options": [
                "a_0/2 + sum_{n=1}^{inf} a_n cos(n*pi*x/L)",
                "sum_{n=1}^{inf} b_n sin(n*pi*x/L)",
                "a_0 + sum_{n=1}^{inf} a_n cos(nx)",
                "sum_{n=0}^{inf} a_n cos(n*pi*x/L)"
            ],
            "answer": 0,
            "explanation": "The half-range cosine series extends f(x) as an even function and represents it as a_0/2 + sum_{n=1}^{inf} a_n cos(n*pi*x/L) on (0, L)."
        },
        {
            "question": "To obtain a half-range sine series for f(x) defined on (0, L), we extend f(x) as:",
            "options": [
                "An even function on (-L, L)",
                "An odd function on (-L, L)",
                "A periodic function directly",
                "A constant function on (-L, 0)"
            ],
            "answer": 1,
            "explanation": "For a half-range sine series, f(x) is extended as an odd function: f(-x) = -f(x) on (-L, 0). This ensures all cosine coefficients vanish, leaving only sine terms."
        },
        {
            "question": "The coefficient a_n in the half-range cosine series on (0, L) is:",
            "options": [
                "(1/L) int_0^L f(x) cos(n*pi*x/L) dx",
                "(2/L) int_0^L f(x) cos(n*pi*x/L) dx",
                "(1/L) int_{-L}^L f(x) cos(n*pi*x/L) dx",
                "(2/L) int_0^L f(x) sin(n*pi*x/L) dx"
            ],
            "answer": 1,
            "explanation": "For the half-range cosine series: a_n = (2/L) int_0^L f(x) cos(n*pi*x/L) dx. The factor 2/L (rather than 1/L) arises because we integrate over the half-interval (0, L) instead of (-L, L)."
        },
        {
            "question": "Find the half-range sine series of f(x) = 1 on (0, pi). The coefficient b_n is:",
            "options": [
                "2/(n*pi) for all n",
                "2(1 - (-1)^n)/(n*pi)",
                "0 for even n, 4/(n*pi) for odd n",
                "Both B and C"
            ],
            "answer": 3,
            "explanation": "b_n = (2/pi) int_0^pi sin(nx) dx = (2/pi)[-cos(nx)/n]_0^pi = 2(1 - (-1)^n)/(n*pi). For even n, (-1)^n = 1 so b_n = 0. For odd n, b_n = 4/(n*pi). Options B and C are equivalent."
        },
        {
            "question": "The half-range cosine series of f(x) = x on (0, pi) has a_0 equal to:",
            "options": ["pi/2", "pi", "0", "2/pi"],
            "answer": 1,
            "explanation": "a_0 = (2/pi) int_0^pi x dx = (2/pi) * [x^2/2]_0^pi = (2/pi) * pi^2/2 = pi."
        },
        {
            "question": "In the half-range cosine series of f(x) = x on (0, pi), the coefficient a_n for n >= 1 is:",
            "options": [
                "2((-1)^n - 1)/(n^2 * pi)",
                "0 for all n",
                "-4/(n^2 * pi) for odd n, 0 for even n",
                "Both A and C"
            ],
            "answer": 3,
            "explanation": "a_n = (2/pi) int_0^pi x cos(nx) dx = (2/pi)[x sin(nx)/n + cos(nx)/n^2]_0^pi = (2/pi)((-1)^n - 1)/n^2. For even n: a_n = 0. For odd n: a_n = -4/(n^2 pi). A and C are equivalent."
        },
        {
            "question": "The half-range sine series of f(x) = x on (0, L) converges to what value at x = 0?",
            "options": [
                "0",
                "L/2",
                "f(0) = 0",
                "Both A and C"
            ],
            "answer": 3,
            "explanation": "The half-range sine series has all terms sin(n*pi*x/L) which are zero at x = 0. Also f(0) = 0. The series converges to 0 at x = 0, which equals f(0). Both A and C express this."
        },
        {
            "question": "The half-range sine series of f(x) = x on (0, pi) is:",
            "options": [
                "sum_{n=1}^{inf} (-1)^(n+1) * (2/n) sin(nx)",
                "sum_{n=1}^{inf} (2/n) sin(nx)",
                "sum_{n=1}^{inf} (-1)^n * (2/n) sin(nx)",
                "(2/pi) sum_{n=1}^{inf} sin(nx)/n"
            ],
            "answer": 0,
            "explanation": "b_n = (2/pi) int_0^pi x sin(nx) dx. Integrating by parts: b_n = (2/pi)[-x cos(nx)/n + sin(nx)/n^2]_0^pi = (2/pi)(-pi(-1)^n/n) = -2(-1)^n/n = 2(-1)^(n+1)/n."
        },
        {
            "question": "A function f(x) = pi - x on (0, pi) has its half-range cosine series with a_0 =:",
            "options": ["pi", "pi/2", "0", "2pi"],
            "answer": 0,
            "explanation": "a_0 = (2/pi) int_0^pi (pi - x) dx = (2/pi)[pi*x - x^2/2]_0^pi = (2/pi)(pi^2 - pi^2/2) = (2/pi)(pi^2/2) = pi."
        },
        {
            "question": "The advantage of half-range expansions over full-range Fourier series is:",
            "options": [
                "They converge faster always",
                "They allow choosing either a pure cosine or pure sine series for functions defined on a half-interval",
                "They require no integration",
                "They work for non-periodic functions only"
            ],
            "answer": 1,
            "explanation": "Half-range expansions allow representing a function defined only on (0, L) as either a pure cosine series (even extension) or a pure sine series (odd extension), giving flexibility in choosing the form of the expansion."
        }
    ],
    "14-17": [
        {
            "question": "Parseval's theorem for Fourier series states that (1/L) int_{-L}^{L} |f(x)|^2 dx equals:",
            "options": [
                "a_0^2/4 + (1/2) sum_{n=1}^{inf} (a_n^2 + b_n^2)",
                "a_0^2/2 + sum_{n=1}^{inf} (a_n^2 + b_n^2)",
                "(a_0/2)^2 + sum_{n=1}^{inf} (a_n^2 + b_n^2)",
                "sum_{n=0}^{inf} (a_n^2 + b_n^2)"
            ],
            "answer": 1,
            "explanation": "Parseval's theorem: (1/L) int_{-L}^{L} |f(x)|^2 dx = a_0^2/2 + sum_{n=1}^{inf} (a_n^2 + b_n^2). This relates the energy of the signal in the time domain to the sum of squares of Fourier coefficients."
        },
        {
            "question": "Parseval's identity is a statement about the conservation of:",
            "options": [
                "Momentum",
                "Mass",
                "Energy (mean square value)",
                "Frequency"
            ],
            "answer": 2,
            "explanation": "Parseval's identity expresses conservation of energy: the total energy of a periodic signal (integral of |f|^2) equals the sum of energies in its frequency components (sum of squared Fourier coefficients)."
        },
        {
            "question": "Using Parseval's theorem on the Fourier series of f(x) = x on (-pi, pi), one can deduce that sum_{n=1}^{inf} 1/n^2 equals:",
            "options": ["pi^2/4", "pi^2/6", "pi^2/8", "pi^2/12"],
            "answer": 1,
            "explanation": "The Fourier series of f(x) = x has b_n = 2(-1)^(n+1)/n. By Parseval's theorem: (1/pi) int_{-pi}^pi x^2 dx = sum_{n=1}^{inf} b_n^2, giving 2pi^2/3 = sum 4/n^2, so sum 1/n^2 = pi^2/6."
        },
        {
            "question": "The Fourier series of f(x) converges uniformly to f(x) if f(x) is:",
            "options": [
                "Merely piecewise continuous",
                "Continuous and periodic with a piecewise continuous derivative",
                "Any L^2 function",
                "A step function"
            ],
            "answer": 1,
            "explanation": "Uniform convergence of the Fourier series requires f(x) to be continuous and periodic, with a piecewise continuous derivative. At discontinuities, only pointwise convergence to the average holds."
        },
        {
            "question": "The Gibbs phenomenon describes:",
            "options": [
                "Exponential decay of Fourier coefficients",
                "An overshoot of approximately 9% near a jump discontinuity that persists as more terms are added",
                "The divergence of Fourier series",
                "The rapid convergence at smooth points"
            ],
            "answer": 1,
            "explanation": "The Gibbs phenomenon is the persistent overshoot (about 8.9%) of the partial sums of a Fourier series near a jump discontinuity. This overshoot does not decrease as more terms are included; it only becomes narrower."
        },
        {
            "question": "For the Fourier series of f(x) = x^2 on (-pi, pi), Parseval's theorem gives sum_{n=1}^{inf} 1/n^4 =:",
            "options": ["pi^4/90", "pi^4/96", "pi^4/45", "pi^4/72"],
            "answer": 0,
            "explanation": "The Fourier series of x^2 has a_0 = 2pi^2/3 and a_n = 4(-1)^n/n^2. Parseval's theorem: (1/pi) int_{-pi}^pi x^4 dx = a_0^2/2 + sum a_n^2. Evaluating: 2pi^4/5 = 2pi^4/9 + 16 sum 1/n^4. Solving: sum 1/n^4 = pi^4/90."
        },
        {
            "question": "If f(x) is piecewise smooth on (-L, L), its Fourier coefficients a_n and b_n satisfy:",
            "options": [
                "They grow without bound",
                "They approach zero as n -> inf",
                "They remain constant",
                "They oscillate between -1 and 1"
            ],
            "answer": 1,
            "explanation": "The Riemann-Lebesgue lemma states that the Fourier coefficients of an integrable function tend to zero as n -> inf. This is a necessary condition for the Fourier series to converge."
        },
        {
            "question": "The rate of decay of Fourier coefficients depends on the smoothness of f(x). If f(x) is k times continuously differentiable, then a_n and b_n decay as:",
            "options": [
                "O(1/n)",
                "O(1/n^k)",
                "O(1/n^(k+1))",
                "O(e^(-n))"
            ],
            "answer": 2,
            "explanation": "If f is k times continuously differentiable (with periodic boundary conditions), then its Fourier coefficients decay as O(1/n^(k+1)). Smoother functions have faster-decaying coefficients."
        },
        {
            "question": "Using the Fourier series of f(x) = |x| on (-pi, pi) and Parseval's theorem, one can show that sum_{n=0}^{inf} 1/(2n+1)^4 equals:",
            "options": ["pi^4/96", "pi^4/90", "pi^4/48", "pi^4/64"],
            "answer": 0,
            "explanation": "f(x) = |x| has a_0 = pi, a_n = 2((-1)^n - 1)/(pi n^2) (nonzero only for odd n). Parseval's: (1/pi) int_{-pi}^pi x^2 dx = a_0^2/2 + sum a_n^2. This yields sum_{odd n} 1/n^4 = sum_{m=0}^{inf} 1/(2m+1)^4 = pi^4/96."
        },
        {
            "question": "The Bessel inequality states that:",
            "options": [
                "a_0^2/2 + sum_{n=1}^{inf} (a_n^2 + b_n^2) <= (1/L) int_{-L}^L |f(x)|^2 dx",
                "a_0^2/2 + sum_{n=1}^{inf} (a_n^2 + b_n^2) >= (1/L) int_{-L}^L |f(x)|^2 dx",
                "sum a_n^2 = sum b_n^2",
                "All Fourier coefficients are positive"
            ],
            "answer": 0,
            "explanation": "Bessel's inequality states that the sum of squares of Fourier coefficients is at most the energy of the function. Parseval's theorem strengthens this to an equality for L^2 functions (completeness of the Fourier system)."
        }
    ],
    "14-18": [
        {
            "question": "Fourier series can be used to solve the one-dimensional heat equation u_t = c^2 u_xx by the method of:",
            "options": [
                "Variation of parameters",
                "Separation of variables",
                "Undetermined coefficients",
                "Laplace Transform only"
            ],
            "answer": 1,
            "explanation": "The standard method is separation of variables: assume u(x, t) = X(x)T(t), which leads to X''/X = T'/(c^2 T) = -lambda. The spatial part yields a Fourier series expansion."
        },
        {
            "question": "In the solution of the heat equation u_t = k u_xx on (0, L) with u(0,t) = u(L,t) = 0, the time-dependent part T_n(t) is:",
            "options": [
                "e^(n^2 pi^2 k t / L^2)",
                "e^(-n^2 pi^2 k t / L^2)",
                "sin(n^2 pi^2 k t / L^2)",
                "cos(n^2 pi^2 k t / L^2)"
            ],
            "answer": 1,
            "explanation": "Separation of variables gives T'(t)/kT(t) = -n^2 pi^2/L^2, so T_n(t) = e^(-n^2 pi^2 k t / L^2). The negative exponent ensures the temperature decays over time."
        },
        {
            "question": "A vibrating string of length L fixed at both ends satisfies the wave equation u_tt = c^2 u_xx. The natural frequencies of vibration are:",
            "options": [
                "f_n = nc/(2L) for n = 1, 2, 3, ...",
                "f_n = c/(nL) for n = 1, 2, 3, ...",
                "f_n = n^2 c / L",
                "f_n = c/L for all n"
            ],
            "answer": 0,
            "explanation": "Separation of variables with boundary conditions u(0,t) = u(L,t) = 0 gives spatial eigenvalues lambda_n = n*pi/L. The natural frequencies are f_n = (n*pi*c/L)/(2*pi) = nc/(2L)."
        },
        {
            "question": "In the steady-state temperature distribution u(x) in a rod of length L with u(0) = 0 and u(L) = T_0, the solution is:",
            "options": [
                "u(x) = T_0 sin(pi*x/L)",
                "u(x) = T_0 x/L",
                "u(x) = T_0 cos(pi*x/L)",
                "u(x) = T_0 e^(-x/L)"
            ],
            "answer": 1,
            "explanation": "Steady-state means u_t = 0, so u_xx = 0. The general solution is u(x) = Ax + B. Applying u(0) = 0 gives B = 0, and u(L) = T_0 gives A = T_0/L. Thus u(x) = T_0 x/L."
        },
        {
            "question": "Fourier series are used in signal processing to decompose a periodic signal into:",
            "options": [
                "Polynomial components",
                "Exponential components only",
                "Sinusoidal components at integer multiples of the fundamental frequency",
                "Random noise components"
            ],
            "answer": 2,
            "explanation": "Fourier series decomposes a periodic signal into a sum of sinusoidal components (harmonics) at integer multiples (n = 1, 2, 3, ...) of the fundamental frequency f_0 = 1/T, where T is the period."
        },
        {
            "question": "The solution of the wave equation u_tt = c^2 u_xx on (0, L) with u(x,0) = f(x), u_t(x,0) = 0, and u(0,t) = u(L,t) = 0 is:",
            "options": [
                "u(x,t) = sum_{n=1}^{inf} b_n sin(n*pi*x/L) sin(n*pi*c*t/L)",
                "u(x,t) = sum_{n=1}^{inf} b_n sin(n*pi*x/L) cos(n*pi*c*t/L)",
                "u(x,t) = sum_{n=1}^{inf} b_n cos(n*pi*x/L) cos(n*pi*c*t/L)",
                "u(x,t) = sum_{n=1}^{inf} b_n sin(n*pi*x/L) e^(-n*pi*c*t/L)"
            ],
            "answer": 1,
            "explanation": "With u_t(x,0) = 0, the time part must have zero derivative at t = 0, selecting cos over sin. The boundary conditions require sin(n*pi*x/L) for the spatial part. The b_n are determined by the Fourier sine series of f(x)."
        },
        {
            "question": "In solving Laplace's equation u_xx + u_yy = 0 in a rectangular region, the Fourier series is used to satisfy:",
            "options": [
                "The differential equation only",
                "The boundary conditions on one pair of sides",
                "The initial conditions",
                "None of the above"
            ],
            "answer": 1,
            "explanation": "In solving Laplace's equation by separation of variables, homogeneous boundary conditions on one pair of sides determine the eigenvalues, and the Fourier series is used to match the non-homogeneous boundary condition on the remaining side(s)."
        },
        {
            "question": "For the heat equation with initial condition u(x, 0) = f(x) on (0, L), the Fourier coefficients B_n in u(x,t) = sum B_n sin(n*pi*x/L) e^(-n^2 pi^2 k t/L^2) are found from:",
            "options": [
                "The full Fourier series of f(x)",
                "The half-range Fourier sine series of f(x)",
                "The half-range Fourier cosine series of f(x)",
                "The Laplace Transform of f(x)"
            ],
            "answer": 1,
            "explanation": "Since the solution uses sin(n*pi*x/L) (due to homogeneous Dirichlet boundary conditions), the coefficients B_n are determined by the half-range Fourier sine series: B_n = (2/L) int_0^L f(x) sin(n*pi*x/L) dx."
        },
        {
            "question": "A square wave of amplitude A and period 2L has a Fourier series containing:",
            "options": [
                "Both sine and cosine terms",
                "Only cosine terms",
                "Only sine terms with odd harmonics",
                "Only sine terms with all harmonics"
            ],
            "answer": 2,
            "explanation": "A symmetric square wave (odd function with half-wave symmetry) has a Fourier series containing only odd sine harmonics: f(x) = (4A/pi) sum_{n=1,3,5,...} (1/n) sin(n*pi*x/L)."
        },
        {
            "question": "The Fourier series solution of a PDE is preferred over other methods when the domain is:",
            "options": [
                "Irregular and unbounded",
                "A regular bounded region (rectangle, circle, etc.) with specific boundary conditions",
                "Infinite in all directions",
                "A single point"
            ],
            "answer": 1,
            "explanation": "Fourier series methods (via separation of variables) work best on regular bounded domains like rectangles, circles, and cylinders, where orthogonal eigenfunctions naturally arise from the geometry and boundary conditions."
        }
    ]
}

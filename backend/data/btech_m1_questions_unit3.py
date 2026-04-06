UNIT_3_4_QUESTIONS = {
    # =========================================================================
    # UNIT III: SERIES & DIFFERENTIAL EQUATIONS (Chapters 13-9 to 13-18)
    # =========================================================================

    "13-9": [
        # Infinite Series
        {
            "id": "q13-9-1",
            "question": "The series sum_{n=1}^{inf} 1/n^p converges if and only if:",
            "options": ["p > 0", "p > 1", "p >= 1", "p > 2"],
            "answer": 1,
            "explanation": "The p-series sum 1/n^p converges if and only if p > 1. At p = 1 it is the divergent harmonic series."
        },
        {
            "id": "q13-9-2",
            "question": "Using the ratio test on sum_{n=1}^{inf} n!/n^n, the limiting ratio L equals:",
            "options": ["1", "e", "1/e", "0"],
            "answer": 2,
            "explanation": "a_{n+1}/a_n = (n/(n+1))^n = (1/(1+1/n))^n -> 1/e as n -> inf. Since 1/e < 1, the series converges."
        },
        {
            "id": "q13-9-3",
            "question": "The radius of convergence of sum_{n=0}^{inf} x^n/n! is:",
            "options": ["0", "1", "e", "infinity"],
            "answer": 3,
            "explanation": "Applying the ratio test: |x|/(n+1) -> 0 for any finite x, so the series converges for all x. Thus R = infinity."
        },
        {
            "id": "q13-9-4",
            "question": "If lim_{n->inf} a_n != 0, then sum a_n:",
            "options": ["Converges", "Converges conditionally", "Diverges", "May converge or diverge"],
            "answer": 2,
            "explanation": "The nth-term test states that if lim a_n != 0 (or does not exist), then sum a_n diverges. This is a necessary condition for convergence."
        },
        {
            "id": "q13-9-5",
            "question": "The radius of convergence of sum_{n=1}^{inf} n*x^n is:",
            "options": ["0", "1", "1/e", "infinity"],
            "answer": 1,
            "explanation": "R = lim |c_n/c_{n+1}| = lim n/(n+1) = 1. The series converges for |x| < 1."
        },
        {
            "id": "q13-9-6",
            "question": "The alternating series sum_{n=1}^{inf} (-1)^{n+1}/n converges to:",
            "options": ["1", "e", "ln 2", "pi/4"],
            "answer": 2,
            "explanation": "The alternating harmonic series converges to ln 2 by the Taylor expansion of ln(1+x) at x = 1."
        },
        {
            "id": "q13-9-7",
            "question": "For the series sum_{n=1}^{inf} (2n)!/(4^n (n!)^2), the ratio test gives L = 1. Applying Raabe's test yields R =:",
            "options": ["1/2", "1", "3/2", "2"],
            "answer": 0,
            "explanation": "Computing n(a_n/a_{n+1} - 1) and taking the limit gives R = 1/2. Since R < 1, the series diverges."
        },
        {
            "id": "q13-9-8",
            "question": "The root test for sum_{n=1}^{inf} (n/(2n+1))^n gives L =:",
            "options": ["1/3", "1/2", "1", "2"],
            "answer": 1,
            "explanation": "(a_n)^{1/n} = n/(2n+1) -> 1/2 as n -> inf. Since L = 1/2 < 1, the series converges."
        },
        {
            "id": "q13-9-9",
            "question": "The interval of convergence of sum_{n=1}^{inf} x^n/n is:",
            "options": ["(-1, 1)", "[-1, 1)", "[-1, 1]", "(-1, 1]"],
            "answer": 1,
            "explanation": "R = 1. At x = -1: sum (-1)^n/n converges (Leibniz). At x = 1: sum 1/n diverges (harmonic). So the interval is [-1, 1)."
        },
        {
            "id": "q13-9-10",
            "question": "A series that converges but does not converge absolutely is called:",
            "options": ["Divergent", "Absolutely convergent", "Conditionally convergent", "Uniformly convergent"],
            "answer": 2,
            "explanation": "A series is conditionally convergent if sum a_n converges but sum |a_n| diverges. Example: the alternating harmonic series."
        },
    ],

    "13-10": [
        # Fourier Series
        {
            "id": "q13-10-1",
            "question": "The Fourier series of an even function f(x) on (-L, L) contains only:",
            "options": ["Sine terms", "Cosine terms", "Both sine and cosine terms", "Constant term only"],
            "answer": 1,
            "explanation": "An even function has b_n = 0 for all n, so its Fourier series contains only cosine terms (and the constant a_0/2)."
        },
        {
            "id": "q13-10-2",
            "question": "The Fourier coefficient a_0 for f(x) = x on (-pi, pi) is:",
            "options": ["0", "pi", "2pi", "1"],
            "answer": 0,
            "explanation": "f(x) = x is an odd function on (-pi, pi). For odd functions, all a_n = 0 including a_0, since the integrand x is odd over a symmetric interval."
        },
        {
            "id": "q13-10-3",
            "question": "Dirichlet conditions for the existence of a Fourier series include all EXCEPT:",
            "options": [
                "f(x) is periodic",
                "f(x) has a finite number of maxima and minima in one period",
                "f(x) has a finite number of discontinuities in one period",
                "f(x) must be differentiable everywhere"
            ],
            "answer": 3,
            "explanation": "Dirichlet conditions require f(x) to be periodic, piecewise continuous, with finitely many extrema and discontinuities. Differentiability everywhere is NOT required."
        },
        {
            "id": "q13-10-4",
            "question": "The half-range Fourier cosine series of f(x) on (0, L) is obtained by extending f(x) as:",
            "options": ["An odd function", "An even function", "A periodic function of period L", "A constant function"],
            "answer": 1,
            "explanation": "For a half-range cosine series, f(x) is extended as an even function to (-L, 0), which eliminates all sine terms."
        },
        {
            "id": "q13-10-5",
            "question": "Parseval's theorem for a Fourier series states that (1/L) integral_{-L}^{L} [f(x)]^2 dx equals:",
            "options": [
                "a_0^2/4 + sum (a_n^2 + b_n^2)",
                "a_0^2/2 + sum (a_n^2 + b_n^2)/2",
                "a_0^2/2 + sum (a_n^2 + b_n^2)",
                "sum (a_n^2 + b_n^2)"
            ],
            "answer": 1,
            "explanation": "Parseval's theorem: (1/L) integral_{-L}^{L} [f(x)]^2 dx = a_0^2/2 + sum_{n=1}^{inf} (a_n^2 + b_n^2)/2. This relates energy in the time domain to energy in the frequency domain."
        },
        {
            "id": "q13-10-6",
            "question": "The Fourier series of f(x) = |x| on (-pi, pi) converges at x = 0 to:",
            "options": ["pi", "0", "pi/2", "Undefined"],
            "answer": 1,
            "explanation": "At points of continuity, the Fourier series converges to f(x). Since f(0) = |0| = 0, the series converges to 0."
        },
        {
            "id": "q13-10-7",
            "question": "At a point of finite discontinuity, the Fourier series converges to:",
            "options": [
                "The left-hand limit",
                "The right-hand limit",
                "The average of left and right limits",
                "Zero"
            ],
            "answer": 2,
            "explanation": "At a point of discontinuity x_0, the Fourier series converges to [f(x_0^-) + f(x_0^+)]/2, the average of the left and right limits."
        },
        {
            "id": "q13-10-8",
            "question": "In harmonic analysis, the Fourier coefficients a_n and b_n are computed from:",
            "options": [
                "Analytical integration",
                "Numerical data of the function at equally spaced points",
                "Laplace transforms",
                "Taylor series coefficients"
            ],
            "answer": 1,
            "explanation": "Harmonic analysis is used when f(x) is given as a table of numerical values. The coefficients are computed using numerical summation formulas over equally spaced data points."
        },
        {
            "id": "q13-10-9",
            "question": "The period of the Fourier series expansion of f(x) = x^2 on (0, 2) as a half-range sine series is:",
            "options": ["2", "4", "1", "pi"],
            "answer": 1,
            "explanation": "A half-range sine series on (0, L) with L = 2 extends f(x) as an odd function with period 2L = 4."
        },
        {
            "id": "q13-10-10",
            "question": "The Fourier coefficient b_n for f(x) = x on (-pi, pi) is:",
            "options": [
                "2(-1)^{n+1}/n",
                "(-1)^n/n",
                "2/n",
                "0"
            ],
            "answer": 0,
            "explanation": "b_n = (1/pi) integral_{-pi}^{pi} x sin(nx) dx. Integration by parts gives b_n = 2(-1)^{n+1}/n. The Fourier series is 2[sin x - sin 2x/2 + sin 3x/3 - ...]."
        },
    ],

    "13-11": [
        # Differential Equations of First Order
        {
            "id": "q13-11-1",
            "question": "The differential equation dy/dx = (x + y)/(x - y) is of type:",
            "options": ["Variable separable", "Homogeneous", "Exact", "Linear"],
            "answer": 1,
            "explanation": "The RHS can be written as (1 + y/x)/(1 - y/x), which is a function of y/x alone. This makes it a homogeneous equation, solvable by substituting y = vx."
        },
        {
            "id": "q13-11-2",
            "question": "The integrating factor for the linear equation dy/dx + Py = Q is:",
            "options": ["e^{integral P dx}", "e^{integral Q dx}", "e^{-integral P dx}", "P*e^{integral P dx}"],
            "answer": 0,
            "explanation": "For a first-order linear ODE dy/dx + P(x)y = Q(x), the integrating factor is mu = e^{integral P dx}. Multiplying through makes the left side d/dx(mu*y)."
        },
        {
            "id": "q13-11-3",
            "question": "The equation M dx + N dy = 0 is exact if:",
            "options": [
                "dM/dx = dN/dy",
                "dM/dy = dN/dx",
                "M = N",
                "dM/dy + dN/dx = 0"
            ],
            "answer": 1,
            "explanation": "The exactness condition is dM/dy = dN/dx. This ensures there exists a function F such that dF = M dx + N dy."
        },
        {
            "id": "q13-11-4",
            "question": "To solve dy/dx + y/x = x^2 y^2, we use the substitution:",
            "options": ["y = vx", "v = y^2", "v = 1/y", "v = y/x"],
            "answer": 2,
            "explanation": "This is a Bernoulli equation with n = 2. The substitution v = y^{1-n} = y^{-1} = 1/y reduces it to a linear equation in v."
        },
        {
            "id": "q13-11-5",
            "question": "The solution of dy/dx = y/x is:",
            "options": ["y = Cx", "y = Ce^x", "y = C/x", "y = x + C"],
            "answer": 0,
            "explanation": "Separating variables: dy/y = dx/x. Integrating: ln|y| = ln|x| + C_1, so y = Cx. This is a variable separable equation."
        },
        {
            "id": "q13-11-6",
            "question": "The orthogonal trajectory of the family of curves y = Cx^2 is:",
            "options": ["x^2 + 2y^2 = C", "x^2 + y^2 = C", "x^2 - 2y^2 = C", "2x^2 + y^2 = C"],
            "answer": 0,
            "explanation": "From y = Cx^2, dy/dx = 2Cx = 2y/x. For orthogonal trajectories, replace dy/dx by -dx/dy: dy/dx = -x/(2y). Separating: 2y dy = -x dx, giving x^2 + 2y^2 = C."
        },
        {
            "id": "q13-11-7",
            "question": "If (1/N)(dM/dy - dN/dx) = f(x) alone, then the integrating factor is:",
            "options": [
                "e^{integral f(x) dx}",
                "e^{-integral f(x) dx}",
                "e^{integral f(y) dy}",
                "f(x)"
            ],
            "answer": 0,
            "explanation": "When (dM/dy - dN/dx)/N is a function of x alone, say f(x), the integrating factor is mu = e^{integral f(x) dx}."
        },
        {
            "id": "q13-11-8",
            "question": "The general solution of the exact equation (2xy + 3) dx + (x^2 + 4y) dy = 0 is:",
            "options": [
                "x^2 y + 3x + 2y^2 = C",
                "x^2 y + 3x + 4y = C",
                "2xy + 3x + 2y^2 = C",
                "xy^2 + 3x + 4y = C"
            ],
            "answer": 0,
            "explanation": "Check: dM/dy = 2x = dN/dx, so exact. F = integral M dx = x^2 y + 3x + g(y). dF/dy = x^2 + g'(y) = x^2 + 4y, so g(y) = 2y^2. Solution: x^2 y + 3x + 2y^2 = C."
        },
        {
            "id": "q13-11-9",
            "question": "For the equation dy/dx = (x^2 + y^2)/(2xy), the appropriate substitution is:",
            "options": ["v = x + y", "y = vx", "v = xy", "v = x^2 + y^2"],
            "answer": 1,
            "explanation": "The RHS is (1 + (y/x)^2)/(2(y/x)), a function of y/x. This is a homogeneous equation, so substitute y = vx, dy/dx = v + x dv/dx."
        },
        {
            "id": "q13-11-10",
            "question": "The Bernoulli equation dy/dx + P(x)y = Q(x)y^n is reduced to a linear equation by the substitution:",
            "options": ["v = y^n", "v = y^{n-1}", "v = y^{1-n}", "v = y^{-n}"],
            "answer": 2,
            "explanation": "The substitution v = y^{1-n} transforms the Bernoulli equation into the linear form dv/dx + (1-n)P(x)v = (1-n)Q(x)."
        },
    ],

    "13-12": [
        # Applications of First Order DEs
        {
            "id": "q13-12-1",
            "question": "A radioactive substance decays at a rate proportional to the amount present. If half the substance decays in 1600 years, the decay equation is:",
            "options": [
                "dN/dt = -kN where k = ln2/1600",
                "dN/dt = kN where k = 1/1600",
                "dN/dt = -N/1600",
                "dN/dt = -kN^2"
            ],
            "answer": 0,
            "explanation": "Radioactive decay follows dN/dt = -kN. The half-life T = ln2/k gives k = ln2/1600."
        },
        {
            "id": "q13-12-2",
            "question": "According to Newton's law of cooling, the rate of temperature change is proportional to:",
            "options": [
                "The temperature of the body",
                "The ambient temperature",
                "The difference between body and ambient temperatures",
                "The square of the temperature difference"
            ],
            "answer": 2,
            "explanation": "Newton's law of cooling: dT/dt = -k(T - T_s), where T is body temperature and T_s is the surrounding temperature."
        },
        {
            "id": "q13-12-3",
            "question": "A population grows at 5% per year. If the initial population is P_0, the population after t years is:",
            "options": ["P_0(1.05)^t", "P_0 e^{0.05t}", "P_0 + 0.05t", "P_0(1 + 0.05t)"],
            "answer": 1,
            "explanation": "Continuous growth dP/dt = 0.05P gives P = P_0 e^{0.05t}. This is the exponential growth model."
        },
        {
            "id": "q13-12-4",
            "question": "In an RL circuit with constant EMF E, the current i(t) satisfies L di/dt + Ri = E. The steady-state current is:",
            "options": ["E/L", "E/R", "EL/R", "ER/L"],
            "answer": 1,
            "explanation": "At steady state, di/dt = 0, so Ri = E, giving i = E/R. The transient part decays exponentially as e^{-Rt/L}."
        },
        {
            "id": "q13-12-5",
            "question": "A tank initially contains 100 L of pure water. Brine with 2 kg/L of salt flows in at 3 L/min, and the well-stirred mixture flows out at 3 L/min. The amount of salt Q(t) after t minutes satisfies:",
            "options": [
                "dQ/dt = 6 - 3Q/100",
                "dQ/dt = 6 - 2Q/100",
                "dQ/dt = 2 - 3Q/100",
                "dQ/dt = 3 - Q/100"
            ],
            "answer": 0,
            "explanation": "Rate in = 2*3 = 6 kg/min. Concentration out = Q/100 kg/L, rate out = (Q/100)*3 = 3Q/100 kg/min. So dQ/dt = 6 - 3Q/100."
        },
        {
            "id": "q13-12-6",
            "question": "The time constant of an RL circuit (L di/dt + Ri = E) is:",
            "options": ["R/L", "L/R", "LR", "1/(LR)"],
            "answer": 1,
            "explanation": "The time constant tau = L/R. After time tau, the transient component decays to 1/e of its initial value."
        },
        {
            "id": "q13-12-7",
            "question": "If a substance decomposes at a rate proportional to the square of the amount present, the governing equation is:",
            "options": ["dx/dt = -kx", "dx/dt = -kx^2", "dx/dt = -k*sqrt(x)", "dx/dt = -k/x"],
            "answer": 1,
            "explanation": "When the rate is proportional to the square of the amount, dx/dt = -kx^2. This is a separable equation giving 1/x = kt + C."
        },
        {
            "id": "q13-12-8",
            "question": "A body cools from 80 C to 60 C in 20 minutes in a room at 20 C. Using Newton's law of cooling, the temperature after another 20 minutes is approximately:",
            "options": ["40 C", "46.7 C", "50 C", "53.3 C"],
            "answer": 1,
            "explanation": "T - 20 = (80-20)e^{-kt}. At t=20: 40 = 60 e^{-20k}, so e^{-20k} = 2/3. At t=40: T-20 = 60*(2/3)^2 = 60*4/9 = 26.7, so T = 46.7 C."
        },
        {
            "id": "q13-12-9",
            "question": "The logistic growth equation dP/dt = rP(1 - P/K) has the carrying capacity:",
            "options": ["r", "K", "r/K", "rK"],
            "answer": 1,
            "explanation": "K is the carrying capacity -- the maximum sustainable population. As P -> K, the growth rate dP/dt -> 0."
        },
        {
            "id": "q13-12-10",
            "question": "In an RC circuit with dq/dt + q/(RC) = E/R, the charge q(t) approaches what value as t -> infinity?",
            "options": ["EC", "E/C", "ER", "E/(RC)"],
            "answer": 0,
            "explanation": "At steady state, dq/dt = 0, so q/(RC) = E/R, giving q = EC. This is the maximum charge on the capacitor."
        },
    ],

    "13-13": [
        # Linear DEs of Higher Order
        {
            "id": "q13-13-1",
            "question": "The complementary function of y'' - 5y' + 6y = 0 is:",
            "options": [
                "C_1 e^{2x} + C_2 e^{3x}",
                "C_1 e^{-2x} + C_2 e^{-3x}",
                "(C_1 + C_2 x) e^{2x}",
                "C_1 e^{x} + C_2 e^{6x}"
            ],
            "answer": 0,
            "explanation": "The auxiliary equation m^2 - 5m + 6 = 0 gives (m-2)(m-3) = 0, so m = 2, 3. CF = C_1 e^{2x} + C_2 e^{3x}."
        },
        {
            "id": "q13-13-2",
            "question": "If the auxiliary equation has roots m = 3, 3 (repeated), the complementary function is:",
            "options": [
                "C_1 e^{3x} + C_2 e^{3x}",
                "(C_1 + C_2 x) e^{3x}",
                "C_1 e^{3x} + C_2 x^2 e^{3x}",
                "C_1 cos 3x + C_2 sin 3x"
            ],
            "answer": 1,
            "explanation": "For repeated roots m = a, a, the CF is (C_1 + C_2 x) e^{ax}. Here: (C_1 + C_2 x) e^{3x}."
        },
        {
            "id": "q13-13-3",
            "question": "The particular integral of (D^2 + 1)y = sin x using the operator method is:",
            "options": [
                "-(x/2) cos x",
                "(x/2) cos x",
                "(x/2) sin x",
                "-sin x/2"
            ],
            "answer": 0,
            "explanation": "PI = sin x / (D^2 + 1). Since f(D^2) = D^2+1 = 0 when D^2 = -1, we use the rule: PI = x * sin x / (2D) = x * (-cos x)/2 = -(x/2) cos x."
        },
        {
            "id": "q13-13-4",
            "question": "The particular integral of (D^2 - 4)y = e^{2x} is:",
            "options": [
                "e^{2x}/4",
                "x e^{2x}/4",
                "x^2 e^{2x}/4",
                "e^{2x}/(-4)"
            ],
            "answer": 1,
            "explanation": "PI = e^{2x}/(D^2-4). Replacing D by 2: denominator = 4-4 = 0. Apply the rule: multiply by x and differentiate denominator. PI = x e^{2x}/(2D)|_{D=2} = x e^{2x}/4."
        },
        {
            "id": "q13-13-5",
            "question": "The Cauchy-Euler equation x^2 y'' + xy' - y = 0 is transformed using the substitution:",
            "options": ["x = e^t", "x = t^2", "y = x^m", "y = e^{mx}"],
            "answer": 0,
            "explanation": "The substitution x = e^t (or t = ln x) converts the Cauchy-Euler equation to a constant-coefficient ODE. Alternatively, trying y = x^m directly gives the indicial equation."
        },
        {
            "id": "q13-13-6",
            "question": "In variation of parameters for y'' + y = sec x, if y_1 = cos x and y_2 = sin x, the Wronskian W is:",
            "options": ["0", "1", "-1", "cos 2x"],
            "answer": 1,
            "explanation": "W = y_1 y_2' - y_2 y_1' = cos x * cos x - sin x * (-sin x) = cos^2 x + sin^2 x = 1."
        },
        {
            "id": "q13-13-7",
            "question": "If the auxiliary equation has complex roots m = 2 +/- 3i, the complementary function is:",
            "options": [
                "e^{2x}(C_1 cos 3x + C_2 sin 3x)",
                "e^{3x}(C_1 cos 2x + C_2 sin 2x)",
                "C_1 e^{2x} + C_2 e^{3x}",
                "e^{2x}(C_1 + C_2 x)"
            ],
            "answer": 0,
            "explanation": "For complex roots a +/- bi, CF = e^{ax}(C_1 cos bx + C_2 sin bx). Here a = 2, b = 3."
        },
        {
            "id": "q13-13-8",
            "question": "The operator method gives 1/(D-a) * e^{ax} =:",
            "options": ["e^{ax}/a", "x e^{ax}", "e^{ax}/(D-a)", "a e^{ax}"],
            "answer": 1,
            "explanation": "When f(D) = D - a and the exponential is e^{ax}, f(a) = 0. By the modification rule, 1/(D-a) * e^{ax} = x e^{ax}."
        },
        {
            "id": "q13-13-9",
            "question": "The Cauchy-Euler equation x^2 y'' - 2y = 0 has the general solution:",
            "options": [
                "C_1 x^2 + C_2 x^{-1}",
                "C_1 x + C_2 x^{-2}",
                "C_1 x^2 + C_2/x^2",
                "C_1 e^{2x} + C_2 e^{-x}"
            ],
            "answer": 0,
            "explanation": "Try y = x^m: m(m-1) - 2 = 0, so m^2 - m - 2 = 0, (m-2)(m+1) = 0, m = 2, -1. Solution: C_1 x^2 + C_2 x^{-1}."
        },
        {
            "id": "q13-13-10",
            "question": "For the system dx/dt = x + y, dy/dt = x - y, eliminating y gives:",
            "options": [
                "x'' - 2x = 0",
                "x'' + 2x = 0",
                "x'' = 2x",
                "x'' - x = 0"
            ],
            "answer": 0,
            "explanation": "From eq 1: y = x' - x. Differentiating: y' = x'' - x'. Substituting into eq 2: x'' - x' = x - (x' - x) = 2x - x'. So x'' = 2x, or x'' - 2x = 0."
        },
    ],

    "13-14": [
        # Applications of Linear DEs
        {
            "id": "q13-14-1",
            "question": "The equation for simple harmonic motion is:",
            "options": [
                "d^2x/dt^2 + omega^2 x = 0",
                "d^2x/dt^2 - omega^2 x = 0",
                "d^2x/dt^2 + omega x = 0",
                "dx/dt + omega^2 x = 0"
            ],
            "answer": 0,
            "explanation": "SHM is described by x'' + omega^2 x = 0, with solution x = A cos(omega t) + B sin(omega t). The frequency is omega and period is 2pi/omega."
        },
        {
            "id": "q13-14-2",
            "question": "In a damped oscillation governed by mx'' + cx' + kx = 0, critical damping occurs when:",
            "options": [
                "c^2 > 4mk",
                "c^2 = 4mk",
                "c^2 < 4mk",
                "c = 0"
            ],
            "answer": 1,
            "explanation": "Critical damping occurs when the discriminant c^2 - 4mk = 0, i.e., c^2 = 4mk. The system returns to equilibrium fastest without oscillating."
        },
        {
            "id": "q13-14-3",
            "question": "Resonance in a forced oscillation mx'' + kx = F_0 cos(omega t) occurs when:",
            "options": [
                "omega = 0",
                "omega = sqrt(k/m)",
                "omega = k/m",
                "omega = 2*sqrt(k/m)"
            ],
            "answer": 1,
            "explanation": "Resonance occurs when the forcing frequency omega equals the natural frequency omega_n = sqrt(k/m). The amplitude grows without bound in the undamped case."
        },
        {
            "id": "q13-14-4",
            "question": "In an RLC series circuit, the governing equation for charge q is:",
            "options": [
                "L dq/dt + Rq + q/C = E(t)",
                "L d^2q/dt^2 + R dq/dt + q/C = E(t)",
                "R d^2q/dt^2 + L dq/dt + Cq = E(t)",
                "LC d^2q/dt^2 + q = E(t)"
            ],
            "answer": 1,
            "explanation": "By Kirchhoff's voltage law: L d^2q/dt^2 + R dq/dt + q/C = E(t). This is analogous to the mechanical equation mx'' + cx' + kx = F(t)."
        },
        {
            "id": "q13-14-5",
            "question": "For overdamped motion (c^2 > 4mk), the general solution is:",
            "options": [
                "C_1 e^{m_1 t} + C_2 e^{m_2 t} (distinct negative real roots)",
                "(C_1 + C_2 t) e^{-ct/(2m)}",
                "e^{-ct/(2m)}(C_1 cos w_d t + C_2 sin w_d t)",
                "A cos(omega t + phi)"
            ],
            "answer": 0,
            "explanation": "Overdamping gives two distinct negative real roots m_1, m_2. The solution is C_1 e^{m_1 t} + C_2 e^{m_2 t}, decaying without oscillation."
        },
        {
            "id": "q13-14-6",
            "question": "The mechanical-electrical analogy maps mass m to:",
            "options": ["Resistance R", "Inductance L", "Capacitance C", "Voltage E"],
            "answer": 1,
            "explanation": "In the analogy: mass m <-> inductance L, damping c <-> resistance R, spring constant k <-> 1/C, force F <-> EMF E."
        },
        {
            "id": "q13-14-7",
            "question": "The equation EI d^4y/dx^4 = w(x) governs:",
            "options": [
                "Heat conduction in a rod",
                "Vibration of a string",
                "Deflection of a beam",
                "Current in a circuit"
            ],
            "answer": 2,
            "explanation": "The Euler-Bernoulli beam equation EI y'''' = w(x) describes the deflection y(x) of a beam under distributed load w(x), where E is Young's modulus and I is the moment of inertia."
        },
        {
            "id": "q13-14-8",
            "question": "The frequency of damped oscillations compared to natural frequency is:",
            "options": ["Greater", "Equal", "Less", "Unrelated"],
            "answer": 2,
            "explanation": "The damped frequency omega_d = sqrt(omega_n^2 - (c/(2m))^2) is always less than the natural frequency omega_n when damping is present."
        },
        {
            "id": "q13-14-9",
            "question": "In a forced damped system mx'' + cx' + kx = F_0 cos(omega t), the steady-state amplitude is maximum at:",
            "options": [
                "omega = omega_n",
                "omega = sqrt(omega_n^2 - 2(c/(2m))^2)",
                "omega = sqrt(omega_n^2 + 2(c/(2m))^2)",
                "omega = 0"
            ],
            "answer": 1,
            "explanation": "For a damped system, maximum amplitude occurs at omega = sqrt(omega_n^2 - 2*(c/(2m))^2), which is slightly less than the natural frequency."
        },
        {
            "id": "q13-14-10",
            "question": "A 2 kg mass on a spring with k = 8 N/m has a natural frequency of:",
            "options": ["2 rad/s", "4 rad/s", "sqrt(2) rad/s", "16 rad/s"],
            "answer": 0,
            "explanation": "omega_n = sqrt(k/m) = sqrt(8/2) = sqrt(4) = 2 rad/s."
        },
    ],

    "13-15": [
        # Differential Equations of Other Types
        {
            "id": "q13-15-1",
            "question": "Clairaut's equation has the form:",
            "options": [
                "y = px + f(p) where p = dy/dx",
                "y = xf(p) + g(p)",
                "F(x, y, p) = 0",
                "(y')^2 + y = x"
            ],
            "answer": 0,
            "explanation": "Clairaut's equation is y = px + f(p) where p = dy/dx. Its general solution is y = cx + f(c), obtained by replacing p with c."
        },
        {
            "id": "q13-15-2",
            "question": "The general solution of Clairaut's equation y = px + p^2 is:",
            "options": [
                "y = cx + c^2",
                "y = cx^2 + c",
                "y = c/(x + c)",
                "y^2 = 4x"
            ],
            "answer": 0,
            "explanation": "For Clairaut's equation, replace p by arbitrary constant c: y = cx + c^2. The singular solution is found by eliminating p from y = px + p^2 and x + 2p = 0."
        },
        {
            "id": "q13-15-3",
            "question": "The singular solution of the Clairaut equation y = px + p^2 is:",
            "options": [
                "y = -x^2/4",
                "y = x^2/4",
                "y = -x^2",
                "y = 4x^2"
            ],
            "answer": 0,
            "explanation": "Differentiating y = px + p^2 w.r.t. p: 0 = x + 2p, so p = -x/2. Substituting back: y = (-x/2)x + (-x/2)^2 = -x^2/2 + x^2/4 = -x^2/4."
        },
        {
            "id": "q13-15-4",
            "question": "Lagrange's equation has the form:",
            "options": [
                "y = px + f(p)",
                "y = xf(p) + g(p)",
                "y'' + py = 0",
                "Mdx + Ndy = 0"
            ],
            "answer": 1,
            "explanation": "Lagrange's equation is y = xf(p) + g(p) where p = dy/dx. Clairaut's equation is the special case f(p) = p."
        },
        {
            "id": "q13-15-5",
            "question": "Charpit's method is used to solve:",
            "options": [
                "First-order ODEs",
                "Second-order ODEs",
                "First-order PDEs of the form f(x, y, z, p, q) = 0",
                "The wave equation"
            ],
            "answer": 2,
            "explanation": "Charpit's method finds a complete integral of a first-order PDE f(x, y, z, p, q) = 0 by finding a compatible equation g(x, y, z, p, q) = 0."
        },
        {
            "id": "q13-15-6",
            "question": "In Charpit's method, the auxiliary equations are:",
            "options": [
                "dp/f_x = dq/f_y = dz/f_p",
                "dx/f_p = dy/f_q = dz/(pf_p + qf_q) = dp/(-f_x - pf_z) = dq/(-f_y - qf_z)",
                "dx/p = dy/q = dz/1",
                "dx/x = dy/y = dz/z"
            ],
            "answer": 1,
            "explanation": "Charpit's auxiliary equations: dx/f_p = dy/f_q = dz/(pf_p + qf_q) = dp/(-f_x - pf_z) = dq/(-f_y - qf_z)."
        },
        {
            "id": "q13-15-7",
            "question": "Monge's method is applied to:",
            "options": [
                "First-order ODEs",
                "First-order PDEs",
                "Second-order PDEs of the form Rr + Ss + Tt = V",
                "Systems of ODEs"
            ],
            "answer": 2,
            "explanation": "Monge's method solves second-order PDEs of the form Rr + Ss + Tt + U(rt - s^2) = V where r = z_xx, s = z_xy, t = z_yy."
        },
        {
            "id": "q13-15-8",
            "question": "The equation (y')^2 - xy' + y = 0 is solvable by:",
            "options": [
                "Variable separation",
                "Recognizing it as Clairaut's equation",
                "Integrating factor",
                "Power series"
            ],
            "answer": 1,
            "explanation": "Rewriting: y = xy' - (y')^2, i.e., y = px - p^2 where p = y'. This is Clairaut's form y = px + f(p) with f(p) = -p^2."
        },
        {
            "id": "q13-15-9",
            "question": "For the PDE z = px + qy + pq, Charpit's method gives the complete integral:",
            "options": [
                "z = ax + by + ab",
                "z = (x + a)(y + b)",
                "z = axy + b",
                "z = a(x + y) + b"
            ],
            "answer": 0,
            "explanation": "This is Clairaut's form for PDEs: z = px + qy + f(p,q). The complete integral is z = ax + by + ab, replacing p by a and q by b."
        },
        {
            "id": "q13-15-10",
            "question": "An equation solvable for y (i.e., y = f(x, p)) that is NOT Clairaut's is typically solved by:",
            "options": [
                "Directly integrating",
                "Differentiating with respect to x and treating p as the new dependent variable",
                "Laplace transform",
                "Frobenius method"
            ],
            "answer": 1,
            "explanation": "For equations solvable for y, differentiate both sides w.r.t. x, using dy/dx = p, to obtain a first-order ODE in x and p, which is then solved."
        },
    ],

    "13-16": [
        # Series Solution of DEs and Special Functions
        {
            "id": "q13-16-1",
            "question": "A point x = x_0 is an ordinary point of y'' + P(x)y' + Q(x)y = 0 if:",
            "options": [
                "P(x_0) = 0 and Q(x_0) = 0",
                "P(x) and Q(x) are analytic at x_0",
                "The equation has constant coefficients",
                "x_0 = 0"
            ],
            "answer": 1,
            "explanation": "x_0 is an ordinary point if both P(x) and Q(x) are analytic (have convergent Taylor series) at x_0. Otherwise it is a singular point."
        },
        {
            "id": "q13-16-2",
            "question": "The Frobenius method is used when x = 0 is:",
            "options": [
                "An ordinary point",
                "A regular singular point",
                "An irregular singular point",
                "Any type of point"
            ],
            "answer": 1,
            "explanation": "The Frobenius method applies at a regular singular point, where the solution is assumed as y = sum_{n=0}^{inf} a_n x^{n+r} with r determined by the indicial equation."
        },
        {
            "id": "q13-16-3",
            "question": "Bessel's equation of order n is:",
            "options": [
                "x^2 y'' + xy' + (x^2 - n^2)y = 0",
                "x^2 y'' + xy' + (x^2 + n^2)y = 0",
                "(1-x^2)y'' - 2xy' + n(n+1)y = 0",
                "y'' + (1/x)y' + y = 0"
            ],
            "answer": 0,
            "explanation": "Bessel's equation is x^2 y'' + xy' + (x^2 - n^2)y = 0. Its solutions are Bessel functions J_n(x) and Y_n(x)."
        },
        {
            "id": "q13-16-4",
            "question": "Legendre's equation is:",
            "options": [
                "x^2 y'' + xy' + (x^2 - n^2)y = 0",
                "(1 - x^2)y'' - 2xy' + n(n+1)y = 0",
                "y'' + xy = 0",
                "x y'' + (1-x)y' + ny = 0"
            ],
            "answer": 1,
            "explanation": "Legendre's equation is (1-x^2)y'' - 2xy' + n(n+1)y = 0. Its polynomial solutions P_n(x) are Legendre polynomials."
        },
        {
            "id": "q13-16-5",
            "question": "The indicial equation in Frobenius method is obtained by substituting y = x^r and equating:",
            "options": [
                "The highest power coefficient to zero",
                "The coefficient of the lowest power of x to zero",
                "All coefficients to zero",
                "The coefficient of x^0 to zero"
            ],
            "answer": 1,
            "explanation": "In the Frobenius method, the indicial equation comes from setting the coefficient of the lowest power of x (namely x^r or x^{r-2} depending on normalization) to zero."
        },
        {
            "id": "q13-16-6",
            "question": "The value of the Legendre polynomial P_0(x) is:",
            "options": ["0", "1", "x", "x^2"],
            "answer": 1,
            "explanation": "P_0(x) = 1 is the zeroth Legendre polynomial. P_1(x) = x, P_2(x) = (3x^2 - 1)/2."
        },
        {
            "id": "q13-16-7",
            "question": "A Sturm-Liouville problem involves finding values of lambda (eigenvalues) for which:",
            "options": [
                "The ODE has a non-trivial solution satisfying boundary conditions",
                "The ODE has a constant solution",
                "The solution is unbounded",
                "The ODE reduces to an algebraic equation"
            ],
            "answer": 0,
            "explanation": "A Sturm-Liouville problem seeks eigenvalues lambda for which [p(x)y']' + [q(x) + lambda w(x)]y = 0 has non-trivial solutions satisfying given boundary conditions."
        },
        {
            "id": "q13-16-8",
            "question": "The recurrence relation J_{n-1}(x) + J_{n+1}(x) equals:",
            "options": [
                "2J_n(x)",
                "(2n/x) J_n(x)",
                "2J_n'(x)",
                "J_n(x)/x"
            ],
            "answer": 1,
            "explanation": "The recurrence relation for Bessel functions is J_{n-1}(x) + J_{n+1}(x) = (2n/x) J_n(x). This is a fundamental identity."
        },
        {
            "id": "q13-16-9",
            "question": "For the ODE y'' + xy = 0 (Airy's equation), the power series solution about x = 0 starts with:",
            "options": [
                "y = a_0 + a_1 x + ...",
                "y = a_0 x^r + ...",
                "y = a_0 e^x + ...",
                "y = a_0 ln x + ..."
            ],
            "answer": 0,
            "explanation": "x = 0 is an ordinary point (coefficients are analytic), so the power series solution is y = sum a_n x^n = a_0 + a_1 x + a_2 x^2 + ... with a_0, a_1 arbitrary."
        },
        {
            "id": "q13-16-10",
            "question": "x = 0 is a regular singular point of x^2 y'' + x y' + (x^2 - 1)y = 0. The standard form has P(x) = 1/x and Q(x) = (x^2-1)/x^2. The indicial equation roots are:",
            "options": [
                "r = 1, -1",
                "r = 0, 0",
                "r = 1, 1",
                "r = 0, 2"
            ],
            "answer": 0,
            "explanation": "This is Bessel's equation with n = 1. The indicial equation is r(r-1) + r - 1 = 0, i.e., r^2 - 1 = 0, giving r = 1, -1."
        },
    ],

    "13-17": [
        # Partial Differential Equations
        {
            "id": "q13-17-1",
            "question": "The PDE formed by eliminating a and b from z = ax + by + ab is:",
            "options": [
                "z = px + qy + pq",
                "p + q = 1",
                "z = px + qy",
                "pq = z"
            ],
            "answer": 0,
            "explanation": "Differentiating: p = dz/dx = a, q = dz/dy = b. Substituting back: z = px + qy + pq."
        },
        {
            "id": "q13-17-2",
            "question": "The PDE u_xx + u_yy = 0 is classified as:",
            "options": ["Hyperbolic", "Parabolic", "Elliptic", "None of these"],
            "answer": 2,
            "explanation": "For Au_xx + Bu_xy + Cu_yy = 0: A=1, B=0, C=1. Discriminant B^2 - 4AC = -4 < 0, so the equation is elliptic. This is Laplace's equation."
        },
        {
            "id": "q13-17-3",
            "question": "Lagrange's linear PDE has the form:",
            "options": [
                "Pp + Qq = R where P, Q, R are functions of x, y, z",
                "ap + bq = c where a, b, c are constants",
                "p^2 + q^2 = 1",
                "Au_xx + Bu_xy + Cu_yy = 0"
            ],
            "answer": 0,
            "explanation": "Lagrange's linear PDE is Pp + Qq = R where P, Q, R are functions of x, y, z, and p = dz/dx, q = dz/dy."
        },
        {
            "id": "q13-17-4",
            "question": "The auxiliary equations for solving Pp + Qq = R are:",
            "options": [
                "dx/P = dy/Q = dz/R",
                "dx/p = dy/q = dz/R",
                "dp/P = dq/Q = dz/R",
                "dx/R = dy/Q = dz/P"
            ],
            "answer": 0,
            "explanation": "Lagrange's auxiliary (characteristic) equations are dx/P = dy/Q = dz/R. Two independent solutions u = c_1 and v = c_2 give the general solution phi(u, v) = 0."
        },
        {
            "id": "q13-17-5",
            "question": "The wave equation u_tt = c^2 u_xx is classified as:",
            "options": ["Elliptic", "Parabolic", "Hyperbolic", "Ultrahyperbolic"],
            "answer": 2,
            "explanation": "Writing as c^2 u_xx - u_tt = 0: A = c^2, B = 0, C = -1. Discriminant = 0 - 4(c^2)(-1) = 4c^2 > 0, so it is hyperbolic."
        },
        {
            "id": "q13-17-6",
            "question": "The general solution of the PDE dz/dx = 2x + 3y is:",
            "options": [
                "z = x^2 + 3xy + f(y)",
                "z = x^2 + 3y + f(y)",
                "z = 2x + 3xy + C",
                "z = x^2 + 3xy + C"
            ],
            "answer": 0,
            "explanation": "Integrating w.r.t. x (treating y as constant): z = x^2 + 3xy + f(y), where f(y) is an arbitrary function of y."
        },
        {
            "id": "q13-17-7",
            "question": "In separation of variables, u(x,t) = X(x)T(t), the PDE splits into:",
            "options": [
                "One PDE in fewer variables",
                "Two ODEs connected by a separation constant",
                "An algebraic equation",
                "An integral equation"
            ],
            "answer": 1,
            "explanation": "Substituting u = X(x)T(t) and dividing, each side depends on only one variable, so both equal a constant (the separation constant), yielding two ODEs."
        },
        {
            "id": "q13-17-8",
            "question": "The heat equation u_t = k u_xx is classified as:",
            "options": ["Hyperbolic", "Parabolic", "Elliptic", "None of these"],
            "answer": 1,
            "explanation": "Rearranging: k u_xx - u_t = 0. With A = k, B = 0, C = 0 (no u_tt term), discriminant = 0 - 0 = 0, so it is parabolic."
        },
        {
            "id": "q13-17-9",
            "question": "The PDE formed by eliminating the arbitrary function f from z = f(x^2 + y^2) is:",
            "options": [
                "yp - xq = 0",
                "xp - yq = 0",
                "yp + xq = 0",
                "p + q = 0"
            ],
            "answer": 0,
            "explanation": "Let u = x^2 + y^2. Then p = 2xf'(u), q = 2yf'(u). Eliminating f'(u): p/q = x/y, so yp - xq = 0."
        },
        {
            "id": "q13-17-10",
            "question": "The number of arbitrary functions in the general solution of a second-order PDE is:",
            "options": ["0", "1", "2", "Infinite"],
            "answer": 2,
            "explanation": "The general solution of a second-order PDE contains two arbitrary functions, analogous to how a second-order ODE has two arbitrary constants."
        },
    ],

    "13-18": [
        # Applications of Partial Differential Equations
        {
            "id": "q13-18-1",
            "question": "The one-dimensional wave equation for a vibrating string is:",
            "options": [
                "u_t = c^2 u_xx",
                "u_tt = c^2 u_xx",
                "u_xx + u_yy = 0",
                "u_tt + c^2 u_xx = 0"
            ],
            "answer": 1,
            "explanation": "The wave equation u_tt = c^2 u_xx describes transverse vibrations of a string, where c^2 = T/rho (tension/linear density)."
        },
        {
            "id": "q13-18-2",
            "question": "The one-dimensional heat equation is:",
            "options": [
                "u_tt = k u_xx",
                "u_t = k u_xx",
                "u_xx + u_yy = 0",
                "u_t + k u_x = 0"
            ],
            "answer": 1,
            "explanation": "The heat equation u_t = k u_xx governs heat conduction in a rod, where k = K/(rho*c) is the thermal diffusivity."
        },
        {
            "id": "q13-18-3",
            "question": "The two-dimensional Laplace equation is:",
            "options": [
                "u_tt = c^2(u_xx + u_yy)",
                "u_t = k(u_xx + u_yy)",
                "u_xx + u_yy = 0",
                "u_xx - u_yy = 0"
            ],
            "answer": 2,
            "explanation": "Laplace's equation u_xx + u_yy = 0 describes steady-state temperature distribution, electrostatic potential, and other equilibrium phenomena."
        },
        {
            "id": "q13-18-4",
            "question": "For a vibrating string of length L with fixed endpoints, the boundary conditions are:",
            "options": [
                "u(0,t) = 0, u(L,t) = 0",
                "u_x(0,t) = 0, u_x(L,t) = 0",
                "u(0,t) = 1, u(L,t) = 1",
                "u(x,0) = 0, u(x,L) = 0"
            ],
            "answer": 0,
            "explanation": "Fixed endpoints mean the displacement is zero at both ends for all time: u(0,t) = 0 and u(L,t) = 0."
        },
        {
            "id": "q13-18-5",
            "question": "Using separation of variables on the wave equation u_tt = c^2 u_xx with u(0,t) = u(L,t) = 0, the spatial part X'' + lambda X = 0 has eigenvalues:",
            "options": [
                "lambda_n = n^2",
                "lambda_n = (n*pi/L)^2",
                "lambda_n = n*pi/L",
                "lambda_n = (2n*pi/L)^2"
            ],
            "answer": 1,
            "explanation": "With X(0) = 0 and X(L) = 0: X = sin(n*pi*x/L), so lambda_n = (n*pi/L)^2 for n = 1, 2, 3, ..."
        },
        {
            "id": "q13-18-6",
            "question": "The solution of the heat equation u_t = k u_xx for a rod of length L with both ends at 0 C involves:",
            "options": [
                "u = sum A_n sin(n*pi*x/L) * e^{-k(n*pi/L)^2 t}",
                "u = sum A_n cos(n*pi*x/L) * e^{-k*n*t}",
                "u = A sin(x) * e^{-kt}",
                "u = sum A_n e^{n*pi*x/L} * sin(n*pi*t/L)"
            ],
            "answer": 0,
            "explanation": "With u(0,t) = u(L,t) = 0, separation gives u = sum A_n sin(n*pi*x/L) exp(-k(n*pi/L)^2 t). The exponential decay shows heat dissipation."
        },
        {
            "id": "q13-18-7",
            "question": "The steady-state temperature in a rectangular plate satisfies:",
            "options": [
                "The wave equation",
                "The heat equation",
                "Laplace's equation",
                "Poisson's equation"
            ],
            "answer": 2,
            "explanation": "At steady state, u_t = 0, so the heat equation u_t = k(u_xx + u_yy) reduces to u_xx + u_yy = 0, which is Laplace's equation."
        },
        {
            "id": "q13-18-8",
            "question": "D'Alembert's solution of the wave equation u_tt = c^2 u_xx with initial conditions u(x,0) = f(x) and u_t(x,0) = 0 is:",
            "options": [
                "u = f(x - ct) + f(x + ct)",
                "u = [f(x - ct) + f(x + ct)]/2",
                "u = f(x) cos(ct)",
                "u = f(x - ct)"
            ],
            "answer": 1,
            "explanation": "D'Alembert's formula with g(x) = 0: u(x,t) = [f(x-ct) + f(x+ct)]/2. This represents two traveling waves in opposite directions."
        },
        {
            "id": "q13-18-9",
            "question": "For solving the Laplace equation in a rectangle 0 < x < a, 0 < y < b with u = 0 on three sides and u(x, b) = f(x), the solution involves:",
            "options": [
                "sin(n*pi*x/a) * sinh(n*pi*y/a)",
                "cos(n*pi*x/a) * e^{-n*pi*y/a}",
                "sin(n*pi*x/a) * sin(n*pi*y/b)",
                "e^{n*pi*x/a} * sin(n*pi*y/b)"
            ],
            "answer": 0,
            "explanation": "With u(0,y) = u(a,y) = 0 and u(x,0) = 0, the separated solution X*Y gives X = sin(n*pi*x/a) and Y = sinh(n*pi*y/a) (since Y(0) = 0 and Y must be bounded)."
        },
        {
            "id": "q13-18-10",
            "question": "The condition for insulated ends of a rod in the heat equation is:",
            "options": [
                "u(0,t) = 0, u(L,t) = 0",
                "u_x(0,t) = 0, u_x(L,t) = 0",
                "u_t(0,t) = 0, u_t(L,t) = 0",
                "u(0,t) = u(L,t)"
            ],
            "answer": 1,
            "explanation": "Insulated (no heat flux) ends mean the temperature gradient is zero at the boundaries: u_x(0,t) = 0 and u_x(L,t) = 0 (Neumann boundary conditions)."
        },
    ],
}

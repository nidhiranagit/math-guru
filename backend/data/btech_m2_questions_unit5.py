UNIT_5_6_QUESTIONS = {
    "14-19": [
        {
            "id": "q14-19-1",
            "question": "The Fourier integral representation of a function f(x) is valid when f(x) satisfies which conditions?",
            "options": [
                "f(x) is periodic and continuous everywhere",
                "f(x) is absolutely integrable on (-inf, inf) and has finite number of maxima/minima in every finite interval",
                "f(x) is differentiable everywhere and bounded",
                "f(x) is a polynomial of finite degree"
            ],
            "answer": 1,
            "explanation": "The Fourier integral theorem (Dirichlet conditions for non-periodic functions) requires that f(x) be absolutely integrable on (-inf, inf), i.e., integral(-inf to inf) |f(x)| dx converges, and f(x) has a finite number of maxima, minima, and discontinuities in every finite interval."
        },
        {
            "id": "q14-19-2",
            "question": "The Fourier integral representation of f(x) is given by:",
            "options": [
                "f(x) = (1/pi) * integral(0 to inf) [integral(-inf to inf) f(t) cos(w(t - x)) dt] dw",
                "f(x) = (1/2*pi) * integral(-inf to inf) [integral(-inf to inf) f(t) e^(i*w*t) dt] dw",
                "f(x) = integral(0 to inf) f(t) sin(w*t) dt",
                "f(x) = (1/pi) * integral(0 to inf) f(t) dt"
            ],
            "answer": 0,
            "explanation": "The Fourier integral theorem states f(x) = (1/pi) * integral(0 to inf) [integral(-inf to inf) f(t) cos(w(t - x)) dt] dw. At a point of discontinuity, the left side becomes [f(x+) + f(x-)]/2."
        },
        {
            "id": "q14-19-3",
            "question": "If f(x) = e^(-|x|), compute the Fourier integral representation's inner integral A(w) = integral(-inf to inf) e^(-|t|) cos(w*t) dt.",
            "options": [
                "2/(1 + w^2)",
                "1/(1 + w^2)",
                "2w/(1 + w^2)",
                "pi/(1 + w^2)"
            ],
            "answer": 0,
            "explanation": "Since e^(-|t|) cos(w*t) is an even function of t, A(w) = 2 * integral(0 to inf) e^(-t) cos(w*t) dt. Using the standard result integral(0 to inf) e^(-at) cos(bt) dt = a/(a^2 + b^2) with a = 1, b = w, we get A(w) = 2 * 1/(1 + w^2) = 2/(1 + w^2)."
        },
        {
            "id": "q14-19-4",
            "question": "Using the Fourier integral theorem, what is the value of integral(0 to inf) cos(w*x)/(1 + w^2) dw?",
            "options": [
                "(pi/2) * e^(-|x|)",
                "pi * e^(-|x|)",
                "(pi/2) * e^(-x) for x > 0",
                "e^(-|x|)/(2*pi)"
            ],
            "answer": 0,
            "explanation": "From the Fourier integral representation of f(x) = e^(-|x|), we have e^(-|x|) = (1/pi) * integral(0 to inf) [2/(1 + w^2)] cos(w*x) dw. This gives integral(0 to inf) cos(w*x)/(1 + w^2) dw = (pi/2) * e^(-|x|)."
        },
        {
            "id": "q14-19-5",
            "question": "At a point of discontinuity x = x_0, the Fourier integral of f(x) converges to:",
            "options": [
                "f(x_0)",
                "[f(x_0+) + f(x_0-)]/2",
                "f(x_0+)",
                "f(x_0-)"
            ],
            "answer": 1,
            "explanation": "Similar to Fourier series, the Fourier integral at a point of discontinuity converges to the average of the left-hand and right-hand limits: [f(x_0+) + f(x_0-)]/2."
        },
        {
            "id": "q14-19-6",
            "question": "The Fourier integral is the limiting form of Fourier series when:",
            "options": [
                "The amplitude tends to infinity",
                "The period T tends to infinity",
                "The frequency tends to zero",
                "The function becomes periodic"
            ],
            "answer": 1,
            "explanation": "The Fourier integral is derived as the limiting case of a Fourier series as the period T -> inf. The discrete frequencies n*w_0 become a continuous variable w, and the summation becomes an integral."
        },
        {
            "id": "q14-19-7",
            "question": "If f(x) = 1 for |x| < 1 and f(x) = 0 for |x| > 1, what is the Fourier integral representation?",
            "options": [
                "f(x) = (2/pi) * integral(0 to inf) [sin(w) * cos(w*x)]/w dw",
                "f(x) = (1/pi) * integral(0 to inf) cos(w*x)/w dw",
                "f(x) = (2/pi) * integral(0 to inf) [cos(w) * sin(w*x)]/w dw",
                "f(x) = (1/pi) * integral(0 to inf) sin(w*x)/w^2 dw"
            ],
            "answer": 0,
            "explanation": "For this even function, the Fourier cosine integral applies. A(w) = integral(-1 to 1) cos(w*t) dt = 2*sin(w)/w. B(w) = 0. Thus f(x) = (1/pi) * integral(0 to inf) [2*sin(w)/w] * cos(w*x) dw = (2/pi) * integral(0 to inf) [sin(w) * cos(w*x)]/w dw."
        },
        {
            "id": "q14-19-8",
            "question": "From the Fourier integral of f(x) = 1 for |x| < 1, f(x) = 0 for |x| > 1, deduce the value of integral(0 to inf) sin(w)/w dw.",
            "options": [
                "pi/4",
                "pi/2",
                "pi",
                "1"
            ],
            "answer": 1,
            "explanation": "Setting x = 0 in the representation: f(0) = 1 = (2/pi) * integral(0 to inf) sin(w)/w dw. Therefore integral(0 to inf) sin(w)/w dw = pi/2. This is the well-known Dirichlet integral."
        },
        {
            "id": "q14-19-9",
            "question": "The Fourier integral of an odd function f(x) reduces to:",
            "options": [
                "Fourier cosine integral only",
                "Fourier sine integral only",
                "Both sine and cosine integrals",
                "Zero for all x"
            ],
            "answer": 1,
            "explanation": "For an odd function, f(t) cos(w*t) is odd in t, so its integral over (-inf, inf) vanishes. Only the sine part survives: f(x) = (2/pi) * integral(0 to inf) [integral(0 to inf) f(t) sin(w*t) dt] sin(w*x) dw. This is the Fourier sine integral."
        },
        {
            "id": "q14-19-10",
            "question": "Which of the following is NOT a sufficient condition for the Fourier integral theorem to hold?",
            "options": [
                "f(x) is absolutely integrable on (-inf, inf)",
                "f(x) has at most a finite number of discontinuities in any finite interval",
                "f(x) is square integrable on (-inf, inf)",
                "f(x) is periodic with period 2*pi"
            ],
            "answer": 3,
            "explanation": "Periodicity is NOT a condition for the Fourier integral theorem. In fact, the Fourier integral is specifically designed for non-periodic functions. Periodic functions are handled by Fourier series. Conditions (a), (b), and (c) are all related to valid conditions for the theorem."
        }
    ],
    "14-20": [
        {
            "id": "q14-20-1",
            "question": "The Fourier transform of f(x) is defined as F(w) = ?",
            "options": [
                "integral(-inf to inf) f(x) e^(i*w*x) dx",
                "integral(-inf to inf) f(x) e^(-i*w*x) dx",
                "integral(0 to inf) f(x) cos(w*x) dx",
                "(1/2*pi) * integral(-inf to inf) f(x) dx"
            ],
            "answer": 0,
            "explanation": "The Fourier transform is defined as F(w) = integral(-inf to inf) f(x) e^(i*w*x) dx (some textbooks use e^(-i*w*x); the sign convention varies but this definition with e^(i*w*x) is standard in many engineering mathematics texts)."
        },
        {
            "id": "q14-20-2",
            "question": "The inverse Fourier transform is given by:",
            "options": [
                "f(x) = integral(-inf to inf) F(w) e^(i*w*x) dw",
                "f(x) = (1/2*pi) * integral(-inf to inf) F(w) e^(-i*w*x) dw",
                "f(x) = integral(0 to inf) F(w) cos(w*x) dw",
                "f(x) = (1/pi) * integral(-inf to inf) F(w) dw"
            ],
            "answer": 1,
            "explanation": "The inverse Fourier transform recovers f(x) from F(w): f(x) = (1/2*pi) * integral(-inf to inf) F(w) e^(-i*w*x) dw. The factor 1/(2*pi) pairs with the forward transform definition."
        },
        {
            "id": "q14-20-3",
            "question": "Find the Fourier transform of f(x) = e^(-a*x) for x > 0 and f(x) = 0 for x < 0, where a > 0.",
            "options": [
                "1/(a - i*w)",
                "1/(a + i*w)",
                "a/(a^2 + w^2)",
                "i*w/(a^2 + w^2)"
            ],
            "answer": 0,
            "explanation": "F(w) = integral(0 to inf) e^(-a*x) * e^(i*w*x) dx = integral(0 to inf) e^(-(a - i*w)*x) dx = [-1/(a - i*w)] * e^(-(a-i*w)*x) from 0 to inf = 1/(a - i*w), since Re(a - i*w) = a > 0 ensures convergence."
        },
        {
            "id": "q14-20-4",
            "question": "Find the Fourier transform of f(x) = e^(-a*|x|) where a > 0.",
            "options": [
                "2a/(a^2 + w^2)",
                "a/(a^2 + w^2)",
                "2/(a^2 + w^2)",
                "2*i*w/(a^2 + w^2)"
            ],
            "answer": 0,
            "explanation": "F(w) = integral(-inf to inf) e^(-a*|x|) e^(i*w*x) dx = integral(-inf to 0) e^(a*x) e^(i*w*x) dx + integral(0 to inf) e^(-a*x) e^(i*w*x) dx = 1/(a - i*w) + 1/(a + i*w) = 2a/(a^2 + w^2)."
        },
        {
            "id": "q14-20-5",
            "question": "The linearity property of the Fourier transform states that F{a*f(x) + b*g(x)} = ?",
            "options": [
                "a*F{f} + b*F{g}",
                "a*b*F{f*g}",
                "(a + b)*F{f + g}",
                "F{a*f} * F{b*g}"
            ],
            "answer": 0,
            "explanation": "The Fourier transform is a linear operator. By the linearity of integration: F{a*f + b*g} = integral(-inf to inf) [a*f(x) + b*g(x)] e^(i*w*x) dx = a * integral f(x) e^(i*w*x) dx + b * integral g(x) e^(i*w*x) dx = a*F(w) + b*G(w)."
        },
        {
            "id": "q14-20-6",
            "question": "If F(w) is the Fourier transform of f(x), what is the Fourier transform of f(x - a) (shifting property)?",
            "options": [
                "e^(i*a*w) * F(w)",
                "e^(-i*a*w) * F(w)",
                "F(w - a)",
                "F(w + a)"
            ],
            "answer": 0,
            "explanation": "F{f(x - a)} = integral(-inf to inf) f(x - a) e^(i*w*x) dx. Substituting t = x - a: = integral f(t) e^(i*w*(t+a)) dt = e^(i*a*w) * integral f(t) e^(i*w*t) dt = e^(i*a*w) * F(w). This is the time-shifting (or delay) theorem."
        },
        {
            "id": "q14-20-7",
            "question": "If F{f(x)} = F(w), what is the Fourier transform of f(a*x) where a > 0 (scaling property)?",
            "options": [
                "a * F(a*w)",
                "(1/a) * F(w/a)",
                "F(w/a)",
                "(1/a^2) * F(w/a)"
            ],
            "answer": 1,
            "explanation": "F{f(a*x)} = integral(-inf to inf) f(a*x) e^(i*w*x) dx. Substituting t = a*x, dx = dt/a: = (1/a) * integral f(t) e^(i*(w/a)*t) dt = (1/a) * F(w/a). The scaling in x causes inverse scaling in w and a 1/a amplitude factor."
        },
        {
            "id": "q14-20-8",
            "question": "The Fourier transform of the derivative f'(x) is:",
            "options": [
                "i*w * F(w)",
                "-i*w * F(w)",
                "w^2 * F(w)",
                "d/dw F(w)"
            ],
            "answer": 1,
            "explanation": "F{f'(x)} = integral(-inf to inf) f'(x) e^(i*w*x) dx. Integrating by parts (boundary terms vanish for well-behaved f): = -i*w * integral f(x) e^(i*w*x) dx = -i*w * F(w). The sign depends on the sign convention used in the transform definition."
        },
        {
            "id": "q14-20-9",
            "question": "What is Parseval's identity for Fourier transforms?",
            "options": [
                "integral(-inf to inf) |f(x)|^2 dx = (1/2*pi) * integral(-inf to inf) |F(w)|^2 dw",
                "integral(-inf to inf) |f(x)|^2 dx = integral(-inf to inf) |F(w)|^2 dw",
                "integral(-inf to inf) f(x) dx = F(0)",
                "integral(-inf to inf) |f(x)| dx = integral(-inf to inf) |F(w)| dw"
            ],
            "answer": 0,
            "explanation": "Parseval's identity (or Plancherel's theorem) states integral(-inf to inf) |f(x)|^2 dx = (1/2*pi) * integral(-inf to inf) |F(w)|^2 dw. This expresses the conservation of energy between the spatial and frequency domains."
        },
        {
            "id": "q14-20-10",
            "question": "The convolution theorem for Fourier transforms states that F{f * g} = ?",
            "options": [
                "F(w) * G(w) (product of transforms)",
                "F(w) + G(w)",
                "(1/2*pi) * F(w) * G(w)",
                "F * G (convolution of transforms)"
            ],
            "answer": 0,
            "explanation": "The convolution theorem states that the Fourier transform of the convolution of two functions equals the product of their individual Fourier transforms: F{f * g}(w) = F(w) * G(w). This is one of the most powerful properties, converting convolution (expensive) into multiplication (cheap)."
        }
    ],
    "14-21": [
        {
            "id": "q14-21-1",
            "question": "The Fourier sine transform of f(x) is defined as:",
            "options": [
                "F_s(w) = integral(0 to inf) f(x) sin(w*x) dx",
                "F_s(w) = integral(-inf to inf) f(x) sin(w*x) dx",
                "F_s(w) = integral(0 to inf) f(x) cos(w*x) dx",
                "F_s(w) = (2/pi) * integral(0 to inf) f(x) sin(w*x) dx"
            ],
            "answer": 0,
            "explanation": "The Fourier sine transform is defined as F_s(w) = integral(0 to inf) f(x) sin(w*x) dx. It is used when f(x) is defined on [0, inf) and we extend it as an odd function. Some texts include a sqrt(2/pi) factor."
        },
        {
            "id": "q14-21-2",
            "question": "The Fourier cosine transform of f(x) is defined as:",
            "options": [
                "F_c(w) = integral(-inf to inf) f(x) cos(w*x) dx",
                "F_c(w) = integral(0 to inf) f(x) cos(w*x) dx",
                "F_c(w) = integral(0 to inf) f(x) sin(w*x) dx",
                "F_c(w) = (1/pi) * integral(0 to inf) f(x) cos(w*x) dx"
            ],
            "answer": 1,
            "explanation": "The Fourier cosine transform is defined as F_c(w) = integral(0 to inf) f(x) cos(w*x) dx. It applies when f(x) is extended as an even function from [0, inf) to (-inf, inf)."
        },
        {
            "id": "q14-21-3",
            "question": "Find the Fourier sine transform of f(x) = e^(-a*x) where a > 0.",
            "options": [
                "a/(a^2 + w^2)",
                "w/(a^2 + w^2)",
                "2*w/(a^2 + w^2)",
                "1/(a^2 + w^2)"
            ],
            "answer": 1,
            "explanation": "F_s(w) = integral(0 to inf) e^(-a*x) sin(w*x) dx. Using the standard result integral(0 to inf) e^(-a*x) sin(b*x) dx = b/(a^2 + b^2), we get F_s(w) = w/(a^2 + w^2)."
        },
        {
            "id": "q14-21-4",
            "question": "Find the Fourier cosine transform of f(x) = e^(-a*x) where a > 0.",
            "options": [
                "w/(a^2 + w^2)",
                "a/(a^2 + w^2)",
                "2*a/(a^2 + w^2)",
                "1/(a + w)"
            ],
            "answer": 1,
            "explanation": "F_c(w) = integral(0 to inf) e^(-a*x) cos(w*x) dx. Using the standard result integral(0 to inf) e^(-a*x) cos(b*x) dx = a/(a^2 + b^2), we get F_c(w) = a/(a^2 + w^2)."
        },
        {
            "id": "q14-21-5",
            "question": "The Fourier sine transform is used when the given boundary condition involves:",
            "options": [
                "The function value at x = 0 (Dirichlet condition)",
                "The derivative at x = 0 (Neumann condition)",
                "Both function value and derivative at x = 0",
                "Periodic boundary conditions"
            ],
            "answer": 0,
            "explanation": "The Fourier sine transform is appropriate when f(0) is prescribed (Dirichlet boundary condition), because sin(0) = 0 automatically satisfies homogeneous Dirichlet conditions. The cosine transform is used when f'(0) is prescribed (Neumann condition)."
        },
        {
            "id": "q14-21-6",
            "question": "The inverse Fourier sine transform is:",
            "options": [
                "f(x) = (2/pi) * integral(0 to inf) F_s(w) sin(w*x) dw",
                "f(x) = (1/pi) * integral(0 to inf) F_s(w) sin(w*x) dw",
                "f(x) = integral(0 to inf) F_s(w) cos(w*x) dw",
                "f(x) = (2/pi) * integral(0 to inf) F_s(w) cos(w*x) dw"
            ],
            "answer": 0,
            "explanation": "The inverse Fourier sine transform is f(x) = (2/pi) * integral(0 to inf) F_s(w) sin(w*x) dw. The Fourier sine transform pair is self-reciprocal with the (2/pi) factor in the inversion formula."
        },
        {
            "id": "q14-21-7",
            "question": "Find the Fourier cosine transform of f(x) = 1 for 0 < x < 1 and f(x) = 0 for x > 1.",
            "options": [
                "sin(w)/w",
                "cos(w)/w",
                "[1 - cos(w)]/w",
                "w * sin(w)"
            ],
            "answer": 0,
            "explanation": "F_c(w) = integral(0 to 1) 1 * cos(w*x) dx = [sin(w*x)/w] from 0 to 1 = sin(w)/w."
        },
        {
            "id": "q14-21-8",
            "question": "The Fourier sine transform of f''(x) (assuming f(0) = 0, f(x) -> 0 as x -> inf) is:",
            "options": [
                "-w^2 * F_s(w)",
                "-w^2 * F_s(w) + w * f(0)",
                "w^2 * F_s(w)",
                "-w^2 * F_c(w)"
            ],
            "answer": 0,
            "explanation": "Using integration by parts twice: F_s{f''(x)} = -w^2 * F_s(w) + w*f(0). Since f(0) = 0, this simplifies to -w^2 * F_s(w). The sine transform converts second derivatives cleanly when Dirichlet conditions hold."
        },
        {
            "id": "q14-21-9",
            "question": "Find the Fourier sine transform of f(x) = 1/x for x > 0.",
            "options": [
                "pi/2",
                "pi",
                "1",
                "The transform does not exist"
            ],
            "answer": 0,
            "explanation": "F_s(w) = integral(0 to inf) (1/x) sin(w*x) dx. Substituting t = w*x: = integral(0 to inf) sin(t)/t dt = pi/2 for w > 0. This uses the well-known Dirichlet integral result."
        },
        {
            "id": "q14-21-10",
            "question": "The Parseval's identity for Fourier sine transforms states:",
            "options": [
                "integral(0 to inf) |f(x)|^2 dx = (2/pi) * integral(0 to inf) |F_s(w)|^2 dw",
                "integral(0 to inf) |f(x)|^2 dx = integral(0 to inf) |F_s(w)|^2 dw",
                "integral(0 to inf) f(x) dx = F_s(0)",
                "integral(-inf to inf) |f(x)|^2 dx = (1/pi) * integral(0 to inf) |F_s(w)|^2 dw"
            ],
            "answer": 0,
            "explanation": "Parseval's identity for the Fourier sine transform is integral(0 to inf) [f(x)]^2 dx = (2/pi) * integral(0 to inf) [F_s(w)]^2 dw. This is the energy conservation relation for the sine transform."
        }
    ],
    "14-22": [
        {
            "id": "q14-22-1",
            "question": "To solve the heat equation partial u/partial t = k * partial^2 u/partial x^2 on 0 < x < inf with u(0, t) = 0, the appropriate transform is:",
            "options": [
                "Fourier cosine transform in x",
                "Fourier sine transform in x",
                "Fourier transform in t",
                "Laplace transform in x"
            ],
            "answer": 1,
            "explanation": "Since u(0, t) = 0 is a Dirichlet condition (function value specified at x = 0), the Fourier sine transform in x is appropriate. The sine transform naturally handles the homogeneous Dirichlet boundary condition because sin(0) = 0."
        },
        {
            "id": "q14-22-2",
            "question": "To solve the heat equation on 0 < x < inf with partial u/partial x (0, t) = 0 (insulated end), the appropriate transform is:",
            "options": [
                "Fourier sine transform in x",
                "Fourier cosine transform in x",
                "Full Fourier transform in x",
                "Laplace transform in t"
            ],
            "answer": 1,
            "explanation": "Since partial u/partial x (0, t) = 0 is a Neumann condition (derivative specified at x = 0), the Fourier cosine transform is appropriate. The cosine transform naturally handles homogeneous Neumann conditions."
        },
        {
            "id": "q14-22-3",
            "question": "When solving the wave equation partial^2 u/partial t^2 = c^2 * partial^2 u/partial x^2 on (-inf, inf) using the Fourier transform in x, the transformed equation becomes:",
            "options": [
                "d^2 U/dt^2 = -c^2 * w^2 * U",
                "d^2 U/dt^2 = c^2 * w^2 * U",
                "dU/dt = -c^2 * w^2 * U",
                "d^2 U/dt^2 + c * w * U = 0"
            ],
            "answer": 0,
            "explanation": "Taking the Fourier transform of both sides: partial^2 u/partial x^2 transforms to (-i*w)^2 * U = -w^2 * U. So the ODE becomes d^2 U/dt^2 = c^2 * (-w^2) * U = -c^2 * w^2 * U, which is a simple harmonic oscillator equation in t."
        },
        {
            "id": "q14-22-4",
            "question": "In solving Laplace's equation partial^2 u/partial x^2 + partial^2 u/partial y^2 = 0 in the upper half-plane (y > 0) with u(x, 0) = f(x), the Fourier transform in x gives:",
            "options": [
                "d^2 U/dy^2 - w^2 * U = 0",
                "d^2 U/dy^2 + w^2 * U = 0",
                "dU/dy - w * U = 0",
                "d^2 U/dy^2 + U = 0"
            ],
            "answer": 0,
            "explanation": "The Fourier transform of partial^2 u/partial x^2 is -w^2 * U(w, y). So Laplace's equation transforms to -w^2 * U + d^2 U/dy^2 = 0, i.e., d^2 U/dy^2 - w^2 * U = 0. The bounded solution for y > 0 is U = A(w) * e^(-|w|*y)."
        },
        {
            "id": "q14-22-5",
            "question": "Using Fourier transforms to solve the steady-state temperature u(x, y) in y > 0 with u(x, 0) = f(x), the solution is expressed as a convolution with which kernel?",
            "options": [
                "Poisson kernel: y/[pi * (x^2 + y^2)]",
                "Gaussian kernel: e^(-x^2/(4*y))/sqrt(4*pi*y)",
                "Dirac delta: delta(x)",
                "Green's function: ln(x^2 + y^2)"
            ],
            "answer": 0,
            "explanation": "The solution to Laplace's equation in the upper half-plane is u(x, y) = integral(-inf to inf) f(t) * [y/(pi * ((x-t)^2 + y^2))] dt. The kernel P(x, y) = y/[pi * (x^2 + y^2)] is called the Poisson kernel for the half-plane."
        },
        {
            "id": "q14-22-6",
            "question": "When applying the Fourier transform to solve a PDE on (-inf, inf), which condition is essential for the transform to exist?",
            "options": [
                "The solution must be periodic",
                "The solution must vanish as |x| -> inf",
                "The solution must be a polynomial",
                "The solution must be constant at the boundaries"
            ],
            "answer": 1,
            "explanation": "For the Fourier transform to exist, the function must be absolutely integrable, which typically requires f(x) -> 0 as |x| -> inf fast enough for convergence. This is a key condition when applying Fourier transforms to solve PDEs on infinite domains."
        },
        {
            "id": "q14-22-7",
            "question": "The solution of the diffusion equation partial u/partial t = k * partial^2 u/partial x^2 on (-inf, inf) with initial condition u(x, 0) = delta(x) is:",
            "options": [
                "u(x, t) = e^(-x^2/(4*k*t)) / sqrt(4*pi*k*t)",
                "u(x, t) = e^(-|x|*sqrt(k*t))",
                "u(x, t) = cos(x) * e^(-k*t)",
                "u(x, t) = 1/sqrt(2*pi*t)"
            ],
            "answer": 0,
            "explanation": "Taking the Fourier transform: dU/dt = -k*w^2*U, so U(w,t) = U(w,0)*e^(-k*w^2*t). Since u(x,0) = delta(x), U(w,0) = 1. Inverting: u(x,t) = (1/2*pi)*integral e^(-k*w^2*t)*e^(-i*w*x) dw = e^(-x^2/(4*k*t))/sqrt(4*pi*k*t). This is the fundamental solution (heat kernel)."
        },
        {
            "id": "q14-22-8",
            "question": "In applying Fourier sine transform to solve partial^2 u/partial x^2 + partial^2 u/partial y^2 = 0 for x > 0, y > 0 with u(0, y) = g(y), the transform is taken with respect to:",
            "options": [
                "x, because u(0, y) is given (Dirichlet in x)",
                "y, because the domain is semi-infinite in y",
                "Both x and y simultaneously",
                "Neither; Laplace transform should be used"
            ],
            "answer": 0,
            "explanation": "Since u(0, y) = g(y) is a Dirichlet condition in x, we apply the Fourier sine transform in x. The sine transform naturally handles the boundary condition at x = 0 and converts the PDE into an ODE in y."
        },
        {
            "id": "q14-22-9",
            "question": "Using Fourier transforms, solve partial u/partial t = 2 * partial^2 u/partial x^2 on (-inf, inf) with u(x, 0) = e^(-x^2). What is the solution u(x, t)?",
            "options": [
                "e^(-x^2/(1 + 8*t)) / sqrt(1 + 8*t)",
                "e^(-x^2) * e^(-2*t)",
                "e^(-(x^2 + 2*t))",
                "e^(-x^2) / (1 + t)"
            ],
            "answer": 0,
            "explanation": "The Fourier transform of e^(-x^2) is sqrt(pi) * e^(-w^2/4). The transform of the solution is U(w,t) = sqrt(pi)*e^(-w^2/4)*e^(-2*w^2*t) = sqrt(pi)*e^(-w^2*(1+8*t)/4). Inverting this Gaussian gives u(x,t) = e^(-x^2/(1+8*t))/sqrt(1+8*t)."
        },
        {
            "id": "q14-22-10",
            "question": "The Fourier transform method converts a linear PDE with constant coefficients into:",
            "options": [
                "A nonlinear PDE",
                "An algebraic equation or a simpler ODE",
                "A higher-order PDE",
                "An integral equation that cannot be solved"
            ],
            "answer": 1,
            "explanation": "The primary advantage of Fourier transforms is that they convert partial derivatives with respect to the transform variable into algebraic multiplications. This reduces a PDE to either an ODE (if one variable remains) or an algebraic equation (if all spatial variables are transformed)."
        }
    ],
    "14-23": [
        {
            "id": "q14-23-1",
            "question": "A partial differential equation is formed by eliminating arbitrary constants from a given relation. How many arbitrary constants in z = ax + by + ab lead to a PDE?",
            "options": [
                "1",
                "2",
                "3",
                "0"
            ],
            "answer": 1,
            "explanation": "The relation z = ax + by + ab contains two arbitrary constants a and b. Differentiating with respect to x and y: p = partial z/partial x = a, q = partial z/partial y = b. Substituting back: z = px + qy + pq. Two constants are eliminated to form the PDE."
        },
        {
            "id": "q14-23-2",
            "question": "Classify the PDE: partial^2 u/partial x^2 + 2 * partial^2 u/(partial x * partial y) + partial^2 u/partial y^2 = 0.",
            "options": [
                "Elliptic",
                "Parabolic",
                "Hyperbolic",
                "Cannot be determined"
            ],
            "answer": 1,
            "explanation": "For A*u_xx + 2B*u_xy + C*u_yy = 0, the discriminant is B^2 - A*C. Here A = 1, B = 1, C = 1. So B^2 - A*C = 1 - 1 = 0. Since the discriminant equals zero, the equation is parabolic."
        },
        {
            "id": "q14-23-3",
            "question": "Classify the PDE: partial^2 u/partial x^2 - partial^2 u/partial y^2 = 0.",
            "options": [
                "Elliptic",
                "Parabolic",
                "Hyperbolic",
                "None of these"
            ],
            "answer": 2,
            "explanation": "Here A = 1, B = 0, C = -1. Discriminant = B^2 - A*C = 0 - (1)(-1) = 1 > 0. Since the discriminant is positive, the equation is hyperbolic. This is the one-dimensional wave equation."
        },
        {
            "id": "q14-23-4",
            "question": "Classify the PDE: partial^2 u/partial x^2 + partial^2 u/partial y^2 = 0.",
            "options": [
                "Elliptic",
                "Parabolic",
                "Hyperbolic",
                "Mixed type"
            ],
            "answer": 0,
            "explanation": "Here A = 1, B = 0, C = 1. Discriminant = B^2 - A*C = 0 - 1 = -1 < 0. Since the discriminant is negative, the equation is elliptic. This is Laplace's equation."
        },
        {
            "id": "q14-23-5",
            "question": "Eliminate the arbitrary function from z = f(x^2 + y^2) to form a PDE.",
            "options": [
                "y * partial z/partial x - x * partial z/partial y = 0",
                "x * partial z/partial x + y * partial z/partial y = 0",
                "partial z/partial x + partial z/partial y = 0",
                "x * partial z/partial x - y * partial z/partial y = 0"
            ],
            "answer": 0,
            "explanation": "Differentiating: p = partial z/partial x = f'(x^2 + y^2) * 2x and q = partial z/partial y = f'(x^2 + y^2) * 2y. Dividing: p/q = x/y, so y*p - x*q = 0, i.e., y * partial z/partial x - x * partial z/partial y = 0."
        },
        {
            "id": "q14-23-6",
            "question": "The order of a PDE is determined by:",
            "options": [
                "The number of independent variables",
                "The highest power of the dependent variable",
                "The order of the highest partial derivative",
                "The number of arbitrary constants eliminated"
            ],
            "answer": 2,
            "explanation": "The order of a PDE is defined as the order of the highest partial derivative appearing in the equation. For example, if the highest derivative is partial^2 u/partial x^2, the PDE is of second order."
        },
        {
            "id": "q14-23-7",
            "question": "A PDE is said to be linear if:",
            "options": [
                "It involves only first-order derivatives",
                "The dependent variable and its derivatives appear only in the first degree and are not multiplied together",
                "The coefficients are constants",
                "It has exactly two independent variables"
            ],
            "answer": 1,
            "explanation": "A PDE is linear if the dependent variable and all its partial derivatives appear only to the first power (degree one) and are not multiplied with each other. The coefficients may be functions of the independent variables."
        },
        {
            "id": "q14-23-8",
            "question": "Form the PDE by eliminating a and b from z = (x + a)(y + b).",
            "options": [
                "z = p * q",
                "p * q = z",
                "z = p + q",
                "p * q = 1"
            ],
            "answer": 1,
            "explanation": "Differentiating: p = partial z/partial x = (y + b) and q = partial z/partial y = (x + a). So z = (x + a)(y + b) = q * p = p * q. The PDE is p * q = z."
        },
        {
            "id": "q14-23-9",
            "question": "Which of the following PDEs is quasi-linear?",
            "options": [
                "u_xx + u_yy = 0",
                "u * u_x + u_y = 0",
                "(u_x)^2 + (u_y)^2 = 1",
                "u_xx + (u_y)^2 = 0"
            ],
            "answer": 1,
            "explanation": "A quasi-linear PDE is one that is linear in the highest-order derivatives (the coefficients may depend on lower-order derivatives and the solution itself). In u * u_x + u_y = 0, the first-order derivatives appear linearly (to the first power, not multiplied together), making it quasi-linear. Option (c) is nonlinear since the first-order derivatives appear squared."
        },
        {
            "id": "q14-23-10",
            "question": "Classify the PDE: y * partial^2 u/partial x^2 + partial^2 u/partial y^2 = 0 at the point where y > 0.",
            "options": [
                "Elliptic",
                "Parabolic",
                "Hyperbolic",
                "Cannot classify without knowing u"
            ],
            "answer": 0,
            "explanation": "Here A = y, B = 0, C = 1. Discriminant = B^2 - A*C = 0 - y*1 = -y. For y > 0, the discriminant is -y < 0, so the equation is elliptic. Note: this equation changes type -- it is parabolic on y = 0 and hyperbolic for y < 0 (Tricomi equation)."
        }
    ],
    "14-24": [
        {
            "id": "q14-24-1",
            "question": "The general solution of the first-order PDE a*p + b*q = c (where p = partial z/partial x, q = partial z/partial y) is found using:",
            "options": [
                "Separation of variables",
                "Lagrange's method (method of characteristics)",
                "Fourier transforms",
                "Direct integration"
            ],
            "answer": 1,
            "explanation": "Lagrange's method (also called the method of characteristics) is the standard technique for solving first-order linear PDEs of the form a*p + b*q = c, where a, b, c may depend on x, y, z. The auxiliary equations are dx/a = dy/b = dz/c."
        },
        {
            "id": "q14-24-2",
            "question": "Solve the PDE: partial z/partial x + partial z/partial y = 0 using Lagrange's method.",
            "options": [
                "z = f(x + y)",
                "z = f(x - y)",
                "z = f(x * y)",
                "z = f(x/y)"
            ],
            "answer": 1,
            "explanation": "The auxiliary equations are dx/1 = dy/1 = dz/0. From dz/0 we get z = c1 (constant). From dx/1 = dy/1 we get x - y = c2. The general solution is z = f(x - y), where f is an arbitrary function."
        },
        {
            "id": "q14-24-3",
            "question": "For the PDE x*p + y*q = z, the auxiliary (characteristic) equations are:",
            "options": [
                "dx/x = dy/y = dz/z",
                "dx/1 = dy/1 = dz/1",
                "dx/z = dy/z = dz/(x*y)",
                "dx/y = dy/x = dz/z"
            ],
            "answer": 0,
            "explanation": "The Lagrange auxiliary equations for a*p + b*q = c are dx/a = dy/b = dz/c. Here a = x, b = y, c = z, so the auxiliary equations are dx/x = dy/y = dz/z."
        },
        {
            "id": "q14-24-4",
            "question": "From the auxiliary equations dx/x = dy/y = dz/z, the two independent solutions are:",
            "options": [
                "x/y = c1, y/z = c2",
                "x + y = c1, y + z = c2",
                "x*y = c1, y*z = c2",
                "x - y = c1, y - z = c2"
            ],
            "answer": 0,
            "explanation": "From dx/x = dy/y: integrating, ln(x) = ln(y) + const, so x/y = c1. From dy/y = dz/z: integrating, ln(y) = ln(z) + const, so y/z = c2. The general solution is f(x/y, y/z) = 0."
        },
        {
            "id": "q14-24-5",
            "question": "Solve: y^2 * p - x * y * q = x * (z - 2*y).",
            "options": [
                "f(x^2 + y^2, y*z - y^2) = 0",
                "f(x/y, z/y - 1) = 0",
                "f(x^2 + y^2, z*y^2) = 0",
                "f(x*y, z - 2*y) = 0"
            ],
            "answer": 0,
            "explanation": "The auxiliary equations are dx/(y^2) = dy/(-x*y) = dz/(x*(z - 2*y)). From the first two: x*dx + y*dy = 0, giving x^2 + y^2 = c1. Using the second and third ratios with appropriate multipliers yields the second integral y*z - y^2 = c2. General solution: f(x^2 + y^2, y*z - y^2) = 0."
        },
        {
            "id": "q14-24-6",
            "question": "The characteristic curves of the PDE p + 2*q = 3 are:",
            "options": [
                "x = t, y = 2*t (straight lines in x-y plane)",
                "x^2 + y^2 = const (circles)",
                "x*y = const (hyperbolas)",
                "y = x^2 (parabolas)"
            ],
            "answer": 0,
            "explanation": "The characteristic equations are dx/dt = 1, dy/dt = 2, dz/dt = 3. Solving: x = t + c1, y = 2*t + c2. Eliminating t: y = 2*x + const. These are straight lines with slope 2 in the x-y plane."
        },
        {
            "id": "q14-24-7",
            "question": "Solve the PDE: p + q = z, where p = partial z/partial x and q = partial z/partial y.",
            "options": [
                "z = f(x - y) * e^x",
                "z = f(x + y) * e^x",
                "z = f(x - y) + e^x",
                "z = e^(x+y) * f(x - y)"
            ],
            "answer": 0,
            "explanation": "Auxiliary equations: dx/1 = dy/1 = dz/z. From dx/1 = dy/1: x - y = c1. From dx/1 = dz/z: integrating, x = ln(z) + const, so z*e^(-x) = c2. General solution: z * e^(-x) = f(x - y), i.e., z = f(x - y) * e^x."
        },
        {
            "id": "q14-24-8",
            "question": "A Charpit's method is used to solve:",
            "options": [
                "Second-order linear PDEs",
                "First-order nonlinear PDEs of the form f(x, y, z, p, q) = 0",
                "Systems of PDEs",
                "PDEs with variable coefficients only"
            ],
            "answer": 1,
            "explanation": "Charpit's method is a general technique for solving first-order nonlinear PDEs of the form f(x, y, z, p, q) = 0. It finds a second relation g(x, y, z, p, q) = 0 compatible with the first, from which p and q are determined."
        },
        {
            "id": "q14-24-9",
            "question": "Solve: x * partial z/partial x + y * partial z/partial y = x + y.",
            "options": [
                "z = x + y + f(y/x)",
                "z = x + y + f(x*y)",
                "z = x*y + f(x/y)",
                "z = (x + y)^2 + f(x - y)"
            ],
            "answer": 0,
            "explanation": "Auxiliary equations: dx/x = dy/y = dz/(x + y). From dx/x = dy/y: y/x = c1. From dx/x = dz/(x + y): dz = (x + y)/x * dx = (1 + y/x) dx = (1 + c1) dx. So z = (1 + c1)*x + c2. Replacing c1 = y/x: z = x + y + c2. General solution: z = x + y + f(y/x)."
        },
        {
            "id": "q14-24-10",
            "question": "The number of arbitrary functions in the general solution of a first-order PDE in two independent variables is:",
            "options": [
                "0",
                "1",
                "2",
                "Depends on the equation"
            ],
            "answer": 1,
            "explanation": "The general solution of a first-order PDE in two independent variables contains one arbitrary function. This is analogous to the general solution of a first-order ODE containing one arbitrary constant. The arbitrary function arises from the characteristics."
        }
    ],
    "14-25": [
        {
            "id": "q14-25-1",
            "question": "The one-dimensional wave equation is:",
            "options": [
                "partial u/partial t = c^2 * partial^2 u/partial x^2",
                "partial^2 u/partial t^2 = c^2 * partial^2 u/partial x^2",
                "partial^2 u/partial x^2 + partial^2 u/partial y^2 = 0",
                "partial u/partial t + c * partial u/partial x = 0"
            ],
            "answer": 1,
            "explanation": "The one-dimensional wave equation is partial^2 u/partial t^2 = c^2 * partial^2 u/partial x^2, where c is the wave speed. It is a second-order hyperbolic PDE that describes vibrations of a string, sound waves, etc."
        },
        {
            "id": "q14-25-2",
            "question": "The general solution of the wave equation partial^2 u/partial t^2 = c^2 * partial^2 u/partial x^2 (d'Alembert's solution) is:",
            "options": [
                "u(x, t) = f(x + c*t) + g(x - c*t)",
                "u(x, t) = f(x) * g(t)",
                "u(x, t) = e^(-c^2*t) * f(x)",
                "u(x, t) = f(x*t) + g(x/t)"
            ],
            "answer": 0,
            "explanation": "D'Alembert's solution of the wave equation is u(x, t) = f(x + c*t) + g(x - c*t), where f and g are arbitrary functions determined by initial conditions. The terms represent waves traveling in the -x and +x directions respectively."
        },
        {
            "id": "q14-25-3",
            "question": "For a vibrating string of length L with fixed ends u(0, t) = 0 and u(L, t) = 0, the separated solution u(x, t) = X(x) * T(t) with separation constant -lambda^2 gives X(x) = ?",
            "options": [
                "X(x) = A*cos(lambda*x) + B*sin(lambda*x) with X(x) = B*sin(n*pi*x/L)",
                "X(x) = A*e^(lambda*x) + B*e^(-lambda*x)",
                "X(x) = A*x + B",
                "X(x) = A*cosh(lambda*x) + B*sinh(lambda*x)"
            ],
            "answer": 0,
            "explanation": "The ODE X'' + lambda^2 * X = 0 has solution X(x) = A*cos(lambda*x) + B*sin(lambda*x). Boundary conditions X(0) = 0 gives A = 0, and X(L) = 0 gives B*sin(lambda*L) = 0. For non-trivial solutions, lambda = n*pi/L, so X(x) = B*sin(n*pi*x/L)."
        },
        {
            "id": "q14-25-4",
            "question": "The natural frequencies of a vibrating string of length L with both ends fixed, governed by partial^2 u/partial t^2 = c^2 * partial^2 u/partial x^2, are:",
            "options": [
                "w_n = n * pi * c / L, for n = 1, 2, 3, ...",
                "w_n = n^2 * pi^2 * c / L^2",
                "w_n = n * c / L",
                "w_n = (2*n - 1) * pi * c / (2*L)"
            ],
            "answer": 0,
            "explanation": "With separation of variables, T'' + (n*pi*c/L)^2 * T = 0. The natural (angular) frequencies are w_n = n*pi*c/L for n = 1, 2, 3, ... The fundamental frequency is w_1 = pi*c/L and higher harmonics are integer multiples."
        },
        {
            "id": "q14-25-5",
            "question": "A string of length pi is fixed at both ends. If the initial displacement is u(x, 0) = sin(x) and initial velocity is u_t(x, 0) = 0, what is u(x, t)?",
            "options": [
                "u(x, t) = sin(x) * cos(c*t)",
                "u(x, t) = sin(x) * sin(c*t)",
                "u(x, t) = cos(x) * cos(c*t)",
                "u(x, t) = sin(x) * e^(-c*t)"
            ],
            "answer": 0,
            "explanation": "With L = pi, the eigenfunction sin(n*pi*x/pi) = sin(n*x). The initial displacement sin(x) matches n = 1 exactly. Zero initial velocity means only the cosine term in T(t) survives. So u(x, t) = sin(x) * cos(c*t)."
        },
        {
            "id": "q14-25-6",
            "question": "In d'Alembert's solution u = f(x + ct) + g(x - ct), the term g(x - ct) represents:",
            "options": [
                "A wave traveling in the negative x-direction with speed c",
                "A wave traveling in the positive x-direction with speed c",
                "A standing wave",
                "An exponentially decaying disturbance"
            ],
            "answer": 1,
            "explanation": "The term g(x - ct) represents a wave traveling in the positive x-direction with speed c. At time t, the profile g(x - ct) is the same shape as g(x) but shifted to the right by ct. Similarly, f(x + ct) travels in the negative x-direction."
        },
        {
            "id": "q14-25-7",
            "question": "A string of length L has both ends fixed. Using separation of variables, the solution is u(x, t) = sum over n of sin(n*pi*x/L) * [A_n * cos(n*pi*c*t/L) + B_n * sin(n*pi*c*t/L)]. The coefficients A_n are determined from:",
            "options": [
                "The initial velocity u_t(x, 0)",
                "The initial displacement u(x, 0)",
                "The boundary conditions at x = 0 and x = L",
                "The wave speed c"
            ],
            "answer": 1,
            "explanation": "Setting t = 0: u(x, 0) = sum of A_n * sin(n*pi*x/L). So A_n are the Fourier sine series coefficients of the initial displacement u(x, 0): A_n = (2/L) * integral(0 to L) u(x, 0) * sin(n*pi*x/L) dx."
        },
        {
            "id": "q14-25-8",
            "question": "For the wave equation with a string of length 1 and c = 1, if the initial conditions are u(x, 0) = 0 and u_t(x, 0) = sin(2*pi*x), what is u(x, t)?",
            "options": [
                "u = sin(2*pi*x) * sin(2*pi*t) / (2*pi)",
                "u = sin(2*pi*x) * cos(2*pi*t)",
                "u = sin(2*pi*x) * sin(2*pi*t)",
                "u = cos(2*pi*x) * sin(2*pi*t) / (2*pi)"
            ],
            "answer": 0,
            "explanation": "With u(x, 0) = 0, all A_n = 0. The initial velocity gives B_n * (n*pi*c/L) = coefficient from Fourier sine expansion of u_t(x, 0). Here L = 1, c = 1. u_t(x, 0) = sin(2*pi*x) matches n = 2: B_2 * 2*pi = 1, so B_2 = 1/(2*pi). Thus u = sin(2*pi*x) * sin(2*pi*t)/(2*pi)."
        },
        {
            "id": "q14-25-9",
            "question": "The wave equation is classified as:",
            "options": [
                "Elliptic",
                "Parabolic",
                "Hyperbolic",
                "Ultra-hyperbolic"
            ],
            "answer": 2,
            "explanation": "For partial^2 u/partial t^2 = c^2 * partial^2 u/partial x^2, rewrite as c^2 * u_xx - u_tt = 0. Here A = c^2, B = 0, C = -1. Discriminant = B^2 - AC = 0 - c^2*(-1) = c^2 > 0. Positive discriminant means hyperbolic."
        },
        {
            "id": "q14-25-10",
            "question": "Which boundary conditions are needed to uniquely solve the wave equation partial^2 u/partial t^2 = c^2 * partial^2 u/partial x^2 for 0 < x < L, t > 0?",
            "options": [
                "Only u(0, t) and u(L, t)",
                "Only u(x, 0) and u_t(x, 0)",
                "u(0, t), u(L, t), u(x, 0), and u_t(x, 0)",
                "Only u(x, 0)"
            ],
            "answer": 2,
            "explanation": "The wave equation is second-order in both x and t. We need two boundary conditions in x: u(0, t) and u(L, t), plus two initial conditions in t: u(x, 0) (initial displacement) and u_t(x, 0) (initial velocity). All four are needed for a unique solution."
        }
    ],
    "14-26": [
        {
            "id": "q14-26-1",
            "question": "The one-dimensional heat equation is:",
            "options": [
                "partial^2 u/partial t^2 = c^2 * partial^2 u/partial x^2",
                "partial u/partial t = k * partial^2 u/partial x^2",
                "partial^2 u/partial x^2 + partial^2 u/partial y^2 = 0",
                "partial u/partial t + k * partial u/partial x = 0"
            ],
            "answer": 1,
            "explanation": "The one-dimensional heat (diffusion) equation is partial u/partial t = k * partial^2 u/partial x^2, where k > 0 is the thermal diffusivity. It is a second-order parabolic PDE describing temperature distribution over time."
        },
        {
            "id": "q14-26-2",
            "question": "Using separation of variables u(x, t) = X(x) * T(t) in the heat equation u_t = k * u_xx, the separated equations are:",
            "options": [
                "X'' + lambda^2 * X = 0 and T' + k * lambda^2 * T = 0",
                "X'' - lambda^2 * X = 0 and T'' + k * lambda^2 * T = 0",
                "X'' + lambda * X = 0 and T' + lambda * T = 0",
                "X' + lambda * X = 0 and T'' + k * lambda * T = 0"
            ],
            "answer": 0,
            "explanation": "Substituting u = X*T: X*T' = k*X''*T, so T'/(k*T) = X''/X = -lambda^2 (separation constant must be negative for bounded solutions). This gives X'' + lambda^2*X = 0 and T' + k*lambda^2*T = 0."
        },
        {
            "id": "q14-26-3",
            "question": "For the heat equation on 0 < x < L with u(0, t) = 0, u(L, t) = 0, and u(x, 0) = f(x), the solution is:",
            "options": [
                "u = sum B_n * sin(n*pi*x/L) * e^(-k*(n*pi/L)^2 * t)",
                "u = sum B_n * cos(n*pi*x/L) * e^(-k*(n*pi/L)^2 * t)",
                "u = sum B_n * sin(n*pi*x/L) * cos(n*pi*c*t/L)",
                "u = sum B_n * e^(-n*t) * sin(n*x)"
            ],
            "answer": 0,
            "explanation": "With both ends at zero temperature, X(x) = sin(n*pi*x/L) and T(t) = e^(-k*(n*pi/L)^2 * t). The solution is u = sum(n=1 to inf) B_n * sin(n*pi*x/L) * e^(-k*(n*pi/L)^2 * t), where B_n = (2/L) * integral(0 to L) f(x) * sin(n*pi*x/L) dx."
        },
        {
            "id": "q14-26-4",
            "question": "The heat equation is classified as:",
            "options": [
                "Elliptic",
                "Parabolic",
                "Hyperbolic",
                "None of these"
            ],
            "answer": 1,
            "explanation": "The heat equation u_t = k*u_xx can be rewritten as k*u_xx - u_t = 0. As a second-order PDE in (x, t), the highest-order terms give A = k, B = 0, C = 0 (no u_tt term). Discriminant = B^2 - AC = 0. Zero discriminant means parabolic."
        },
        {
            "id": "q14-26-5",
            "question": "A rod of length L = pi with insulated lateral surface has ends kept at 0 degrees. Initial temperature is u(x, 0) = 3*sin(2*x) - 5*sin(4*x) and k = 1. Find u(x, t).",
            "options": [
                "u = 3*sin(2*x)*e^(-4*t) - 5*sin(4*x)*e^(-16*t)",
                "u = 3*sin(2*x)*e^(-2*t) - 5*sin(4*x)*e^(-4*t)",
                "u = 3*cos(2*x)*e^(-4*t) - 5*cos(4*x)*e^(-16*t)",
                "u = (3*sin(2*x) - 5*sin(4*x))*e^(-t)"
            ],
            "answer": 0,
            "explanation": "With L = pi and k = 1, the eigenvalues are lambda_n = n (since n*pi/L = n). The initial condition already gives B_2 = 3, B_4 = -5, all others zero. T_n(t) = e^(-n^2*t). So u = 3*sin(2*x)*e^(-4*t) - 5*sin(4*x)*e^(-16*t)."
        },
        {
            "id": "q14-26-6",
            "question": "For the heat equation, as t -> inf, the solution u(x, t) (with homogeneous boundary conditions) approaches:",
            "options": [
                "The initial condition f(x)",
                "Zero (the steady state for zero boundary temperatures)",
                "Infinity",
                "A periodic function"
            ],
            "answer": 1,
            "explanation": "Each term in the solution contains a factor e^(-k*(n*pi/L)^2*t) which decays to zero as t -> inf. Therefore the entire solution approaches zero, which is the steady-state temperature when both ends are maintained at zero degrees."
        },
        {
            "id": "q14-26-7",
            "question": "In the heat equation solution u = sum B_n * sin(n*pi*x/L) * e^(-k*n^2*pi^2*t/L^2), which term decays slowest?",
            "options": [
                "n = 1 (fundamental mode)",
                "The highest n term",
                "All terms decay at the same rate",
                "n = L/pi"
            ],
            "answer": 0,
            "explanation": "The decay rate is k*n^2*pi^2/L^2, which increases with n. The n = 1 term has the smallest exponent k*pi^2/L^2 and decays the slowest. For large t, the solution is approximately B_1 * sin(pi*x/L) * e^(-k*pi^2*t/L^2)."
        },
        {
            "id": "q14-26-8",
            "question": "For the heat equation with insulated ends (u_x(0, t) = 0, u_x(L, t) = 0), the separated spatial solutions are:",
            "options": [
                "sin(n*pi*x/L)",
                "cos(n*pi*x/L), including the n = 0 term",
                "e^(n*pi*x/L)",
                "x^n"
            ],
            "answer": 1,
            "explanation": "Insulated (Neumann) boundary conditions X'(0) = 0, X'(L) = 0 give X(x) = cos(n*pi*x/L) for n = 0, 1, 2, ... The n = 0 term (X = constant) represents the average temperature, which is preserved for insulated ends."
        },
        {
            "id": "q14-26-9",
            "question": "The steady-state temperature u(x) in a rod of length L with u(0) = T1 and u(L) = T2 satisfies:",
            "options": [
                "d^2u/dx^2 = 0, giving u(x) = T1 + (T2 - T1)*x/L",
                "du/dx = 0, giving u(x) = constant",
                "d^2u/dx^2 = u, giving u(x) = e^x",
                "du/dx = (T2 - T1)/L, giving u(x) = T1"
            ],
            "answer": 0,
            "explanation": "At steady state, u_t = 0, so the heat equation becomes k*d^2u/dx^2 = 0, i.e., d^2u/dx^2 = 0. Integrating twice: u = Ax + B. Applying u(0) = T1 gives B = T1; u(L) = T2 gives A = (T2 - T1)/L. So u(x) = T1 + (T2 - T1)*x/L, a linear profile."
        },
        {
            "id": "q14-26-10",
            "question": "The key physical difference between the wave equation and the heat equation is:",
            "options": [
                "The wave equation has no steady state but the heat equation does",
                "The wave equation preserves wave shapes (is reversible) while the heat equation is diffusive (irreversible, smoothing)",
                "The heat equation allows infinite speed of propagation while the wave equation has finite speed",
                "All of the above"
            ],
            "answer": 3,
            "explanation": "All three statements are correct. The wave equation is time-reversible and preserves energy (waves travel without change of shape in the ideal case). The heat equation is irreversible, smooths out discontinuities instantly, and mathematically allows disturbances to propagate at infinite speed. The heat equation also approaches a steady state while wave motion continues indefinitely."
        }
    ],
    "14-27": [
        {
            "id": "q14-27-1",
            "question": "Laplace's equation in two dimensions is:",
            "options": [
                "partial u/partial t = k * (partial^2 u/partial x^2 + partial^2 u/partial y^2)",
                "partial^2 u/partial x^2 + partial^2 u/partial y^2 = 0",
                "partial^2 u/partial x^2 - partial^2 u/partial y^2 = 0",
                "partial^2 u/partial x^2 + partial^2 u/partial y^2 = f(x, y)"
            ],
            "answer": 1,
            "explanation": "Laplace's equation in two dimensions is partial^2 u/partial x^2 + partial^2 u/partial y^2 = 0, often written as nabla^2 u = 0 or Delta u = 0. It is an elliptic PDE that governs steady-state temperature, electrostatic potential, and incompressible irrotational flow."
        },
        {
            "id": "q14-27-2",
            "question": "A function u(x, y) satisfying Laplace's equation is called:",
            "options": [
                "Analytic",
                "Harmonic",
                "Holomorphic",
                "Periodic"
            ],
            "answer": 1,
            "explanation": "A function that satisfies Laplace's equation (nabla^2 u = 0) is called a harmonic function. Harmonic functions have many special properties: they are infinitely differentiable, satisfy the mean value property, and obey the maximum principle."
        },
        {
            "id": "q14-27-3",
            "question": "Solve Laplace's equation partial^2 u/partial x^2 + partial^2 u/partial y^2 = 0 in the rectangle 0 < x < a, 0 < y < b, with u(x, 0) = 0, u(x, b) = 0, u(0, y) = 0, and u(a, y) = f(y). The separated solution in x is of the form:",
            "options": [
                "X(x) = A*cos(lambda*x) + B*sin(lambda*x)",
                "X(x) = A*cosh(lambda*x) + B*sinh(lambda*x), reduced to sinh(lambda*x) by X(0) = 0",
                "X(x) = A*e^(lambda*x)",
                "X(x) = A*x + B"
            ],
            "answer": 1,
            "explanation": "With u(x, 0) = 0 and u(x, b) = 0, the Y equation gives Y'' + lambda^2*Y = 0 with Y(0) = 0, Y(b) = 0, so Y = sin(n*pi*y/b) and lambda_n = n*pi/b. The X equation is X'' - lambda^2*X = 0, giving X = A*cosh(lambda*x) + B*sinh(lambda*x). With X(0) = 0, A = 0, so X = B*sinh(n*pi*x/b)."
        },
        {
            "id": "q14-27-4",
            "question": "The maximum principle for harmonic functions states:",
            "options": [
                "A harmonic function always has a maximum inside the domain",
                "A non-constant harmonic function attains its maximum and minimum only on the boundary of the domain",
                "The maximum of a harmonic function equals the sum of boundary values",
                "Harmonic functions are always bounded"
            ],
            "answer": 1,
            "explanation": "The maximum principle states that a non-constant harmonic function cannot attain its maximum or minimum value in the interior of the domain; the extrema must occur on the boundary. This is a fundamental property used in proving uniqueness of solutions."
        },
        {
            "id": "q14-27-5",
            "question": "Laplace's equation in polar coordinates (r, theta) is:",
            "options": [
                "partial^2 u/partial r^2 + (1/r) * partial u/partial r + (1/r^2) * partial^2 u/partial theta^2 = 0",
                "partial^2 u/partial r^2 + partial^2 u/partial theta^2 = 0",
                "partial^2 u/partial r^2 + (1/r^2) * partial^2 u/partial theta^2 = 0",
                "partial^2 u/partial r^2 + (2/r) * partial u/partial r + (1/r^2) * partial^2 u/partial theta^2 = 0"
            ],
            "answer": 0,
            "explanation": "Using the transformation x = r*cos(theta), y = r*sin(theta), Laplace's equation transforms to partial^2 u/partial r^2 + (1/r)*partial u/partial r + (1/r^2)*partial^2 u/partial theta^2 = 0. Note: the (2/r) coefficient appears in the 3D spherical version, not 2D polar."
        },
        {
            "id": "q14-27-6",
            "question": "For Laplace's equation inside a circle of radius R with u(R, theta) = f(theta), the solution is given by:",
            "options": [
                "u(r, theta) = A_0/2 + sum(n=1 to inf) (r/R)^n * [A_n*cos(n*theta) + B_n*sin(n*theta)]",
                "u(r, theta) = sum(n=1 to inf) (R/r)^n * [A_n*cos(n*theta) + B_n*sin(n*theta)]",
                "u(r, theta) = sum(n=0 to inf) r^n * e^(i*n*theta)",
                "u(r, theta) = A_0 + sum(n=1 to inf) (r*R)^n * cos(n*theta)"
            ],
            "answer": 0,
            "explanation": "Inside the circle, boundedness at r = 0 eliminates r^(-n) terms. The solution is u(r, theta) = A_0/2 + sum(r/R)^n * [A_n*cos(n*theta) + B_n*sin(n*theta)], where A_n and B_n are Fourier coefficients of f(theta)."
        },
        {
            "id": "q14-27-7",
            "question": "The Poisson integral formula for the solution of Laplace's equation inside a circle of radius R is:",
            "options": [
                "u(r, theta) = (R^2 - r^2)/(2*pi) * integral(0 to 2*pi) f(phi) / (R^2 - 2*R*r*cos(theta - phi) + r^2) dphi",
                "u(r, theta) = (1/2*pi) * integral(0 to 2*pi) f(phi) dphi",
                "u(r, theta) = f(theta) * (R - r)/R",
                "u(r, theta) = integral(0 to 2*pi) f(phi) * ln|r - R| dphi"
            ],
            "answer": 0,
            "explanation": "The Poisson integral formula is u(r, theta) = (R^2 - r^2)/(2*pi) * integral(0 to 2*pi) f(phi)/(R^2 - 2*R*r*cos(theta - phi) + r^2) dphi. At r = 0, this reduces to u(0, 0) = (1/2*pi) * integral(0 to 2*pi) f(phi) dphi, which is the mean value property."
        },
        {
            "id": "q14-27-8",
            "question": "The mean value property of harmonic functions states that for u satisfying nabla^2 u = 0:",
            "options": [
                "u at any point equals the average of u over any circle centered at that point (contained in the domain)",
                "u at any point equals the maximum of u on any surrounding circle",
                "u at any point equals zero",
                "The integral of u over the domain is zero"
            ],
            "answer": 0,
            "explanation": "The mean value property states that the value of a harmonic function at any point P equals the average (mean) of its values on any circle (in 2D) or sphere (in 3D) centered at P that lies within the domain. This is u(P) = (1/2*pi) * integral(circle) u ds."
        },
        {
            "id": "q14-27-9",
            "question": "Solve Laplace's equation in a square 0 < x < pi, 0 < y < pi, with u(0, y) = 0, u(pi, y) = 0, u(x, 0) = 0, and u(x, pi) = sin(3*x). What is u(x, y)?",
            "options": [
                "u = sin(3*x) * sinh(3*y) / sinh(3*pi)",
                "u = sin(3*x) * cosh(3*y) / cosh(3*pi)",
                "u = sin(3*x) * e^(3*y) / e^(3*pi)",
                "u = sin(3*x) * sin(3*y)"
            ],
            "answer": 0,
            "explanation": "The boundary conditions at x = 0 and x = pi give X = sin(n*x). The Y equation Y'' - n^2*Y = 0 with Y(0) = 0 gives Y = sinh(n*y). The condition u(x, pi) = sin(3*x) picks out n = 3: B*sinh(3*pi) = 1, so B = 1/sinh(3*pi). Thus u = sin(3*x) * sinh(3*y)/sinh(3*pi)."
        },
        {
            "id": "q14-27-10",
            "question": "Poisson's equation nabla^2 u = f(x, y) differs from Laplace's equation in that:",
            "options": [
                "Poisson's equation has a nonzero source term f(x, y) on the right-hand side",
                "Poisson's equation is hyperbolic while Laplace's is elliptic",
                "Poisson's equation requires initial conditions",
                "Poisson's equation cannot be solved by separation of variables"
            ],
            "answer": 0,
            "explanation": "Poisson's equation nabla^2 u = f(x, y) has a nonzero right-hand side (source/sink term) while Laplace's equation has zero: nabla^2 u = 0. Poisson's equation is still elliptic. It arises when there are sources (e.g., charge distribution in electrostatics: nabla^2 V = -rho/epsilon_0)."
        }
    ]
}

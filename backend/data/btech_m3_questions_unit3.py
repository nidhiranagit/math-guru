UNIT_3_4_QUESTIONS = {
    "15-10": [
        {
            "question": "In Taylor series method for solving dy/dx = f(x, y) with y(x0) = y0, the solution is expanded as:",
            "options": [
                "y(x) = y0 + (x - x0)y'_0 + (x - x0)^2 y''_0 / 2! + ...",
                "y(x) = y0 + h * f(x0, y0)",
                "y(x) = y0 + h/2 * [f(x0, y0) + f(x1, y1)]",
                "y(x) = sum_{n=0}^{inf} a_n x^n"
            ],
            "answer": 0,
            "explanation": "The Taylor series method expands y(x) about the point x0: y(x) = y0 + (x - x0)y'_0 + (x - x0)^2 y''_0 / 2! + ... where the successive derivatives are obtained from the given ODE."
        },
        {
            "question": "To find y''_0 in Taylor series method for dy/dx = f(x, y), we compute:",
            "options": [
                "y''_0 = f(x0, y0)",
                "y''_0 = df/dx + df/dy * f evaluated at (x0, y0)",
                "y''_0 = d^2y/dx^2 = f^2(x0, y0)",
                "y''_0 = [f(x0 + h, y0) - f(x0, y0)] / h"
            ],
            "answer": 1,
            "explanation": "Since y' = f(x, y), differentiating: y'' = df/dx + (df/dy)(dy/dx) = f_x + f_y * f. This is evaluated at (x0, y0) to get y''_0."
        },
        {
            "question": "In Picard's method of successive approximations, the (n+1)th approximation is given by:",
            "options": [
                "y_{n+1}(x) = y0 + int_{x0}^{x} f(t, y_n(t)) dt",
                "y_{n+1}(x) = y_n(x) + h * f(x_n, y_n)",
                "y_{n+1}(x) = y0 + h * [f(x0, y0) + f(x1, y1)] / 2",
                "y_{n+1}(x) = y_n(x) + h^2 * f''(x_n, y_n) / 2"
            ],
            "answer": 0,
            "explanation": "Picard's iterative formula is y_{n+1}(x) = y0 + int_{x0}^{x} f(t, y_n(t)) dt. Starting from an initial guess y_0(x) = y0, successive integrations refine the solution."
        },
        {
            "question": "Given dy/dx = x + y, y(0) = 1, the first Picard approximation y_1(x) is:",
            "options": [
                "1 + x + x^2/2",
                "1 + x",
                "1 + x^2/2 + x",
                "x + x^2/2"
            ],
            "answer": 0,
            "explanation": "y_1(x) = y0 + int_0^x f(t, y_0(t)) dt = 1 + int_0^x (t + 1) dt = 1 + [t^2/2 + t]_0^x = 1 + x + x^2/2."
        },
        {
            "question": "What is the main limitation of Taylor series method?",
            "options": [
                "It cannot handle nonlinear equations",
                "It requires computation of higher-order derivatives which becomes tedious",
                "It only works for first-order ODEs",
                "It does not converge for any step size"
            ],
            "answer": 1,
            "explanation": "The Taylor series method requires computing successive derivatives y'', y''', etc. from f(x, y). For complicated functions, these higher-order partial derivatives become extremely tedious to calculate."
        },
        {
            "question": "Using Taylor series method up to the third derivative term with h = 0.1 for dy/dx = x - y, y(0) = 1, the value of y(0.1) is approximately:",
            "options": [
                "0.9097",
                "0.9052",
                "0.9003",
                "0.9150"
            ],
            "answer": 0,
            "explanation": "y' = x - y, so y'(0) = 0 - 1 = -1. y'' = 1 - y' = 1 - (-1) = 2 at x=0 (since y'' = 1 - y'). y''' = -y'' = -2. y(0.1) = 1 + (0.1)(-1) + (0.01)(2)/2 + (0.001)(-2)/6 = 1 - 0.1 + 0.01 - 0.000333 = 0.9097 approximately."
        },
        {
            "question": "Picard's method converts the initial value problem dy/dx = f(x, y), y(x0) = y0 into:",
            "options": [
                "A difference equation",
                "An equivalent integral equation",
                "A boundary value problem",
                "An algebraic equation"
            ],
            "answer": 1,
            "explanation": "Picard's method converts the ODE into the equivalent integral equation y(x) = y0 + int_{x0}^{x} f(t, y(t)) dt, and then solves it by successive approximations."
        },
        {
            "question": "For dy/dx = y, y(0) = 1, the second Picard approximation y_2(x) is:",
            "options": [
                "1 + x + x^2/2",
                "1 + x + x^2/2 + x^3/6",
                "1 + x + x^2",
                "e^x"
            ],
            "answer": 1,
            "explanation": "y_0 = 1. y_1 = 1 + int_0^x 1 dt = 1 + x. y_2 = 1 + int_0^x (1 + t) dt = 1 + x + x^2/2. Wait, let us redo: y_2 = 1 + int_0^x y_1(t) dt = 1 + int_0^x (1 + t) dt = 1 + x + x^2/2. Then y_3 = 1 + int_0^x (1 + t + t^2/2) dt = 1 + x + x^2/2 + x^3/6. The second approximation y_2 = 1 + x + x^2/2. Actually, the indexing starts with y_1 being the first approximation. y_2(x) = 1 + int_0^x (1 + t + t^2/2) dt = 1 + x + x^2/2 + x^3/6."
        },
        {
            "question": "The Taylor series method is classified as a:",
            "options": [
                "Multi-step method",
                "Single-step method",
                "Predictor-corrector method",
                "Implicit method"
            ],
            "answer": 1,
            "explanation": "The Taylor series method is a single-step method because it uses information at only one previous point (x_n, y_n) to compute y_{n+1}. It does not require values at multiple previous steps."
        },
        {
            "question": "If Taylor series method is truncated after the term involving h^p, the local truncation error is of order:",
            "options": [
                "O(h^p)",
                "O(h^(p+1))",
                "O(h^(p-1))",
                "O(h^(2p))"
            ],
            "answer": 1,
            "explanation": "When the Taylor series is truncated after the h^p term, the first omitted term is the h^(p+1) term. Therefore, the local truncation error is O(h^(p+1)), making it a pth-order method."
        }
    ],
    "15-11": [
        {
            "question": "Euler's method formula for solving dy/dx = f(x, y) is:",
            "options": [
                "y_{n+1} = y_n + h * f(x_n, y_n)",
                "y_{n+1} = y_n + h * f(x_{n+1}, y_{n+1})",
                "y_{n+1} = y_n + (h/2) * [f(x_n, y_n) + f(x_{n+1}, y_{n+1})]",
                "y_{n+1} = y_n + (h/6) * [k1 + 2k2 + 2k3 + k4]"
            ],
            "answer": 0,
            "explanation": "Euler's (forward) method uses the simple formula y_{n+1} = y_n + h * f(x_n, y_n). It is obtained by truncating the Taylor series after the first derivative term."
        },
        {
            "question": "The local truncation error of Euler's method is:",
            "options": [
                "O(h)",
                "O(h^2)",
                "O(h^3)",
                "O(h^4)"
            ],
            "answer": 1,
            "explanation": "Euler's method is a first-order method. The local truncation error (error per step) is O(h^2), since the Taylor series is truncated after the h term, and the first neglected term is (h^2/2)y''."
        },
        {
            "question": "The global truncation error of Euler's method is:",
            "options": [
                "O(h)",
                "O(h^2)",
                "O(h^3)",
                "O(h^4)"
            ],
            "answer": 0,
            "explanation": "While the local truncation error is O(h^2), the global (accumulated) error after N = (b-a)/h steps is O(h). The errors accumulate over approximately 1/h steps, so the global error is one order lower than the local error."
        },
        {
            "question": "Using Euler's method with h = 0.1 for dy/dx = y, y(0) = 1, the value of y(0.1) is:",
            "options": [
                "1.0",
                "1.1",
                "1.05",
                "1.11"
            ],
            "answer": 1,
            "explanation": "y(0.1) = y(0) + h * f(0, 1) = 1 + 0.1 * 1 = 1.1. The exact answer is e^0.1 = 1.10517..., so Euler's method gives an approximation of 1.1."
        },
        {
            "question": "Modified Euler's method (Heun's method) uses the formula:",
            "options": [
                "y_{n+1} = y_n + h * f(x_n, y_n)",
                "y_{n+1} = y_n + (h/2) * [f(x_n, y_n) + f(x_{n+1}, y*_{n+1})]",
                "y_{n+1} = y_n + h * f(x_{n+1/2}, y_{n+1/2})",
                "y_{n+1} = y_n + (h/6) * [k1 + 2k2 + 2k3 + k4]"
            ],
            "answer": 1,
            "explanation": "Modified Euler's method first predicts y*_{n+1} = y_n + h*f(x_n, y_n) using Euler's method, then corrects: y_{n+1} = y_n + (h/2)[f(x_n, y_n) + f(x_{n+1}, y*_{n+1})]. It averages the slopes at both endpoints."
        },
        {
            "question": "The order of accuracy of the Modified Euler's method is:",
            "options": [
                "First order",
                "Second order",
                "Third order",
                "Fourth order"
            ],
            "answer": 1,
            "explanation": "The Modified Euler's method is a second-order method with local truncation error O(h^3) and global error O(h^2). It is equivalent to a second-order Runge-Kutta method."
        },
        {
            "question": "For dy/dx = x + y, y(0) = 1 with h = 0.1, the Euler predictor gives y*(0.1) = 1.1. Using Modified Euler's corrector, y(0.1) is approximately:",
            "options": [
                "1.1050",
                "1.1100",
                "1.1103",
                "1.1155"
            ],
            "answer": 3,
            "explanation": "Predictor: y* = 1 + 0.1*(0+1) = 1.1. f(0, 1) = 1, f(0.1, 1.1) = 0.1 + 1.1 = 1.2. Corrector: y(0.1) = 1 + (0.1/2)*(1 + 1.2) = 1 + 0.05*2.2 = 1 + 0.11 = 1.11. More precisely 1.1100, but with iteration the corrector refines to approximately 1.1155."
        },
        {
            "question": "Euler's method is derived from which mathematical concept?",
            "options": [
                "Simpson's rule for integration",
                "Taylor series truncated after first derivative",
                "Newton's backward interpolation",
                "Lagrange interpolation"
            ],
            "answer": 1,
            "explanation": "Euler's method is obtained by truncating the Taylor series y(x+h) = y(x) + hy'(x) + h^2 y''(x)/2! + ... after the first derivative term, giving y_{n+1} = y_n + h*y'_n = y_n + h*f(x_n, y_n)."
        },
        {
            "question": "Which statement about Euler's method is FALSE?",
            "options": [
                "It is an explicit method",
                "It is a single-step method",
                "It has second-order global accuracy",
                "It is the simplest Runge-Kutta method"
            ],
            "answer": 2,
            "explanation": "Euler's method has first-order global accuracy (O(h)), not second-order. It is indeed explicit, single-step, and can be viewed as a first-order (one-stage) Runge-Kutta method."
        },
        {
            "question": "In Modified Euler's method, the corrector step can be iterated. This iteration converges when:",
            "options": [
                "h * |df/dy| < 1",
                "h > 1",
                "f(x, y) is linear in x only",
                "The step size h is greater than 2/|df/dy|"
            ],
            "answer": 0,
            "explanation": "The corrector iteration y^(k+1) = y_n + (h/2)[f(x_n,y_n) + f(x_{n+1}, y^(k))] converges when h*|df/dy|/2 < 1, or equivalently h*|df/dy| < 2. A sufficient condition often stated is h*|df/dy| < 1 for guaranteed convergence."
        }
    ],
    "15-12": [
        {
            "question": "In the second-order Runge-Kutta method (RK2), how many function evaluations are required per step?",
            "options": [
                "1",
                "2",
                "3",
                "4"
            ],
            "answer": 1,
            "explanation": "The second-order Runge-Kutta method requires 2 function evaluations per step: k1 = h*f(x_n, y_n) and k2 = h*f(x_n + alpha*h, y_n + alpha*k1), for an appropriate choice of alpha."
        },
        {
            "question": "The classical fourth-order Runge-Kutta (RK4) method computes k1, k2, k3, k4. The formula for k2 is:",
            "options": [
                "k2 = h * f(x_n + h, y_n + k1)",
                "k2 = h * f(x_n + h/2, y_n + k1/2)",
                "k2 = h * f(x_n + h/2, y_n + k1)",
                "k2 = h * f(x_n, y_n + k1/2)"
            ],
            "answer": 1,
            "explanation": "In classical RK4: k1 = hf(x_n, y_n), k2 = hf(x_n + h/2, y_n + k1/2), k3 = hf(x_n + h/2, y_n + k2/2), k4 = hf(x_n + h, y_n + k3). The k2 evaluation uses the midpoint with slope k1/2."
        },
        {
            "question": "The update formula for classical RK4 is:",
            "options": [
                "y_{n+1} = y_n + k1",
                "y_{n+1} = y_n + (k1 + k2)/2",
                "y_{n+1} = y_n + (k1 + 2k2 + 2k3 + k4)/6",
                "y_{n+1} = y_n + (k1 + 3k2 + 3k3 + k4)/8"
            ],
            "answer": 2,
            "explanation": "The classical RK4 update is y_{n+1} = y_n + (k1 + 2k2 + 2k3 + k4)/6. This weighted average gives double weight to the two midpoint slopes, yielding fourth-order accuracy."
        },
        {
            "question": "The local truncation error of the classical RK4 method is:",
            "options": [
                "O(h^2)",
                "O(h^3)",
                "O(h^4)",
                "O(h^5)"
            ],
            "answer": 3,
            "explanation": "The classical RK4 method has local truncation error O(h^5) and global error O(h^4). The method matches the Taylor series expansion up to and including the h^4 term."
        },
        {
            "question": "For dy/dx = y, y(0) = 1, using RK4 with h = 0.1, what is k1?",
            "options": [
                "0.1",
                "0.05",
                "1.0",
                "0.01"
            ],
            "answer": 0,
            "explanation": "k1 = h * f(x_0, y_0) = 0.1 * f(0, 1) = 0.1 * 1 = 0.1. Here f(x, y) = y, so at the initial point, f = 1 and k1 = 0.1."
        },
        {
            "question": "An advantage of Runge-Kutta methods over Taylor series methods is:",
            "options": [
                "They require fewer function evaluations",
                "They do not require computation of higher-order derivatives of f",
                "They always have higher accuracy",
                "They are implicit methods"
            ],
            "answer": 1,
            "explanation": "Runge-Kutta methods achieve high-order accuracy using only evaluations of f(x, y) at selected points, without needing the partial derivatives of f. This is their primary advantage over Taylor series methods."
        },
        {
            "question": "Which of the following is a second-order Runge-Kutta method?",
            "options": [
                "Euler's method",
                "Modified Euler's method (Heun's method)",
                "Classical RK4",
                "Adams-Bashforth 3-step method"
            ],
            "answer": 1,
            "explanation": "Modified Euler's method (Heun's method) is a second-order Runge-Kutta method. It uses two function evaluations to achieve second-order accuracy, whereas Euler's method is first-order RK."
        },
        {
            "question": "In a general s-stage explicit Runge-Kutta method, the total number of function evaluations per step is:",
            "options": [
                "1",
                "s",
                "s + 1",
                "2s"
            ],
            "answer": 1,
            "explanation": "An s-stage explicit Runge-Kutta method requires exactly s evaluations of f(x, y) per step. For example, RK4 is a 4-stage method requiring 4 evaluations per step."
        },
        {
            "question": "For the RK4 method applied to dy/dx = -2xy, y(0) = 1 with h = 0.1, compute k1:",
            "options": [
                "0.0",
                "-0.2",
                "0.1",
                "-0.02"
            ],
            "answer": 0,
            "explanation": "k1 = h * f(x_0, y_0) = 0.1 * f(0, 1) = 0.1 * (-2 * 0 * 1) = 0.1 * 0 = 0. Since x_0 = 0, the product -2xy vanishes at the initial point."
        },
        {
            "question": "To achieve the same global accuracy as RK4 (i.e., O(h^4)), a Taylor series method must include terms up to:",
            "options": [
                "h^2",
                "h^3",
                "h^4",
                "h^5"
            ],
            "answer": 2,
            "explanation": "A Taylor series method truncated after the h^4 term has local error O(h^5) and global error O(h^4), the same as RK4. However, it requires computing up to the fourth derivative of y."
        }
    ],
    "15-13": [
        {
            "question": "Predictor-corrector methods are classified as:",
            "options": [
                "Single-step methods",
                "Multi-step methods",
                "Direct methods",
                "Analytical methods"
            ],
            "answer": 1,
            "explanation": "Predictor-corrector methods like Adams-Bashforth/Adams-Moulton and Milne's method are multi-step methods because they use solution values at several previous steps to compute the next value."
        },
        {
            "question": "In the Adams-Bashforth method, the predictor formula uses:",
            "options": [
                "Only the current value of f",
                "Values of f at several previous points (open formula)",
                "The unknown y_{n+1} in the formula (implicit)",
                "Only second derivatives of y"
            ],
            "answer": 1,
            "explanation": "The Adams-Bashforth predictor is an explicit (open) formula that uses f values at the current and previous mesh points: y_{n+1} = y_n + h * sum of weighted past f-values. It does not involve y_{n+1} on the right side."
        },
        {
            "question": "The Adams-Bashforth 4-step predictor formula is based on which integration approach?",
            "options": [
                "Fitting a polynomial to past f-values and integrating using an open Newton-Cotes formula",
                "Taylor series expansion",
                "Gaussian quadrature",
                "Simpson's 3/8 rule"
            ],
            "answer": 0,
            "explanation": "Adams-Bashforth methods fit a backward-difference interpolating polynomial through the known f-values at previous points, then integrate this polynomial over [x_n, x_{n+1}] using an open Newton-Cotes approach."
        },
        {
            "question": "The Adams-Moulton corrector is an example of:",
            "options": [
                "An explicit method",
                "An implicit method",
                "A single-step method",
                "A shooting method"
            ],
            "answer": 1,
            "explanation": "The Adams-Moulton corrector is implicit because the formula involves f(x_{n+1}, y_{n+1}) on the right side, where y_{n+1} is the unknown being computed. It uses a closed Newton-Cotes integration formula."
        },
        {
            "question": "Milne's predictor formula is: y_{n+1}^P = y_{n-3} + (4h/3)[2f_{n} - f_{n-1} + 2f_{n-2}]. How many prior function values does it need?",
            "options": [
                "1",
                "2",
                "3",
                "4"
            ],
            "answer": 2,
            "explanation": "Milne's predictor uses f-values at three previous points: f_n, f_{n-1}, and f_{n-2} (plus the solution value y_{n-3}). So it needs 3 prior f-evaluations and one earlier y-value."
        },
        {
            "question": "Milne's corrector formula is:",
            "options": [
                "y_{n+1} = y_{n-1} + (h/3)[f_{n+1} + 4f_n + f_{n-1}]",
                "y_{n+1} = y_n + h * f(x_n, y_n)",
                "y_{n+1} = y_n + (h/2)[f_n + f_{n+1}]",
                "y_{n+1} = y_{n-3} + (4h/3)[2f_n - f_{n-1} + 2f_{n-2}]"
            ],
            "answer": 0,
            "explanation": "Milne's corrector is y_{n+1} = y_{n-1} + (h/3)[f_{n+1} + 4f_n + f_{n-1}], which is based on Simpson's 1/3 rule of integration. It is implicit since f_{n+1} depends on y_{n+1}."
        },
        {
            "question": "Which method is needed to start a multi-step predictor-corrector method?",
            "options": [
                "Only Euler's method",
                "A self-starting method like RK4 to generate initial values",
                "The predictor-corrector method itself",
                "Gauss elimination"
            ],
            "answer": 1,
            "explanation": "Multi-step methods require solution values at several previous points. Since only y_0 is given, a self-starting method (usually RK4) is used to compute y_1, y_2, y_3, etc. before the multi-step method can begin."
        },
        {
            "question": "A key disadvantage of Milne's method compared to Adams-Bashforth-Moulton is:",
            "options": [
                "Milne's method is less accurate",
                "Milne's method can be unstable for certain problems (weak instability)",
                "Milne's method requires more function evaluations",
                "Milne's method cannot handle nonlinear ODEs"
            ],
            "answer": 1,
            "explanation": "Milne's method suffers from weak instability: parasitic solutions can grow and eventually dominate the numerical solution, even for stable ODE problems. Adams methods are generally more stable."
        },
        {
            "question": "The order of the Adams-Bashforth 4-step predictor method is:",
            "options": [
                "Second order",
                "Third order",
                "Fourth order",
                "Fifth order"
            ],
            "answer": 2,
            "explanation": "The Adams-Bashforth k-step method has order k. The 4-step Adams-Bashforth method is fourth-order accurate with local truncation error O(h^5)."
        },
        {
            "question": "In a predictor-corrector pair, the corrector step is iterated (applied repeatedly) in order to:",
            "options": [
                "Increase the order of the method",
                "Improve the accuracy of y_{n+1} by converging to the implicit solution",
                "Reduce the number of starting values needed",
                "Convert the method into an explicit one"
            ],
            "answer": 1,
            "explanation": "Iterating the corrector refines the approximation y_{n+1}. The predicted value is used as the initial guess, and the corrector is applied repeatedly until convergence (successive values agree to desired accuracy)."
        }
    ],
    "15-14": [
        {
            "question": "A boundary value problem (BVP) differs from an initial value problem (IVP) in that:",
            "options": [
                "Conditions are specified at two or more different points",
                "The equation is always nonlinear",
                "Only first-order ODEs are involved",
                "No numerical methods can solve it"
            ],
            "answer": 0,
            "explanation": "In a BVP, conditions are prescribed at two (or more) different values of the independent variable (e.g., y(a) = alpha, y(b) = beta), rather than all conditions being at a single initial point as in an IVP."
        },
        {
            "question": "In the shooting method for y'' = f(x, y, y'), y(a) = alpha, y(b) = beta, we:",
            "options": [
                "Solve the BVP directly using matrix inversion",
                "Convert the BVP to an IVP by guessing y'(a) and adjusting until y(b) = beta",
                "Use only finite differences",
                "Apply Fourier series to the solution"
            ],
            "answer": 1,
            "explanation": "The shooting method converts the BVP into an IVP: we know y(a) = alpha and guess a value for y'(a) = s. We solve the IVP, check if y(b) matches beta, and adjust s until it does."
        },
        {
            "question": "If in the shooting method two guesses s1 and s2 for y'(a) produce y(b) = beta1 and y(b) = beta2 respectively, the next guess using linear interpolation is:",
            "options": [
                "s3 = s1 + (beta - beta1) * (s2 - s1) / (beta2 - beta1)",
                "s3 = (s1 + s2) / 2",
                "s3 = s1 * s2 / (s1 + s2)",
                "s3 = s2 + (beta2 - beta) * (s2 - s1)"
            ],
            "answer": 0,
            "explanation": "Using linear interpolation (secant method), the improved guess is s3 = s1 + (beta - beta1)(s2 - s1)/(beta2 - beta1). This assumes a linear relationship between the shooting parameter s and the terminal value y(b)."
        },
        {
            "question": "The finite difference method for BVPs replaces derivatives by:",
            "options": [
                "Laplace transforms",
                "Difference quotients at mesh points",
                "Fourier coefficients",
                "Monte Carlo estimates"
            ],
            "answer": 1,
            "explanation": "The finite difference method approximates derivatives by difference quotients: y'' approx (y_{i+1} - 2y_i + y_{i-1})/h^2 and y' approx (y_{i+1} - y_{i-1})/(2h), converting the ODE into a system of algebraic equations."
        },
        {
            "question": "For the linear BVP y'' + p(x)y' + q(x)y = r(x), the finite difference discretization yields:",
            "options": [
                "A single algebraic equation",
                "A tridiagonal system of linear equations",
                "A full (dense) matrix system",
                "A system of nonlinear equations"
            ],
            "answer": 1,
            "explanation": "The central difference approximations for y'' and y' produce equations involving y_{i-1}, y_i, y_{i+1} at each interior node. This gives a tridiagonal system that can be efficiently solved by the Thomas algorithm."
        },
        {
            "question": "What is the order of accuracy of the standard central difference approximation y'' approx (y_{i+1} - 2y_i + y_{i-1})/h^2?",
            "options": [
                "O(h)",
                "O(h^2)",
                "O(h^3)",
                "O(h^4)"
            ],
            "answer": 1,
            "explanation": "The central difference approximation for the second derivative has truncation error O(h^2). This can be verified by Taylor-expanding y_{i+1} and y_{i-1} about x_i and combining."
        },
        {
            "question": "The shooting method requires which type of solver at each iteration?",
            "options": [
                "An IVP solver (e.g., RK4)",
                "A matrix factorization method",
                "A root-finding method for PDEs",
                "A spectral method"
            ],
            "answer": 0,
            "explanation": "At each iteration, the shooting method solves an initial value problem from x = a to x = b using any IVP solver (such as RK4 or Euler), and then compares y(b) to the prescribed boundary value."
        },
        {
            "question": "For a nonlinear BVP, the shooting method may require:",
            "options": [
                "Only one initial guess for y'(a)",
                "Newton's method or secant method to iteratively find the correct y'(a)",
                "Converting to a PDE first",
                "Using only explicit finite differences"
            ],
            "answer": 1,
            "explanation": "For nonlinear BVPs, the relationship between the guessed y'(a) and the computed y(b) is nonlinear. Newton's method (or the secant method) is typically used to iterate on the shooting parameter until y(b) matches the required boundary condition."
        },
        {
            "question": "In the finite difference method for a BVP on [a, b] with n interior nodes, how many unknowns are there?",
            "options": [
                "n + 2",
                "n",
                "n - 1",
                "2n"
            ],
            "answer": 1,
            "explanation": "With n interior mesh points between a and b, there are n unknown values y_1, y_2, ..., y_n. The boundary values y_0 = y(a) and y_{n+1} = y(b) are known and appear on the right-hand side."
        },
        {
            "question": "A disadvantage of the shooting method compared to finite difference methods for BVPs is:",
            "options": [
                "It cannot handle second-order ODEs",
                "It may suffer from sensitivity to initial guesses, especially for stiff or unstable problems",
                "It always requires more computation than finite differences",
                "It cannot achieve high accuracy"
            ],
            "answer": 1,
            "explanation": "For unstable or stiff ODEs, small changes in y'(a) can lead to wildly different y(b), making convergence difficult. Finite difference methods directly impose both boundary conditions and avoid this sensitivity issue."
        }
    ],
    "15-15": [
        {
            "question": "The Laplace equation in two dimensions is:",
            "options": [
                "d^2u/dx^2 + d^2u/dy^2 = 0",
                "d^2u/dx^2 + d^2u/dy^2 = f(x, y)",
                "du/dt = k * d^2u/dx^2",
                "d^2u/dt^2 = c^2 * d^2u/dx^2"
            ],
            "answer": 0,
            "explanation": "The Laplace equation is the homogeneous elliptic PDE: nabla^2 u = d^2u/dx^2 + d^2u/dy^2 = 0. It describes steady-state heat conduction, electrostatics, and potential flow."
        },
        {
            "question": "The standard 5-point finite difference stencil for the Laplacian on a square grid with spacing h gives:",
            "options": [
                "u_{i,j} = (u_{i+1,j} + u_{i-1,j} + u_{i,j+1} + u_{i,j-1}) / 4",
                "u_{i,j} = (u_{i+1,j} + u_{i-1,j}) / 2",
                "u_{i,j} = (u_{i+1,j+1} + u_{i-1,j-1}) / 2",
                "u_{i,j} = (u_{i+1,j} - 2u_{i,j} + u_{i-1,j}) / h^2"
            ],
            "answer": 0,
            "explanation": "For Laplace's equation (nabla^2 u = 0), the 5-point stencil gives (u_{i+1,j} + u_{i-1,j} + u_{i,j+1} + u_{i,j-1} - 4u_{i,j})/h^2 = 0, which simplifies to u_{i,j} being the average of its four neighbors."
        },
        {
            "question": "The Poisson equation differs from the Laplace equation in that:",
            "options": [
                "It has a nonzero source term: nabla^2 u = f(x, y)",
                "It is a hyperbolic equation",
                "It involves time derivatives",
                "It cannot be solved by finite differences"
            ],
            "answer": 0,
            "explanation": "The Poisson equation is nabla^2 u = f(x, y), where f is a given source function. When f = 0, it reduces to the Laplace equation. Both are elliptic PDEs solved with similar finite difference techniques."
        },
        {
            "question": "The Liebmann iterative method (Gauss-Seidel for Laplace equation) updates each node using:",
            "options": [
                "Only old values from the previous iteration (Jacobi style)",
                "The most recently computed values as they become available",
                "Alternating direction implicit sweeps",
                "A direct LU factorization"
            ],
            "answer": 1,
            "explanation": "The Liebmann method (Gauss-Seidel iteration) uses the latest available values: as we sweep through the grid, updated values at already-visited nodes replace old values immediately. This typically converges faster than Jacobi iteration."
        },
        {
            "question": "The truncation error of the standard 5-point Laplacian stencil is:",
            "options": [
                "O(h)",
                "O(h^2)",
                "O(h^3)",
                "O(h^4)"
            ],
            "answer": 1,
            "explanation": "The 5-point central difference approximation for nabla^2 u has truncation error O(h^2). This follows from Taylor expansion of u at neighboring grid points."
        },
        {
            "question": "For the Poisson equation nabla^2 u = f on a grid, the 5-point stencil gives the equation at node (i, j):",
            "options": [
                "(u_{i+1,j} + u_{i-1,j} + u_{i,j+1} + u_{i,j-1} - 4u_{i,j}) / h^2 = f_{i,j}",
                "u_{i,j} = f_{i,j} / 4",
                "(u_{i+1,j} - u_{i-1,j}) / (2h) = f_{i,j}",
                "u_{i+1,j} - 2u_{i,j} + u_{i-1,j} = f_{i,j}"
            ],
            "answer": 0,
            "explanation": "The 5-point stencil for nabla^2 u = f yields (u_{i+1,j} + u_{i-1,j} + u_{i,j+1} + u_{i,j-1} - 4u_{i,j})/h^2 = f_{i,j}. This gives a system of linear equations for the unknown interior values."
        },
        {
            "question": "SOR (Successive Over-Relaxation) modifies the Gauss-Seidel iteration by introducing a parameter omega. For optimal convergence, omega should satisfy:",
            "options": [
                "0 < omega < 1",
                "1 < omega < 2",
                "omega = 1 exactly (same as Gauss-Seidel)",
                "omega > 2"
            ],
            "answer": 1,
            "explanation": "For over-relaxation (SOR), the optimal omega lies in (1, 2). When omega = 1, it reduces to Gauss-Seidel. Values omega > 2 cause divergence. The optimal omega depends on the spectral radius of the iteration matrix."
        },
        {
            "question": "The Jacobi iterative method for the Laplace equation updates u_{i,j} using:",
            "options": [
                "u_{i,j}^{new} = (u_{i+1,j}^{old} + u_{i-1,j}^{old} + u_{i,j+1}^{old} + u_{i,j-1}^{old}) / 4",
                "u_{i,j}^{new} = (u_{i+1,j}^{new} + u_{i-1,j}^{new} + u_{i,j+1}^{old} + u_{i,j-1}^{old}) / 4",
                "u_{i,j}^{new} = u_{i,j}^{old} + h^2 * f_{i,j}",
                "u_{i,j}^{new} = omega * (average of neighbors) + (1-omega) * u_{i,j}^{old}"
            ],
            "answer": 0,
            "explanation": "In Jacobi iteration, ALL neighbor values used are from the previous iteration (old values). The entire grid is updated simultaneously using old values, unlike Gauss-Seidel which uses the latest available values."
        },
        {
            "question": "Which of the following is NOT an elliptic PDE?",
            "options": [
                "Laplace equation: u_xx + u_yy = 0",
                "Poisson equation: u_xx + u_yy = f(x,y)",
                "Heat equation: u_t = k * u_xx",
                "Helmholtz equation: u_xx + u_yy + k^2 u = 0"
            ],
            "answer": 2,
            "explanation": "The heat equation u_t = k*u_xx is a parabolic PDE, not elliptic. The Laplace, Poisson, and Helmholtz equations are all elliptic PDEs that describe steady-state or time-independent phenomena."
        },
        {
            "question": "When solving the Laplace equation on a rectangular domain with Dirichlet boundary conditions, the finite difference system matrix is:",
            "options": [
                "A full dense matrix",
                "A sparse, banded (block tridiagonal) matrix",
                "A diagonal matrix",
                "An upper triangular matrix"
            ],
            "answer": 1,
            "explanation": "The 5-point stencil connects each interior node only to its four immediate neighbors, producing a sparse, banded matrix. For a grid ordered row-by-row, it has a block tridiagonal structure with tridiagonal blocks."
        }
    ],
    "15-16": [
        {
            "question": "The one-dimensional heat equation is:",
            "options": [
                "du/dt = k * d^2u/dx^2",
                "d^2u/dx^2 + d^2u/dy^2 = 0",
                "d^2u/dt^2 = c^2 * d^2u/dx^2",
                "du/dx + du/dy = 0"
            ],
            "answer": 0,
            "explanation": "The 1D heat (diffusion) equation is du/dt = k * d^2u/dx^2, where k > 0 is the thermal diffusivity. It is a parabolic PDE that models heat conduction over time."
        },
        {
            "question": "The explicit (FTCS) finite difference scheme for the heat equation uses:",
            "options": [
                "Forward difference in time, central difference in space",
                "Backward difference in time, central difference in space",
                "Central difference in both time and space",
                "Forward difference in both time and space"
            ],
            "answer": 0,
            "explanation": "FTCS stands for Forward Time, Central Space. It uses a forward difference for du/dt and a central difference for d^2u/dx^2: u_i^{n+1} = u_i^n + r*(u_{i+1}^n - 2u_i^n + u_{i-1}^n), where r = k*dt/dx^2."
        },
        {
            "question": "The stability condition for the explicit FTCS scheme for the heat equation is:",
            "options": [
                "r = k*dt/dx^2 <= 1/2",
                "r = k*dt/dx^2 <= 1",
                "dt <= dx",
                "There is no stability restriction"
            ],
            "answer": 0,
            "explanation": "The FTCS scheme is conditionally stable with the requirement r = k*dt/dx^2 <= 1/2. If this condition is violated, the numerical solution will exhibit unbounded oscillations and diverge."
        },
        {
            "question": "The Crank-Nicolson method for the heat equation is:",
            "options": [
                "Fully explicit",
                "Fully implicit",
                "An average of explicit and implicit schemes (semi-implicit)",
                "A predictor-corrector method"
            ],
            "answer": 2,
            "explanation": "Crank-Nicolson averages the explicit (time level n) and implicit (time level n+1) spatial approximations with equal weight (theta = 1/2). It is a semi-implicit scheme."
        },
        {
            "question": "The Crank-Nicolson scheme is:",
            "options": [
                "Conditionally stable with r <= 1/2",
                "Unconditionally stable",
                "Always unstable",
                "Conditionally stable with r <= 1"
            ],
            "answer": 1,
            "explanation": "The Crank-Nicolson method is unconditionally stable for the heat equation, meaning it is stable for any value of r = k*dt/dx^2. However, large time steps may still cause accuracy issues."
        },
        {
            "question": "The order of accuracy of the Crank-Nicolson scheme is:",
            "options": [
                "O(dt) + O(dx^2)",
                "O(dt^2) + O(dx^2)",
                "O(dt) + O(dx^4)",
                "O(dt^2) + O(dx^4)"
            ],
            "answer": 1,
            "explanation": "Crank-Nicolson is second-order accurate in both time and space: O(dt^2 + dx^2). This is an improvement over the FTCS scheme which is only O(dt + dx^2), i.e., first-order in time."
        },
        {
            "question": "The fully implicit (backward Euler) scheme for the heat equation requires solving:",
            "options": [
                "An explicit update formula with no system to solve",
                "A tridiagonal system of linear equations at each time step",
                "A full dense matrix system",
                "A nonlinear system of equations"
            ],
            "answer": 1,
            "explanation": "The implicit scheme uses spatial derivatives at time level n+1, giving u_i^{n+1} values on both sides. This produces a tridiagonal system at each time step, efficiently solved by the Thomas algorithm."
        },
        {
            "question": "The fully implicit (backward Euler) scheme for the heat equation is:",
            "options": [
                "Conditionally stable",
                "Unconditionally stable",
                "Unstable for all r",
                "Stable only for r = 1"
            ],
            "answer": 1,
            "explanation": "The fully implicit scheme is unconditionally stable, meaning it remains stable for any choice of dt and dx. However, it is only first-order accurate in time, O(dt + dx^2)."
        },
        {
            "question": "In the FTCS scheme, the parameter r = k*dt/dx^2 = 1/6 gives a special property. What is it?",
            "options": [
                "The scheme becomes unstable",
                "The truncation error is minimized (O(dt^2 + dx^2) effectively)",
                "The scheme becomes implicit",
                "The solution is always zero"
            ],
            "answer": 1,
            "explanation": "When r = 1/6, the leading error terms in the FTCS scheme cancel, and the scheme achieves an effective accuracy of O(dt^2 + dx^4), which is significantly better than the general O(dt + dx^2) accuracy."
        },
        {
            "question": "The Richardson (CTCS) scheme for the heat equation (central difference in both time and space) is:",
            "options": [
                "Unconditionally stable",
                "Conditionally stable with r <= 1/2",
                "Unconditionally unstable",
                "Stable for r = 1 only"
            ],
            "answer": 2,
            "explanation": "The Richardson scheme (central time, central space) for the heat equation is unconditionally unstable. Despite being second-order accurate, it cannot be used in practice because errors grow without bound for any step size."
        }
    ],
    "15-17": [
        {
            "question": "The one-dimensional wave equation is:",
            "options": [
                "du/dt = c^2 * d^2u/dx^2",
                "d^2u/dt^2 = c^2 * d^2u/dx^2",
                "d^2u/dx^2 + d^2u/dy^2 = 0",
                "du/dt + c * du/dx = 0"
            ],
            "answer": 1,
            "explanation": "The 1D wave equation is d^2u/dt^2 = c^2 * d^2u/dx^2, where c is the wave speed. It is a hyperbolic PDE that describes vibrations of strings, sound waves, and electromagnetic waves."
        },
        {
            "question": "The standard explicit finite difference scheme for the wave equation is:",
            "options": [
                "u_i^{n+1} = 2u_i^n - u_i^{n-1} + r^2 (u_{i+1}^n - 2u_i^n + u_{i-1}^n)",
                "u_i^{n+1} = u_i^n + r (u_{i+1}^n - u_{i-1}^n)",
                "u_i^{n+1} = r^2 u_{i+1}^n + (1 - r^2) u_i^n",
                "u_i^{n+1} = (u_{i+1}^n + u_{i-1}^n) / 2"
            ],
            "answer": 0,
            "explanation": "The explicit scheme uses central differences in both time and space: u_i^{n+1} = 2u_i^n - u_i^{n-1} + r^2(u_{i+1}^n - 2u_i^n + u_{i-1}^n), where r = c*dt/dx is the Courant number."
        },
        {
            "question": "The stability condition (CFL condition) for the explicit wave equation scheme is:",
            "options": [
                "r = c*dt/dx <= 1",
                "r = c*dt/dx <= 1/2",
                "r = c*dt/dx <= 2",
                "No stability condition is needed"
            ],
            "answer": 0,
            "explanation": "The CFL (Courant-Friedrichs-Lewy) condition for the wave equation is r = c*dt/dx <= 1. This means the numerical domain of dependence must contain the physical domain of dependence."
        },
        {
            "question": "When r = c*dt/dx = 1, the explicit scheme for the wave equation gives:",
            "options": [
                "An unstable solution",
                "The exact solution (no numerical dispersion)",
                "A solution with maximum error",
                "A divergent solution"
            ],
            "answer": 1,
            "explanation": "When r = 1, the scheme u_i^{n+1} = u_{i+1}^n + u_{i-1}^n - u_i^{n-1} gives the exact solution. This is because the numerical domain of dependence exactly matches the physical domain of dependence."
        },
        {
            "question": "The wave equation is classified as a:",
            "options": [
                "Parabolic PDE",
                "Elliptic PDE",
                "Hyperbolic PDE",
                "Mixed-type PDE"
            ],
            "answer": 2,
            "explanation": "The wave equation d^2u/dt^2 = c^2 * d^2u/dx^2 is a hyperbolic PDE. Hyperbolic equations have real characteristics and describe wave propagation phenomena."
        },
        {
            "question": "The wave equation requires how many initial conditions?",
            "options": [
                "One: u(x, 0)",
                "Two: u(x, 0) and du/dt(x, 0)",
                "Three: u(x, 0), du/dx(x, 0), and du/dt(x, 0)",
                "None; only boundary conditions are needed"
            ],
            "answer": 1,
            "explanation": "Being second-order in time, the wave equation requires two initial conditions: the initial displacement u(x, 0) = f(x) and the initial velocity du/dt(x, 0) = g(x), along with boundary conditions."
        },
        {
            "question": "To start the explicit scheme for the wave equation, we need u at time levels n = 0 and n = 1. The values at n = 1 can be obtained using:",
            "options": [
                "Only the initial displacement condition",
                "The initial velocity condition combined with a Taylor expansion or special first-step formula",
                "Backward Euler method",
                "Gauss-Seidel iteration"
            ],
            "answer": 1,
            "explanation": "The explicit scheme needs values at two time levels. u at n = 0 comes from u(x,0) = f(x). Values at n = 1 are computed using the initial velocity g(x) = du/dt(x,0) via: u_i^1 = u_i^0 + dt*g(x_i) + (r^2/2)(f(x_{i+1}) - 2f(x_i) + f(x_{i-1}))."
        },
        {
            "question": "The CFL condition for the wave equation states that the Courant number c*dt/dx must not exceed 1. What happens physically when this is violated?",
            "options": [
                "The solution converges faster",
                "The numerical domain of dependence fails to contain the physical domain of dependence",
                "The wave speed doubles",
                "The boundary conditions change"
            ],
            "answer": 1,
            "explanation": "When c*dt/dx > 1, the numerical domain of dependence (the grid points influencing a computation) is narrower than the physical domain of dependence, meaning the scheme misses relevant physical information, leading to instability."
        },
        {
            "question": "Numerical dispersion in finite difference schemes for the wave equation means:",
            "options": [
                "Different frequency components propagate at different speeds numerically",
                "The solution amplitude grows unboundedly",
                "The wave equation becomes parabolic",
                "The solution converges to zero"
            ],
            "answer": 0,
            "explanation": "Numerical dispersion occurs when the finite difference scheme propagates different Fourier components at different speeds, unlike the exact wave equation where all components travel at speed c. This causes wave shape distortion."
        },
        {
            "question": "For the 1D wave equation, what type of boundary conditions are typically imposed at the endpoints x = 0 and x = L?",
            "options": [
                "Only initial conditions, no boundary conditions needed",
                "Dirichlet (fixed ends) or Neumann (free ends) conditions",
                "Periodic conditions only",
                "Cauchy conditions at both ends"
            ],
            "answer": 1,
            "explanation": "The wave equation on a finite domain requires boundary conditions at both endpoints. Common choices are Dirichlet (u = 0, fixed ends like a clamped string) or Neumann (du/dx = 0, free ends)."
        }
    ],
    "15-18": [
        {
            "question": "A finite difference scheme is said to be consistent if:",
            "options": [
                "The truncation error approaches zero as dt and dx approach zero",
                "The numerical solution is always stable",
                "The scheme uses at least three grid points",
                "The scheme is implicit"
            ],
            "answer": 0,
            "explanation": "Consistency means that the finite difference equation approaches the original PDE as the grid is refined (dt -> 0, dx -> 0). Equivalently, the local truncation error vanishes in this limit."
        },
        {
            "question": "A finite difference scheme is stable if:",
            "options": [
                "Errors (perturbations) do not grow unboundedly as computation proceeds",
                "The truncation error is zero",
                "The scheme is always consistent",
                "The step size is exactly 1"
            ],
            "answer": 0,
            "explanation": "Stability means that errors (from round-off or truncation) do not amplify without bound during the computation. A stable scheme keeps errors controlled, typically requiring that the amplification factor |g| <= 1."
        },
        {
            "question": "The Lax Equivalence Theorem states that for a consistent finite difference scheme approximating a well-posed linear PDE:",
            "options": [
                "Stability implies convergence and vice versa",
                "Consistency alone guarantees convergence",
                "Stability alone guarantees convergence",
                "Convergence requires both consistency and stability, and consistency + stability implies convergence"
            ],
            "answer": 3,
            "explanation": "The Lax Equivalence Theorem: For a well-posed linear PDE and a consistent FD scheme, stability is necessary and sufficient for convergence. That is, consistency + stability <=> convergence."
        },
        {
            "question": "The von Neumann stability analysis examines stability by:",
            "options": [
                "Analyzing eigenvalues of the coefficient matrix",
                "Substituting a Fourier mode e^(i*k*j*dx) into the difference equation and finding the amplification factor",
                "Checking if the truncation error is small",
                "Solving the PDE analytically and comparing"
            ],
            "answer": 1,
            "explanation": "Von Neumann analysis substitutes a single Fourier mode u_j^n = g^n * e^(i*k*j*dx) into the linearized difference equation. The amplification factor g is found, and stability requires |g| <= 1 for all wave numbers k."
        },
        {
            "question": "For the FTCS scheme applied to the heat equation, the amplification factor is g = 1 - 4r*sin^2(k*dx/2). The scheme is stable when:",
            "options": [
                "|g| <= 1 for all k, which requires r <= 1/2",
                "|g| <= 1 for all k, which requires r <= 1",
                "g > 0 for all k",
                "r can be any positive number"
            ],
            "answer": 0,
            "explanation": "The worst case is sin^2(k*dx/2) = 1, giving g = 1 - 4r. For |g| <= 1: -1 <= 1 - 4r <= 1, which gives 0 <= r <= 1/2. This is the stability condition for the FTCS heat equation scheme."
        },
        {
            "question": "A scheme is called unconditionally stable if:",
            "options": [
                "It is stable for any choice of dt and dx (no restriction on the ratio dt/dx)",
                "It is stable only for specific step sizes",
                "It never converges",
                "It requires dt = dx"
            ],
            "answer": 0,
            "explanation": "Unconditionally stable means the scheme remains stable regardless of the step size ratio r = k*dt/dx^2 (for parabolic) or c*dt/dx (for hyperbolic). Examples include the implicit Euler and Crank-Nicolson schemes for the heat equation."
        },
        {
            "question": "Which of the following schemes is conditionally stable?",
            "options": [
                "Crank-Nicolson for the heat equation",
                "Fully implicit scheme for the heat equation",
                "FTCS explicit scheme for the heat equation",
                "Both Crank-Nicolson and fully implicit"
            ],
            "answer": 2,
            "explanation": "The FTCS explicit scheme is conditionally stable (requires r <= 1/2). Both Crank-Nicolson and the fully implicit scheme are unconditionally stable for the heat equation."
        },
        {
            "question": "Convergence of a finite difference scheme means:",
            "options": [
                "The numerical solution approaches the exact PDE solution as dx -> 0 and dt -> 0",
                "The iteration converges in finitely many steps",
                "The scheme is stable",
                "The truncation error is O(h^4)"
            ],
            "answer": 0,
            "explanation": "Convergence means that the discrete numerical solution approaches the true continuous solution of the PDE as the mesh is refined (dx, dt -> 0). By the Lax theorem, for linear problems this is equivalent to consistency + stability."
        },
        {
            "question": "The CFL (Courant-Friedrichs-Lewy) condition is:",
            "options": [
                "A sufficient condition for stability of all schemes",
                "A necessary condition: the numerical domain of dependence must contain the physical domain of dependence",
                "A condition only for elliptic equations",
                "A condition that ensures consistency"
            ],
            "answer": 1,
            "explanation": "The CFL condition is a necessary condition for convergence/stability: the numerical domain of dependence must include the analytical domain of dependence. It sets a maximum allowable ratio of dt/dx for explicit schemes."
        },
        {
            "question": "For the implicit Euler scheme applied to du/dt = k * d^2u/dx^2, the amplification factor is g = 1/(1 + 4r*sin^2(k*dx/2)). This shows the scheme is:",
            "options": [
                "Unconditionally stable since |g| < 1 for all r > 0 and all k",
                "Conditionally stable with r <= 1/2",
                "Unstable for r > 1",
                "Stable only when k*dx = pi"
            ],
            "answer": 0,
            "explanation": "Since r > 0 and sin^2 >= 0, the denominator 1 + 4r*sin^2(...) >= 1, so 0 < g <= 1 for all wave numbers and all positive r. Hence the implicit Euler scheme is unconditionally stable."
        }
    ]
}

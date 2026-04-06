UNIT_7_8_QUESTIONS = {
    "15-28": [
        {
            "question": "The Z-transform of a discrete sequence x[n] is defined as X(z) = sum_{n=-inf}^{inf} x[n] * z^(-n). What is the Z-transform of the unit impulse delta[n]?",
            "options": ["1", "z", "z^(-1)", "0"],
            "answer": 0,
            "explanation": "For delta[n], x[n] = 1 only when n = 0 and 0 otherwise. So X(z) = sum x[n]*z^(-n) = 1*z^0 = 1."
        },
        {
            "question": "What is the Z-transform of the unit step sequence u[n]?",
            "options": ["z/(z - 1)", "1/(z - 1)", "z/(z + 1)", "1/(1 - z)"],
            "answer": 0,
            "explanation": "Z{u[n]} = sum_{n=0}^{inf} z^(-n) = sum_{n=0}^{inf} (1/z)^n = 1/(1 - z^(-1)) = z/(z - 1) for |z| > 1."
        },
        {
            "question": "The region of convergence (ROC) of the Z-transform of a right-sided sequence is:",
            "options": ["The interior of a circle in the z-plane", "The exterior of a circle in the z-plane", "An annular region in the z-plane", "The entire z-plane"],
            "answer": 1,
            "explanation": "For a right-sided (causal) sequence, the ROC is the exterior of a circle |z| > R, where R is the magnitude of the outermost pole."
        },
        {
            "question": "If X(z) = Z{x[n]}, then by the time-shifting property, Z{x[n - k]} for k > 0 equals:",
            "options": ["z^k * X(z)", "z^(-k) * X(z)", "X(z - k)", "X(z/k)"],
            "answer": 1,
            "explanation": "The time-delay (right-shift) property of the Z-transform states Z{x[n - k]} = z^(-k) * X(z). Each unit delay multiplies by z^(-1)."
        },
        {
            "question": "The Z-transform of a^n * u[n] is:",
            "options": ["z/(z - a)", "a/(z - a)", "z/(z + a)", "1/(z - a)"],
            "answer": 0,
            "explanation": "Z{a^n * u[n]} = sum_{n=0}^{inf} a^n * z^(-n) = sum_{n=0}^{inf} (a/z)^n = 1/(1 - a*z^(-1)) = z/(z - a) for |z| > |a|."
        },
        {
            "question": "If Z{x[n]} = X(z), then the scaling property states that Z{a^n * x[n]} equals:",
            "options": ["X(z/a)", "X(z - a)", "a * X(z)", "X(az)"],
            "answer": 0,
            "explanation": "Z{a^n * x[n]} = sum x[n] * a^n * z^(-n) = sum x[n] * (z/a)^(-n) = X(z/a). This is the scaling (or multiplication by exponential) property."
        },
        {
            "question": "The initial value theorem for Z-transforms states that x[0] equals:",
            "options": ["lim_{z->0} X(z)", "lim_{z->inf} X(z)", "lim_{z->1} (z - 1)*X(z)", "lim_{z->inf} z*X(z)"],
            "answer": 1,
            "explanation": "The initial value theorem states x[0] = lim_{z->inf} X(z). As z -> inf, all terms with z^(-n) for n >= 1 vanish, leaving x[0]."
        },
        {
            "question": "The final value theorem for Z-transforms states that lim_{n->inf} x[n] equals:",
            "options": ["lim_{z->inf} X(z)", "lim_{z->0} X(z)", "lim_{z->1} (z - 1)*X(z)", "lim_{z->1} X(z)"],
            "answer": 2,
            "explanation": "The final value theorem states lim_{n->inf} x[n] = lim_{z->1} (z - 1)*X(z), provided all poles of (z - 1)*X(z) lie inside the unit circle."
        },
        {
            "question": "If Z{x[n]} = X(z), then the differentiation in z-domain property gives Z{n * x[n]} as:",
            "options": ["-z * dX(z)/dz", "z * dX(z)/dz", "dX(z)/dz", "-dX(z)/dz"],
            "answer": 0,
            "explanation": "The multiplication by n property: Z{n * x[n]} = -z * dX(z)/dz. This is derived by differentiating X(z) = sum x[n]*z^(-n) with respect to z and multiplying by -z."
        },
        {
            "question": "If X(z) = z/((z - 1)(z - 2)), what are the poles and what is the ROC for a causal sequence?",
            "options": ["Poles at z = 1 and z = 2; ROC: |z| > 2", "Poles at z = 1 and z = 2; ROC: |z| > 1", "Poles at z = -1 and z = -2; ROC: |z| > 2", "Poles at z = 1 and z = 2; ROC: 1 < |z| < 2"],
            "answer": 0,
            "explanation": "The poles are at z = 1 and z = 2 (values where the denominator is zero). For a causal (right-sided) sequence, the ROC is outside the circle containing the outermost pole: |z| > 2."
        }
    ],
    "15-29": [
        {
            "question": "Which of the following is NOT a standard method for computing the inverse Z-transform?",
            "options": ["Partial fraction expansion", "Power series expansion", "Residue method (contour integration)", "Fourier series method"],
            "answer": 3,
            "explanation": "The three standard methods for inverse Z-transform are partial fraction expansion, power series (long division), and the residue method using contour integration. Fourier series is not a standard inverse Z-transform technique."
        },
        {
            "question": "Using partial fractions, if X(z)/z = A/(z - a) + B/(z - b), the inverse Z-transform x[n] for a causal sequence is:",
            "options": ["A*a^n + B*b^n for n >= 0", "A*a^(n-1) + B*b^(n-1) for n >= 0", "(A + B)*a^n*b^n for n >= 0", "A*a^n - B*b^n for n >= 0"],
            "answer": 0,
            "explanation": "When X(z)/z has partial fractions A/(z - a) + B/(z - b), then X(z) = Az/(z - a) + Bz/(z - b). Since Z^{-1}{z/(z - a)} = a^n * u[n], the causal inverse is x[n] = (A*a^n + B*b^n)*u[n]."
        },
        {
            "question": "Find the inverse Z-transform of X(z) = z/(z - 3) for |z| > 3.",
            "options": ["3^n * u[n]", "3^(n-1) * u[n]", "(-3)^n * u[n]", "3^n * u[-n-1]"],
            "answer": 0,
            "explanation": "Z^{-1}{z/(z - a)} = a^n * u[n] when the ROC is |z| > |a|. Here a = 3, so x[n] = 3^n * u[n]."
        },
        {
            "question": "The inverse Z-transform using the residue method is given by x[n] = sum of residues of X(z)*z^(n-1) at:",
            "options": ["All zeros of X(z)", "All poles of X(z)*z^(n-1) inside the contour", "All poles of X(z) outside the unit circle", "All singularities on the unit circle"],
            "answer": 1,
            "explanation": "By the residue theorem, x[n] = (1/2*pi*i) * contour_integral(X(z)*z^(n-1) dz) = sum of residues of X(z)*z^(n-1) at all poles inside the chosen contour of integration."
        },
        {
            "question": "If X(z) = z/((z - 1)(z - 2)), find x[n] for n >= 0 using partial fractions.",
            "options": ["(-1 + 2^n) * u[n]", "(1 - 2^n) * u[n]", "(2^n - 1) * u[n]", "(-2^n + 1) * u[n]"],
            "answer": 0,
            "explanation": "X(z)/z = 1/((z-1)(z-2)) = A/(z-1) + B/(z-2). A = 1/(1-2) = -1, B = 1/(2-1) = 1. So X(z) = -z/(z-1) + z/(z-2), giving x[n] = (-1 + 2^n)*u[n]."
        },
        {
            "question": "Using the power series method, the inverse Z-transform is found by expanding X(z) as:",
            "options": ["A Taylor series in z", "A Laurent series in powers of z^(-1)", "A Fourier series", "A Maclaurin series in z^2"],
            "answer": 1,
            "explanation": "The power series (long division) method expands X(z) as sum x[n]*z^(-n), i.e., a Laurent series in z^(-1). The coefficient of z^(-n) directly gives x[n]."
        },
        {
            "question": "If X(z) has a pole of order 2 at z = a, the residue of X(z)*z^(n-1) at z = a is found by:",
            "options": ["lim_{z->a} (z - a) * X(z) * z^(n-1)", "lim_{z->a} d/dz [(z - a)^2 * X(z) * z^(n-1)]", "(1/1!) * lim_{z->a} d/dz [(z - a)^2 * X(z) * z^(n-1)]", "lim_{z->a} (z - a)^2 * X(z) * z^(n-1)"],
            "answer": 2,
            "explanation": "For a pole of order m at z = a, the residue is (1/(m-1)!) * lim_{z->a} d^(m-1)/dz^(m-1) [(z-a)^m * f(z)]. For m = 2: (1/1!) * lim_{z->a} d/dz [(z-a)^2 * X(z)*z^(n-1)]."
        },
        {
            "question": "The inverse Z-transform of X(z) = z/(z - 1)^2 for a causal sequence is:",
            "options": ["n * u[n]", "(n + 1) * u[n]", "n * u[n-1]", "u[n]"],
            "answer": 0,
            "explanation": "Using the property Z{n*a^n*u[n]} = az/(z-a)^2, with a = 1 we get Z{n*u[n]} = z/(z-1)^2. Therefore x[n] = n*u[n]."
        },
        {
            "question": "Find the inverse Z-transform of X(z) = z^2/((z - 1)(z - 0.5)) for |z| > 1.",
            "options": ["(2 - 0.5^n) * u[n]", "(2*1^n - 0.5^n) * u[n]", "(2 - (0.5)^n) * u[n]", "(1 + 0.5^n) * u[n]"],
            "answer": 2,
            "explanation": "X(z)/z = z/((z-1)(z-0.5)). Partial fractions: A/(z-1) + B/(z-0.5). A = 1/(1-0.5) = 2, B = 0.5/(0.5-1) = -1. So X(z) = 2z/(z-1) - z/(z-0.5), giving x[n] = (2 - 0.5^n)*u[n]."
        },
        {
            "question": "For the Z-transform X(z) = log(1/(1 - a*z^(-1))), the inverse Z-transform x[n] for n >= 1 is:",
            "options": ["a^n / n", "(-1)^(n+1) * a^n / n", "a^n", "n * a^n"],
            "answer": 0,
            "explanation": "log(1/(1 - a*z^(-1))) = sum_{n=1}^{inf} (a*z^(-1))^n / n = sum_{n=1}^{inf} (a^n/n)*z^(-n). So x[n] = a^n/n for n >= 1 and x[0] = 0."
        }
    ],
    "15-30": [
        {
            "question": "To solve a linear difference equation using the Z-transform, the first step is to:",
            "options": ["Take the Laplace transform of both sides", "Take the Z-transform of both sides of the equation", "Find the roots of the characteristic equation directly", "Convert to a differential equation"],
            "answer": 1,
            "explanation": "The Z-transform method converts the difference equation into an algebraic equation in z by taking the Z-transform of both sides, using the shifting property."
        },
        {
            "question": "If the difference equation is y[n+1] - 3*y[n] = 0 with y[0] = 2, what is Y(z)?",
            "options": ["2z/(z - 3)", "2/(z - 3)", "z/(z - 3)", "2z/(z + 3)"],
            "answer": 0,
            "explanation": "Taking Z-transform: z*Y(z) - z*y[0] - 3*Y(z) = 0. So Y(z)*(z - 3) = 2z, giving Y(z) = 2z/(z - 3)."
        },
        {
            "question": "Solve y[n+1] - 3*y[n] = 0 with y[0] = 2.",
            "options": ["y[n] = 2 * 3^n", "y[n] = 3 * 2^n", "y[n] = 2 * (-3)^n", "y[n] = 3^(n+1)"],
            "answer": 0,
            "explanation": "Y(z) = 2z/(z - 3). Inverse Z-transform gives y[n] = 2 * 3^n for n >= 0."
        },
        {
            "question": "For the equation y[n+2] - 5*y[n+1] + 6*y[n] = 0, the characteristic roots are:",
            "options": ["2 and 3", "1 and 6", "-2 and -3", "2 and -3"],
            "answer": 0,
            "explanation": "The characteristic equation is r^2 - 5r + 6 = 0, which factors as (r - 2)(r - 3) = 0. The roots are r = 2 and r = 3."
        },
        {
            "question": "Solve y[n+2] - 5*y[n+1] + 6*y[n] = 0 with y[0] = 1, y[1] = 0.",
            "options": ["3*2^n - 2*3^n", "2*3^n - 3*2^n", "-2^n + 3^n", "3^n - 2^(n+1)"],
            "answer": 0,
            "explanation": "Taking Z-transform: z^2*Y - z^2*1 - z*0 - 5(z*Y - z*1) + 6Y = 0. Y(z)(z^2 - 5z + 6) = z^2 - 5z. Y(z) = z(z-5)/((z-2)(z-3)). Partial fractions of Y/z: A/(z-2) + B/(z-3) gives A = 3, B = -2. So y[n] = 3*2^n - 2*3^n."
        },
        {
            "question": "To solve y[n+2] - 4*y[n] = 4^n with y[0] = 0, y[1] = 0, after taking Z-transform the right side Z{4^n * u[n]} equals:",
            "options": ["z/(z - 4)", "4/(z - 4)", "1/(z - 4)", "z/(z + 4)"],
            "answer": 0,
            "explanation": "Z{4^n * u[n]} = z/(z - 4) for |z| > 4. This is the standard Z-transform of a^n * u[n] with a = 4."
        },
        {
            "question": "For the difference equation y[n] - 5*y[n-1] + 6*y[n-2] = delta[n] with zero initial conditions, what is Y(z)?",
            "options": ["1/(z^2 - 5z + 6)", "z^2/(z^2 - 5z + 6)", "1/((z - 2)(z - 3))", "z/((z - 2)(z - 3))"],
            "answer": 2,
            "explanation": "Taking Z-transform with zero ICs: Y(z) - 5*z^(-1)*Y(z) + 6*z^(-2)*Y(z) = 1. Y(z)*(1 - 5z^(-1) + 6z^(-2)) = 1. Multiply by z^2: Y(z)*(z^2 - 5z + 6)/z^2 = 1. So Y(z) = z^2/((z-2)(z-3)). Simplifying: 1/((z-2)(z-3)) * z^2/1... More directly: Y(z)(1 - 5z^{-1} + 6z^{-2}) = 1, so Y(z) = z^2/(z^2 - 5z + 6) = z^2/((z-2)(z-3))."
        },
        {
            "question": "In the Z-transform method for difference equations, the shifting property Z{y[n+1]} equals:",
            "options": ["z*Y(z) - z*y[0]", "z*Y(z)", "z^(-1)*Y(z)", "z*Y(z) + z*y[0]"],
            "answer": 0,
            "explanation": "The advance-shift property gives Z{y[n+1]} = z*Y(z) - z*y[0]. The term -z*y[0] accounts for the initial condition."
        },
        {
            "question": "Solve y[n] - 2*y[n-1] = 3^n with y[-1] = 0 (causal system).",
            "options": ["3^(n+1) - 2^(n+1) for n >= 0", "3^n - 2^n for n >= 0", "(3^(n+1) - 2^(n+1)) for n >= 0", "3*3^n - 2*2^n for n >= 0"],
            "answer": 0,
            "explanation": "Z-transform gives Y(z)(1 - 2z^{-1}) = z/(z-3). So Y(z) = z^2/((z-3)(z-2)). Partial fractions of Y/z: Y(z)/z = z/((z-3)(z-2)) = 3/(z-3) - 2/(z-2). Y(z) = 3z/(z-3) - 2z/(z-2). So y[n] = 3*3^n - 2*2^n = 3^{n+1} - 2^{n+1}."
        },
        {
            "question": "The convolution theorem for Z-transforms states that Z{x[n] * h[n]} (where * denotes convolution) equals:",
            "options": ["X(z) + H(z)", "X(z) * H(z) (product)", "X(z) / H(z)", "X(z) convolved with H(z)"],
            "answer": 1,
            "explanation": "The convolution theorem states that the Z-transform of the convolution of two sequences equals the product of their individual Z-transforms: Z{x[n] * h[n]} = X(z) * H(z)."
        }
    ],
    "15-31": [
        {
            "question": "The transfer function H(z) of a discrete-time linear time-invariant (LTI) system is defined as:",
            "options": ["H(z) = X(z)/Y(z)", "H(z) = Y(z)/X(z)", "H(z) = Y(z) + X(z)", "H(z) = Y(z) - X(z)"],
            "answer": 1,
            "explanation": "The transfer function of a discrete LTI system is H(z) = Y(z)/X(z), i.e., the ratio of the Z-transform of the output to the Z-transform of the input (with zero initial conditions)."
        },
        {
            "question": "A discrete-time causal LTI system is BIBO stable if and only if:",
            "options": ["All poles of H(z) lie inside the unit circle |z| = 1", "All poles of H(z) lie outside the unit circle", "All zeros of H(z) lie inside the unit circle", "All poles lie on the unit circle"],
            "answer": 0,
            "explanation": "For a causal system, BIBO (Bounded-Input Bounded-Output) stability requires that all poles of the transfer function H(z) lie strictly inside the unit circle |z| < 1."
        },
        {
            "question": "A digital filter with transfer function H(z) = (z - 0.5)/(z - 0.8) is:",
            "options": ["Unstable", "Stable, since the pole at z = 0.8 is inside the unit circle", "Marginally stable", "Stable only for certain inputs"],
            "answer": 1,
            "explanation": "The pole is at z = 0.8. Since |0.8| < 1, the pole lies inside the unit circle, so the causal system is BIBO stable."
        },
        {
            "question": "An FIR (Finite Impulse Response) digital filter is always stable because:",
            "options": ["It has no feedback", "All its poles are at z = 0 (inside the unit circle)", "It has finite-length impulse response so the output is always bounded for bounded input", "All of the above are valid reasons"],
            "answer": 3,
            "explanation": "An FIR filter has all poles at the origin (z = 0), no feedback path, and a finite-duration impulse response. All these equivalent perspectives confirm that FIR filters are always BIBO stable."
        },
        {
            "question": "For the system y[n] = 0.5*y[n-1] + x[n], the impulse response h[n] is:",
            "options": ["(0.5)^n * u[n]", "0.5 * u[n]", "(-0.5)^n * u[n]", "(0.5)^n * u[n-1]"],
            "answer": 0,
            "explanation": "H(z) = 1/(1 - 0.5*z^{-1}) = z/(z - 0.5). The inverse Z-transform gives h[n] = (0.5)^n * u[n]."
        },
        {
            "question": "If a system has transfer function H(z) = z/(z - 1.2), is the causal system stable?",
            "options": ["Yes, because 1.2 > 0", "No, because the pole at z = 1.2 lies outside the unit circle", "Yes, because there is only one pole", "Cannot be determined"],
            "answer": 1,
            "explanation": "The pole is at z = 1.2 and |1.2| > 1, so it lies outside the unit circle. A causal system with a pole outside the unit circle is unstable."
        },
        {
            "question": "The difference equation for a first-order IIR digital filter is y[n] = a*y[n-1] + b*x[n]. For what values of a is this filter stable?",
            "options": ["|a| < 1", "|a| > 1", "|a| = 1", "a > 0"],
            "answer": 0,
            "explanation": "H(z) = b/(1 - a*z^{-1}) = bz/(z - a). The pole is at z = a. For stability, |a| < 1 so the pole lies inside the unit circle."
        },
        {
            "question": "In a cascade connection of two LTI systems with transfer functions H1(z) and H2(z), the overall transfer function is:",
            "options": ["H1(z) + H2(z)", "H1(z) * H2(z)", "H1(z) / H2(z)", "H1(z) - H2(z)"],
            "answer": 1,
            "explanation": "In a cascade (series) connection, the output of the first system feeds into the second. The overall transfer function is the product: H(z) = H1(z) * H2(z)."
        },
        {
            "question": "A system has poles at z = 0.3 +/- 0.4i. The system is stable because:",
            "options": ["The poles are complex conjugates", "The magnitude of each pole is sqrt(0.09 + 0.16) = 0.5 < 1", "The real parts are positive", "Complex poles always indicate stability"],
            "answer": 1,
            "explanation": "|pole| = sqrt(0.3^2 + 0.4^2) = sqrt(0.09 + 0.16) = sqrt(0.25) = 0.5. Since 0.5 < 1, both poles lie inside the unit circle and the causal system is stable."
        },
        {
            "question": "The frequency response of a discrete system H(z) is obtained by evaluating H(z) at:",
            "options": ["z = e^(j*omega) (on the unit circle)", "z = j*omega", "z = omega", "z = 1"],
            "answer": 0,
            "explanation": "The frequency response H(e^{j*omega}) is obtained by evaluating the transfer function H(z) on the unit circle z = e^{j*omega}, where omega is the discrete-time angular frequency."
        }
    ],
    "15-32": [
        {
            "question": "A linear programming problem (LPP) involves:",
            "options": ["Optimizing a linear objective function subject to linear constraints", "Optimizing a nonlinear objective function subject to linear constraints", "Optimizing a linear objective function subject to nonlinear constraints", "Solving a system of differential equations"],
            "answer": 0,
            "explanation": "A linear programming problem seeks to maximize or minimize a linear objective function subject to a set of linear equality and/or inequality constraints."
        },
        {
            "question": "In standard form of an LPP, all constraints are expressed as:",
            "options": ["Equalities with non-negative variables", "Inequalities of the <= type only", "Inequalities of the >= type only", "Either equalities or inequalities"],
            "answer": 0,
            "explanation": "The standard form of an LPP has all constraints as equalities (using slack/surplus/artificial variables) and all decision variables are non-negative."
        },
        {
            "question": "In the graphical method, the feasible region of an LPP with all <= constraints is:",
            "options": ["Always unbounded", "A convex polygon (or polyhedron)", "Always a single point", "Always a line segment"],
            "answer": 1,
            "explanation": "The feasible region formed by linear inequality constraints is always a convex set. In two dimensions with bounded constraints, it is typically a convex polygon."
        },
        {
            "question": "According to the fundamental theorem of linear programming, if an optimal solution exists, it occurs at:",
            "options": ["The center of the feasible region", "An interior point", "A vertex (corner point) of the feasible region", "Any point on the boundary"],
            "answer": 2,
            "explanation": "The fundamental theorem states that if the feasible region is non-empty and bounded, the optimal value of the objective function is attained at a vertex (extreme point) of the feasible region."
        },
        {
            "question": "Maximize Z = 2x + 3y subject to x + 2y <= 8, x + y <= 5, x >= 0, y >= 0. The optimal solution is:",
            "options": ["x = 5, y = 0, Z = 10", "x = 0, y = 4, Z = 12", "x = 2, y = 3, Z = 13", "x = 0, y = 5, Z = 15"],
            "answer": 2,
            "explanation": "Corner points: (0,0)->Z=0; (5,0)->check x+2y=5<=8 OK, Z=10; (0,4)->check x+y=4<=5 OK, Z=12; intersection of x+2y=8 and x+y=5 gives y=3, x=2, Z=4+9=13. The maximum Z=13 at (2,3)."
        },
        {
            "question": "Slack variables are added to convert:",
            "options": ["Equality constraints to inequalities", "<= inequality constraints to equalities", ">= inequality constraints to equalities", "The objective function to standard form"],
            "answer": 1,
            "explanation": "Slack variables (non-negative) are added to the left side of <= constraints to convert them to equalities. For example, x + y <= 4 becomes x + y + s1 = 4 where s1 >= 0."
        },
        {
            "question": "In a two-variable LPP, if the feasible region is empty, the problem is said to be:",
            "options": ["Unbounded", "Infeasible", "Degenerate", "Optimal"],
            "answer": 1,
            "explanation": "If no point satisfies all constraints simultaneously, the feasible region is empty and the LPP is called infeasible. It has no solution."
        },
        {
            "question": "If the objective function is parallel to one of the binding constraints at the optimum, the LPP has:",
            "options": ["No solution", "A unique optimal solution", "Infinite (multiple) optimal solutions", "An unbounded solution"],
            "answer": 2,
            "explanation": "When the objective function is parallel to a binding constraint, every point on that edge between two optimal vertices is also optimal, giving infinitely many optimal solutions."
        },
        {
            "question": "Surplus variables are used when converting which type of constraint to equality?",
            "options": ["<= constraints", ">= constraints", "= constraints", "Strict < constraints"],
            "answer": 1,
            "explanation": "Surplus (or excess) variables are subtracted from the left side of >= constraints to convert them to equalities. For example, 2x + y >= 6 becomes 2x + y - s = 6, s >= 0."
        },
        {
            "question": "In the graphical method for maximizing Z = 5x + 4y subject to x + y <= 10, x <= 6, y <= 8, x,y >= 0, the optimal solution is:",
            "options": ["x = 6, y = 4, Z = 46", "x = 2, y = 8, Z = 42", "x = 6, y = 0, Z = 30", "x = 0, y = 8, Z = 32"],
            "answer": 0,
            "explanation": "Corner points: (0,0), (6,0), (6,4), (2,8), (0,8). Check (6,4): x+y=10<=10, x=6<=6, y=4<=8 - feasible. Z=30+16=46. Check (2,8): Z=10+32=42. Maximum Z=46 at (6,4)."
        }
    ],
    "15-33": [
        {
            "question": "In the simplex method, the variable that enters the basis is chosen by:",
            "options": ["Selecting the variable with the most negative coefficient in the objective row (for maximization)", "Selecting the variable with the most positive coefficient in the objective row", "Randomly choosing any non-basic variable", "Selecting the variable with the smallest ratio"],
            "answer": 0,
            "explanation": "In the simplex method for maximization, the entering variable is the one with the most negative coefficient (most negative Zj - Cj) in the objective row, indicating the greatest rate of improvement."
        },
        {
            "question": "The minimum ratio test in the simplex method is used to determine:",
            "options": ["The entering variable", "The leaving variable (pivot row)", "Whether the solution is optimal", "The value of the objective function"],
            "answer": 1,
            "explanation": "The minimum ratio test (ratio of RHS to positive pivot column entry) determines which current basic variable leaves the basis, identifying the pivot row."
        },
        {
            "question": "In the simplex tableau, the solution is optimal when (for maximization):",
            "options": ["All entries in the objective row are non-negative (Zj - Cj >= 0)", "All entries in the objective row are negative", "All basic variables are zero", "The pivot element is 1"],
            "answer": 0,
            "explanation": "For a maximization problem, optimality is reached when all Zj - Cj >= 0 (all indicators in the objective row are non-negative). No improvement is possible."
        },
        {
            "question": "If during the simplex method all entries in the pivot column are zero or negative, this indicates:",
            "options": ["An optimal solution has been found", "The problem is infeasible", "The problem has an unbounded solution", "A degenerate solution exists"],
            "answer": 2,
            "explanation": "If all entries in the pivot column (entering variable column) are <= 0, the minimum ratio test cannot be performed, meaning the entering variable can increase without bound, and the LPP has an unbounded solution."
        },
        {
            "question": "What is the purpose of artificial variables in the simplex method?",
            "options": ["To convert <= constraints to equalities", "To provide an initial basic feasible solution when one is not readily available", "To optimize the objective function", "To remove degeneracy"],
            "answer": 1,
            "explanation": "Artificial variables are introduced in >= and = constraints to provide an initial basic feasible solution for starting the simplex method, since slack variables alone cannot serve as an initial basis for these constraint types."
        },
        {
            "question": "In the Big-M method, artificial variables are penalized in the objective function by:",
            "options": ["Adding a very small positive coefficient", "Subtracting a very large positive number M for maximization problems", "Setting them equal to zero", "Multiplying the objective by M"],
            "answer": 1,
            "explanation": "In the Big-M method for maximization, artificial variables are given a coefficient of -M (where M is a very large positive number) to force them out of the basis at optimality."
        },
        {
            "question": "In the two-phase method, Phase I involves:",
            "options": ["Directly solving the original problem", "Minimizing the sum of artificial variables to find a basic feasible solution", "Maximizing the original objective", "Removing all slack variables"],
            "answer": 1,
            "explanation": "Phase I minimizes the sum of artificial variables (or equivalently, a new objective w = sum of artificial variables). If the minimum is zero, a BFS for the original problem is obtained, and Phase II optimizes the original objective."
        },
        {
            "question": "Degeneracy in the simplex method occurs when:",
            "options": ["The optimal solution is not unique", "A basic variable has a value of zero in a BFS", "The problem is infeasible", "The objective function is unbounded"],
            "answer": 1,
            "explanation": "Degeneracy occurs when one or more basic variables are zero in a basic feasible solution. This can cause cycling (repeating the same tableaux) in the simplex method, though it rarely occurs in practice."
        },
        {
            "question": "The pivot element in the simplex tableau is:",
            "options": ["The element at the intersection of the entering column and leaving row", "Always equal to 1", "The largest element in the tableau", "The element in the objective row"],
            "answer": 0,
            "explanation": "The pivot element is located at the intersection of the pivot column (entering variable) and the pivot row (leaving variable). It is used to perform row operations to update the tableau."
        },
        {
            "question": "If an artificial variable remains in the basis with a positive value at the end of Phase I (or at optimality in Big-M), this means:",
            "options": ["The optimal solution has been found", "The original LPP has no feasible solution (infeasible)", "The solution is unbounded", "Multiple optimal solutions exist"],
            "answer": 1,
            "explanation": "If any artificial variable is positive in the final solution, it means no feasible solution exists for the original problem. The constraints are contradictory, and the LPP is infeasible."
        }
    ],
    "15-34": [
        {
            "question": "Every linear programming problem (the primal) has an associated problem called the:",
            "options": ["Complementary problem", "Dual problem", "Inverse problem", "Adjoint problem"],
            "answer": 1,
            "explanation": "Every LP problem (called the primal) has a corresponding dual problem. The dual is formed by transposing the coefficient matrix, switching the roles of objective coefficients and RHS constants, and reversing the optimization direction."
        },
        {
            "question": "If the primal is a maximization problem with <= constraints, the dual is:",
            "options": ["A maximization problem with >= constraints", "A minimization problem with >= constraints", "A minimization problem with <= constraints", "A maximization problem with = constraints"],
            "answer": 1,
            "explanation": "The dual of a max problem with <= constraints and non-negative variables is a min problem with >= constraints and non-negative variables. The roles of the objective and constraint coefficients are interchanged."
        },
        {
            "question": "The weak duality theorem states that for any feasible primal solution x and feasible dual solution y:",
            "options": ["The primal objective value equals the dual objective value", "The primal objective value (max) <= dual objective value (min)", "The primal objective value (max) >= dual objective value (min)", "There is no relationship between primal and dual values"],
            "answer": 1,
            "explanation": "Weak duality: For any feasible x (primal max) and y (dual min), c^T*x <= b^T*y. The maximum of the primal never exceeds the minimum of the dual."
        },
        {
            "question": "The strong duality theorem states that if either the primal or dual has a finite optimal solution, then:",
            "options": ["The other problem is infeasible", "Both have optimal solutions and their optimal objective values are equal", "The other problem is unbounded", "The solutions are always different"],
            "answer": 1,
            "explanation": "Strong duality: If one problem (primal or dual) has a finite optimal solution, so does the other, and their optimal objective values are equal: max c^T*x = min b^T*y."
        },
        {
            "question": "The complementary slackness condition states that at optimality:",
            "options": ["All slack variables are zero", "If a primal slack variable is positive, the corresponding dual variable is zero, and vice versa", "All dual variables are positive", "Slack and surplus variables are equal"],
            "answer": 1,
            "explanation": "Complementary slackness: y_i * s_i = 0 and x_j * t_j = 0, where s_i is the primal slack and t_j is the dual slack. If a constraint is not tight (slack > 0), the corresponding dual variable must be zero."
        },
        {
            "question": "If the primal problem is infeasible, then the dual is:",
            "options": ["Also infeasible", "Unbounded or infeasible", "Always unbounded", "Feasible with a finite optimum"],
            "answer": 1,
            "explanation": "If the primal is infeasible, the dual is either unbounded or infeasible. It cannot have a finite optimal solution (by strong duality, if both were feasible, both would have finite optima)."
        },
        {
            "question": "In sensitivity analysis, if the objective coefficient of a non-basic variable changes, the current basis remains optimal as long as:",
            "options": ["The new reduced cost (Zj - Cj) remains non-negative (for max)", "The RHS values remain positive", "The variable enters the basis", "The objective value does not change"],
            "answer": 0,
            "explanation": "For a non-basic variable, the current solution stays optimal as long as its reduced cost (Zj - Cj) >= 0 for maximization. If the coefficient changes enough to make it negative, the variable would enter the basis."
        },
        {
            "question": "In sensitivity analysis, the shadow price (dual value) of a constraint represents:",
            "options": ["The cost of adding a new variable", "The rate of change of the optimal objective value per unit increase in the RHS of that constraint", "The value of the slack variable", "The pivot element in the final tableau"],
            "answer": 1,
            "explanation": "The shadow price (dual variable value) gives the marginal change in the optimal objective value for a unit increase in the right-hand side of the corresponding constraint, valid within a certain range."
        },
        {
            "question": "The dual of the dual is:",
            "options": ["A completely different problem", "The primal problem itself", "An infeasible problem", "The complementary problem"],
            "answer": 1,
            "explanation": "A fundamental property of duality is that the dual of the dual is the primal. Applying the duality transformation twice returns the original problem."
        },
        {
            "question": "In sensitivity analysis, the range of a RHS value b_i for which the current basis remains feasible is called the:",
            "options": ["Optimality range", "Feasibility range (or allowable increase/decrease for RHS)", "Dual range", "Pivot range"],
            "answer": 1,
            "explanation": "The feasibility range (or allowable RHS range) is the interval of b_i values for which the current basis remains feasible (all basic variables remain non-negative). Beyond this range, the basis changes."
        }
    ],
    "15-35": [
        {
            "question": "A transportation problem involves finding the minimum cost way to:",
            "options": ["Assign workers to jobs", "Ship goods from multiple sources to multiple destinations", "Schedule production over time", "Find the shortest path in a network"],
            "answer": 1,
            "explanation": "A transportation problem seeks to determine the optimal shipping plan to transport goods from m sources (with given supplies) to n destinations (with given demands) at minimum total transportation cost."
        },
        {
            "question": "In the North-West Corner Rule (NWCR) for finding an initial basic feasible solution, allocations start from:",
            "options": ["The cell with the lowest cost", "The upper-left (north-west) corner of the cost table", "The cell with the highest cost", "A random cell"],
            "answer": 1,
            "explanation": "The NWCR starts allocation from the top-left (north-west) corner of the transportation table and proceeds by satisfying supply/demand constraints, moving right or down."
        },
        {
            "question": "Vogel's Approximation Method (VAM) computes penalties by:",
            "options": ["Finding the difference between the two smallest costs in each row and column", "Averaging all costs in each row", "Subtracting the largest from the smallest cost", "Dividing each cost by the total supply"],
            "answer": 0,
            "explanation": "VAM calculates a penalty for each row and column as the difference between the two least cost entries. The row/column with the largest penalty is selected for allocation."
        },
        {
            "question": "A balanced transportation problem is one where:",
            "options": ["All costs are equal", "Total supply equals total demand", "Number of sources equals number of destinations", "All allocations are positive"],
            "answer": 1,
            "explanation": "A transportation problem is balanced when the total supply from all sources equals the total demand at all destinations. If not balanced, a dummy source or destination is added."
        },
        {
            "question": "In a transportation problem with m sources and n destinations, the number of basic variables in a basic feasible solution is:",
            "options": ["m * n", "m + n", "m + n - 1", "m + n + 1"],
            "answer": 2,
            "explanation": "A basic feasible solution to a transportation problem has exactly m + n - 1 basic (occupied) cells. This is because there are m + n constraints but one is redundant (since total supply = total demand)."
        },
        {
            "question": "The optimality test in the transportation problem (MODI/UV method) computes, for each unoccupied cell (i,j):",
            "options": ["u_i + v_j", "c_ij - u_i - v_j", "c_ij + u_i + v_j", "u_i - v_j"],
            "answer": 1,
            "explanation": "In the MODI (Modified Distribution) method, for occupied cells u_i + v_j = c_ij. For unoccupied cells, the opportunity cost is Delta_ij = c_ij - u_i - v_j. If any Delta_ij < 0 (for minimization), the solution is not optimal."
        },
        {
            "question": "If in a transportation problem a BFS has fewer than m + n - 1 basic variables, the solution is:",
            "options": ["Optimal", "Degenerate", "Infeasible", "Unbounded"],
            "answer": 1,
            "explanation": "If the number of occupied cells is less than m + n - 1, the solution is degenerate. A small perturbation (epsilon allocation) is placed in an appropriate empty cell to maintain m + n - 1 basic variables."
        },
        {
            "question": "The Hungarian method is used to solve:",
            "options": ["Transportation problems", "Assignment problems", "Network flow problems", "Integer programming problems"],
            "answer": 1,
            "explanation": "The Hungarian method (or Kuhn-Munkres algorithm) is specifically designed to solve assignment problems, which are special cases of transportation problems where each source has supply 1 and each destination has demand 1."
        },
        {
            "question": "In the Hungarian method for a minimization assignment problem, the first step is to:",
            "options": ["Subtract the minimum element of each row from all elements of that row", "Add the minimum element of each column to all elements", "Find the maximum element in the matrix", "Assign jobs randomly"],
            "answer": 0,
            "explanation": "Step 1 of the Hungarian method: Subtract the row minimum from every element in each row (row reduction), then subtract the column minimum from every element in each column (column reduction). This creates zeros representing potential optimal assignments."
        },
        {
            "question": "Which of the following methods typically gives the best initial solution (closest to optimal) for transportation problems?",
            "options": ["North-West Corner Rule", "Least Cost Method", "Vogel's Approximation Method (VAM)", "All methods give equally good solutions"],
            "answer": 2,
            "explanation": "VAM generally produces the best initial BFS among the three standard methods because it considers the penalty of not choosing the least cost option, effectively accounting for opportunity cost. NWCR ignores costs entirely, and Least Cost is better than NWCR but typically not as good as VAM."
        }
    ]
}

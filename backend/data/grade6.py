GRADE_6 = {
    "grade": 6,
    "title": "Class 6 Mathematics",
    "chapters": [
        {
            "id": "6-1",
            "title": "Knowing Our Numbers",
            "description": "Large numbers, Indian & International systems, estimation, Roman numerals",
            "concepts": [
                {
                    "title": "Place Value System",
                    "explanation": "DEFINITION: Place value is the value of a digit based on its position in a number.\n\nINTUITION: Think of our number system like an odometer in a car. Each position is 10 times more valuable than the one to its right. This is why we call it the 'base-10' or 'decimal' system.\n\nINDIAN SYSTEM:\nThe places from right to left are: Ones, Tens, Hundreds, Thousands, Ten Thousands, Lakhs, Ten Lakhs, Crores, Ten Crores.\nCommas are placed after 3 digits from right, then every 2 digits: e.g., 5,84,32,769\n\nINTERNATIONAL SYSTEM:\nThe places are: Ones, Tens, Hundreds, Thousands, Ten Thousands, Hundred Thousands, Millions, Ten Millions.\nCommas are placed every 3 digits from right: e.g., 58,432,769\n\nCONVERSION:\n1 lakh = 100 thousand = 1,00,000\n10 lakh = 1 million = 10,00,000\n1 crore = 10 million = 1,00,00,000\n\nFor any number, the face value of a digit is the digit itself, while the place value depends on its position.",
                    "formulas": ["Place Value = Face Value x Value of the Position", "1 Lakh = 100 Thousand", "1 Crore = 10 Million", "Expanded Form: break each digit by its place value"],
                    "examples": ["In 8,54,362: Place value of 5 = 5 x 10,000 = 50,000; Face value of 5 = 5", "Largest 6-digit number: 9,99,999; Smallest 7-digit number: 10,00,000", "3,52,946 in International system = 352,946 (Three hundred fifty-two thousand nine hundred forty-six)"]
                },
                {
                    "title": "Estimation and Rounding Off",
                    "explanation": "DEFINITION: Estimation is finding an approximate value close to the actual answer.\n\nWHY DO WE ESTIMATE?\nIn real life, exact answers aren't always needed. If a stadium has 48,329 people, saying 'about 48,000' is often good enough.\n\nRULES FOR ROUNDING:\n1. To round to nearest tens: Look at the ones digit\n   - If ones digit < 5 → round down (keep tens digit same)\n   - If ones digit >= 5 → round up (increase tens digit by 1)\n2. Same logic applies for hundreds, thousands, etc.\n\nESTIMATION IN CALCULATIONS:\n- For addition/subtraction: round each number, then add/subtract\n- For multiplication: round to leading digit, then multiply\n\nREASONING: Estimation helps us quickly check if our exact calculations are reasonable. If you calculate 489 x 21 = 1,489, estimation tells you 500 x 20 = 10,000, so something is wrong!",
                    "formulas": ["Round down if digit < 5", "Round up if digit >= 5", "Estimated sum = rounded value 1 + rounded value 2"],
                    "examples": ["Round 764 to nearest hundred: ones=4(<5), tens=6(>=5), so 800", "Estimate 4,78,561 to nearest ten thousand: 4,80,000", "Estimate 879 x 31: 900 x 30 = 27,000 (actual: 27,249)"]
                },
                {
                    "title": "Roman Numerals",
                    "explanation": "DEFINITION: Roman numerals are a numeral system from ancient Rome using letters to represent values.\n\nBASIC SYMBOLS:\nI = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000\n\nRULES:\n1. Repetition: A symbol can be repeated up to 3 times (III = 3, XXX = 30)\n2. Addition: When a smaller symbol appears AFTER a larger one, ADD them (VI = 5+1 = 6)\n3. Subtraction: When a smaller symbol appears BEFORE a larger one, SUBTRACT (IV = 5-1 = 4)\n4. V, L, D are never repeated\n5. Only I, X, C can be used for subtraction\n6. I can be subtracted from V and X only\n7. X can be subtracted from L and C only\n\nINTUITION: Think of it like tallying. Romans grouped values by 5s and 10s but used subtraction to avoid writing 4 symbols (IIII → IV).",
                    "formulas": ["I=1, V=5, X=10, L=50, C=100, D=500, M=1000", "Smaller before larger = subtraction (IV=4)", "Smaller after larger = addition (VI=6)", "Max repetition = 3 times"],
                    "examples": ["XLII = 40 + 2 = 42", "MCMXCIV = 1000 + 900 + 90 + 4 = 1994", "Write 73 in Roman: LXXIII (50+10+10+3)"]
                }
            ]
        },
        {
            "id": "6-2",
            "title": "Whole Numbers",
            "description": "Natural numbers, whole numbers, number line, properties of operations",
            "concepts": [
                {
                    "title": "Natural Numbers and Whole Numbers",
                    "explanation": "DEFINITIONS:\n- Natural Numbers (N): The counting numbers {1, 2, 3, 4, 5, ...}. They start from 1 and go on forever.\n- Whole Numbers (W): Natural numbers including zero {0, 1, 2, 3, 4, ...}.\n\nKEY INSIGHT: Every natural number is a whole number, but 0 is a whole number that is NOT a natural number. So N ⊂ W (N is a subset of W).\n\nSUCCESSOR AND PREDECESSOR:\n- Successor of a number n = n + 1 (the next number)\n- Predecessor of a number n = n - 1 (the previous number)\n- Every whole number has a successor\n- Every whole number except 0 has a predecessor\n\nTHE NUMBER LINE:\nA number line is a visual representation where numbers are placed at equal intervals on a straight line. Numbers increase to the right and decrease to the left. It helps us visualize addition (move right) and subtraction (move left).\n\nIMPORTANT FACTS:\n- There is no largest whole number (infinity)\n- 0 is the smallest whole number\n- 1 is the smallest natural number\n- Between any two whole numbers, there is no whole number (unlike fractions)",
                    "formulas": ["N = {1, 2, 3, ...}", "W = {0, 1, 2, 3, ...}", "Successor of n = n + 1", "Predecessor of n = n - 1"],
                    "examples": ["Successor of 99 = 100, Successor of 0 = 1", "Predecessor of 1000 = 999", "On number line: 3 + 4 means start at 3, move 4 steps right → reach 7"]
                },
                {
                    "title": "Properties of Whole Numbers",
                    "explanation": "CLOSURE PROPERTY:\n- Addition: a + b is always a whole number ✓\n- Multiplication: a × b is always a whole number ✓\n- Subtraction: a - b is NOT always a whole number ✗ (e.g., 3 - 5 = -2)\n- Division: a ÷ b is NOT always a whole number ✗ (e.g., 5 ÷ 2 = 2.5)\n\nCOMMUTATIVE PROPERTY (order doesn't matter):\n- Addition: a + b = b + a ✓\n- Multiplication: a × b = b × a ✓\n- Subtraction: a - b ≠ b - a ✗\n- Division: a ÷ b ≠ b ÷ a ✗\n\nASSOCIATIVE PROPERTY (grouping doesn't matter):\n- Addition: (a + b) + c = a + (b + c) ✓\n- Multiplication: (a × b) × c = a × (b × c) ✓\n\nDISTRIBUTIVE PROPERTY:\na × (b + c) = a × b + a × c\na × (b - c) = a × b - a × c\nINTUITION: This is like distributing items to groups — if you give (3+4) items to 5 people, it's same as giving 3 items + 4 items to 5 people.\n\nIDENTITY ELEMENTS:\n- Additive Identity: 0 (a + 0 = a)\n- Multiplicative Identity: 1 (a × 1 = a)\n\nSPECIAL PROPERTY OF ZERO:\n- a × 0 = 0 for any whole number a\n- Division by zero is undefined (not possible)",
                    "formulas": ["a + b = b + a (Commutative)", "(a + b) + c = a + (b + c) (Associative)", "a × (b + c) = ab + ac (Distributive)", "a + 0 = a, a × 1 = a (Identity)", "a × 0 = 0"],
                    "examples": ["3 × (4 + 5) = 3×4 + 3×5 = 12 + 15 = 27", "156 + 0 = 156 (additive identity)", "12 × 35 = 12 × (30+5) = 360 + 60 = 420 (distributive shortcut)"]
                },
                {
                    "title": "Patterns in Whole Numbers",
                    "explanation": "DEFINITION: A pattern is a sequence that follows a rule.\n\nCOMMON PATTERNS:\n1. Every whole number can be arranged in a line (linear pattern)\n2. Triangular numbers: 1, 3, 6, 10, 15, ... (numbers that form triangles with dots)\n   - nth triangular number = n(n+1)/2\n3. Square numbers: 1, 4, 9, 16, 25, ... (n²)\n4. Patterns in addition: sum of first n odd numbers = n²\n   - 1 = 1 = 1²\n   - 1+3 = 4 = 2²\n   - 1+3+5 = 9 = 3²\n   - 1+3+5+7 = 16 = 4²\n\nINTUITION: Patterns help us predict what comes next and discover mathematical relationships. They are the foundation of algebra.\n\nMULTIPLICATION PATTERNS:\n- Any number × 10 = append 0\n- Any number × 100 = append 00\n- 11 × 11 = 121, 111 × 111 = 12321 (palindrome pattern)",
                    "formulas": ["Triangular number Tn = n(n+1)/2", "Sum of first n odd numbers = n²", "Square number = n²"],
                    "examples": ["10th triangular number = 10×11/2 = 55", "1+3+5+7+9 = 5² = 25", "Pattern: 9×1=9, 9×2=18, 9×3=27... digit sum always 9"]
                }
            ]
        },
        {
            "id": "6-3",
            "title": "Playing with Numbers",
            "description": "Factors, multiples, prime & composite numbers, divisibility rules, HCF, LCM",
            "concepts": [
                {
                    "title": "Factors and Multiples",
                    "explanation": "DEFINITIONS:\n- Factor: A number that divides another number exactly (remainder = 0). If a divides b, then a is a factor of b.\n- Multiple: A number obtained by multiplying a number by any whole number. If b = a × n, then b is a multiple of a.\n\nINTUITION: Think of factors as 'what fits evenly into a number' and multiples as 'the times table of a number'.\n\nKEY PROPERTIES OF FACTORS:\n1. 1 is a factor of every number\n2. Every number is a factor of itself\n3. Factors of a number are FINITE\n4. The smallest factor is always 1\n5. The largest factor is the number itself\n\nKEY PROPERTIES OF MULTIPLES:\n1. Every multiple of a number is ≥ the number itself\n2. Multiples are INFINITE\n3. Every number is a multiple of itself (n × 1 = n)\n\nPERFECT NUMBER: A number whose factors (excluding itself) add up to the number.\n6 = 1 + 2 + 3 (factors of 6 excluding 6)\n28 = 1 + 2 + 4 + 7 + 14",
                    "formulas": ["If a divides b → a is factor of b, b is multiple of a", "Number of factors is always finite", "Number of multiples is always infinite"],
                    "examples": ["Factors of 24: 1, 2, 3, 4, 6, 8, 12, 24 (8 factors)", "First 5 multiples of 7: 7, 14, 21, 28, 35", "6 is a perfect number: 1+2+3 = 6"]
                },
                {
                    "title": "Prime and Composite Numbers",
                    "explanation": "DEFINITIONS:\n- Prime Number: A number greater than 1 that has exactly 2 factors — 1 and itself.\n- Composite Number: A number greater than 1 that has more than 2 factors.\n- 1 is NEITHER prime NOR composite (it has only 1 factor).\n\nFIRST FEW PRIMES: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47...\n\nKEY FACTS:\n- 2 is the smallest prime number\n- 2 is the ONLY even prime number (all other even numbers are divisible by 2)\n- Every even number > 2 is composite\n- There are infinitely many prime numbers (proven by Euclid ~300 BC)\n\nCO-PRIME NUMBERS: Two numbers whose HCF = 1 (they share no common factor except 1).\nExamples: (2,3), (4,9), (8,15) are co-prime pairs.\nNote: Co-primes need not be prime themselves!\n\nTWIN PRIMES: Pairs of primes that differ by 2.\nExamples: (3,5), (5,7), (11,13), (17,19)\n\nSIEVE OF ERATOSTHENES: A method to find all primes up to a given number by systematically crossing out multiples of each prime starting from 2.\n\nFUNDAMENTAL THEOREM OF ARITHMETIC (preview): Every composite number can be expressed as a product of prime factors in a unique way.",
                    "formulas": ["Prime: exactly 2 factors (1 and itself)", "Composite: more than 2 factors", "1 is neither prime nor composite", "2 is the only even prime"],
                    "examples": ["Is 51 prime? 51 = 3 × 17, so NO — it's composite", "Prime factorization of 72 = 2³ × 3²", "Are 15 and 28 co-prime? Factors of 15: 1,3,5,15. Factors of 28: 1,2,4,7,14,28. Common: only 1. YES!"]
                },
                {
                    "title": "Divisibility Rules",
                    "explanation": "DEFINITION: A divisibility rule is a shortcut to determine if a number is divisible by another without performing actual division.\n\nRULES:\n- By 2: Last digit is even (0, 2, 4, 6, 8)\n- By 3: Sum of all digits is divisible by 3\n- By 4: Last two digits form a number divisible by 4\n- By 5: Last digit is 0 or 5\n- By 6: Divisible by BOTH 2 and 3\n- By 8: Last three digits form a number divisible by 8\n- By 9: Sum of all digits is divisible by 9\n- By 10: Last digit is 0\n- By 11: Difference between sum of digits at odd places and sum at even places is 0 or divisible by 11\n\nINTUITION: These rules work because of how our decimal system is structured. For example, any number = (multiple of 10) + last digit. Since 10 is divisible by 2 and 5, only the last digit matters for divisibility by 2 or 5.\n\nWHY DOES THE RULE FOR 3 WORK?\n10 = 9 + 1, 100 = 99 + 1, 1000 = 999 + 1\nSo any number = (multiple of 9) + (sum of digits)\nIf sum of digits is divisible by 3, the number is divisible by 3!",
                    "formulas": ["By 2: last digit even", "By 3: digit sum ÷ 3", "By 4: last 2 digits ÷ 4", "By 5: ends in 0 or 5", "By 9: digit sum ÷ 9", "By 11: |odd place sum - even place sum| ÷ 11"],
                    "examples": ["Is 4536 divisible by 3? 4+5+3+6=18, 18÷3=6 ✓", "Is 7928 divisible by 4? Last two digits: 28, 28÷4=7 ✓", "Is 61809 divisible by 11? Odd places: 6+8+9=23, Even places: 1+0=1, Diff=22, 22÷11=2 ✓"]
                },
                {
                    "title": "HCF and LCM",
                    "explanation": "DEFINITIONS:\n- HCF (Highest Common Factor) or GCD: The largest number that divides two or more numbers exactly.\n- LCM (Lowest Common Multiple): The smallest number that is a multiple of two or more numbers.\n\nMETHODS TO FIND HCF:\n1. Listing factors method: List all factors, find the greatest common one\n2. Prime factorization: Write prime factorization of each number, take LOWEST power of COMMON primes\n3. Division method: Divide the larger by smaller, then divide divisor by remainder, repeat until remainder = 0\n\nMETHODS TO FIND LCM:\n1. Listing multiples: List multiples until you find a common one\n2. Prime factorization: Take HIGHEST power of ALL primes\n3. Division method: Divide by primes simultaneously\n\nKEY THEOREM:\nHCF(a,b) × LCM(a,b) = a × b\n\nINTUITION:\n- HCF is useful when you want to DIVIDE things into the largest equal groups\n- LCM is useful when you want to find when events COINCIDE (like when will two bells ring together?)\n\nREASONING: HCF ≤ both numbers, LCM ≥ both numbers. HCF always divides LCM.",
                    "formulas": ["HCF × LCM = Product of two numbers", "HCF = product of common primes with LOWEST powers", "LCM = product of all primes with HIGHEST powers", "HCF(a,b) divides both a and b", "LCM(a,b) is divisible by both a and b"],
                    "examples": ["HCF of 12, 18: 12=2²×3, 18=2×3². Common: 2¹×3¹=6", "LCM of 12, 18: all primes: 2²×3²=36", "Verify: HCF×LCM = 6×36 = 216 = 12×18 ✓", "Two bells ring every 4 and 6 minutes. Together again in LCM(4,6)=12 minutes"]
                }
            ]
        },
        {
            "id": "6-4",
            "title": "Basic Geometrical Ideas",
            "description": "Points, lines, rays, line segments, angles, curves, polygons, circles",
            "concepts": [
                {
                    "title": "Points, Lines, Rays, and Line Segments",
                    "explanation": "DEFINITIONS:\n- Point: A precise location in space. It has no size, length, or width. Represented by a dot and named with a capital letter (A, B, C).\n- Line: A straight path that extends infinitely in BOTH directions. Named by two points on it (line AB or AB with arrows on both sides). Has no endpoints.\n- Ray: A part of a line that starts at one point and extends infinitely in ONE direction. Named starting from its endpoint (ray AB means it starts at A and passes through B).\n- Line Segment: A part of a line with TWO endpoints. It has a definite length. Named by its endpoints (segment AB or AB with a bar on top).\n\nINTUITION:\n- A point is like a star in the sky — a location with no size\n- A line is like a laser beam extending forever in both directions\n- A ray is like a flashlight beam — starts at a point, goes on forever\n- A line segment is like a stick — has a definite start and end\n\nRELATIONSHIPS:\n- Intersecting lines: Two lines that cross at exactly one point\n- Parallel lines: Lines in the same plane that never meet, always same distance apart\n- Concurrent lines: Three or more lines passing through the same point\n- Collinear points: Three or more points on the same line",
                    "formulas": ["Point: no dimension (0D)", "Line: infinite length, no endpoints", "Ray: one endpoint, extends in one direction", "Line segment: two endpoints, finite length"],
                    "examples": ["Two distinct points determine exactly one line", "A line segment AB has a definite measurable length", "Two lines can intersect at most at ONE point", "Through a point, infinitely many lines can pass"]
                },
                {
                    "title": "Angles and Types",
                    "explanation": "DEFINITION: An angle is formed when two rays share a common starting point (vertex). The rays are called the arms of the angle.\n\nMEASURING ANGLES: We use a protractor. The unit is degrees (°).\n\nTYPES OF ANGLES:\n- Zero angle: 0° (rays overlap)\n- Acute angle: Between 0° and 90°\n- Right angle: Exactly 90° (indicated by a small square)\n- Obtuse angle: Between 90° and 180°\n- Straight angle: Exactly 180° (forms a straight line)\n- Reflex angle: Between 180° and 360°\n- Complete angle: Exactly 360° (full rotation)\n\nSPECIAL ANGLE PAIRS:\n- Complementary angles: Two angles that add up to 90°\n- Supplementary angles: Two angles that add up to 180°\n- Adjacent angles: Two angles sharing a common vertex and arm\n- Vertically opposite angles: When two lines intersect, the opposite angles are equal\n\nINTUITION: Think of an angle as measuring the 'opening' between two rays. A door slightly open is acute, half open is right angle, almost flat is obtuse.",
                    "formulas": ["Acute: 0° < angle < 90°", "Right: angle = 90°", "Obtuse: 90° < angle < 180°", "Straight: angle = 180°", "Reflex: 180° < angle < 360°", "Complementary: A + B = 90°", "Supplementary: A + B = 180°"],
                    "examples": ["Complement of 35° = 90° - 35° = 55°", "Supplement of 110° = 180° - 110° = 70°", "Clock at 3:00 shows 90° (right angle)", "Clock at 6:00 shows 180° (straight angle)"]
                },
                {
                    "title": "Triangles, Quadrilaterals, and Circles",
                    "explanation": "TRIANGLE:\nA closed figure with 3 sides, 3 angles, and 3 vertices.\n- Sum of angles = 180°\n- Triangle inequality: sum of any two sides > third side\n\nQUADRILATERAL:\nA closed figure with 4 sides, 4 angles, and 4 vertices.\n- Sum of angles = 360°\n- Has 2 diagonals\n\nPOLYGON:\nA closed figure made of line segments.\n- Triangle (3 sides), Quadrilateral (4), Pentagon (5), Hexagon (6), Heptagon (7), Octagon (8)\n\nCIRCLE:\n- Center: The fixed point equidistant from all points on the circle\n- Radius: Distance from center to any point on the circle\n- Diameter: A line segment passing through center connecting two points on the circle (= 2 × radius)\n- Chord: A line segment connecting any two points on the circle\n- Arc: A part of the circle between two points\n- Semicircle: Half of a circle (diameter divides circle into two semicircles)\n- Circumference: The perimeter (boundary length) of the circle\n- Sector: Region between two radii and an arc (like a pizza slice)\n- Segment: Region between a chord and an arc\n\nINTUITION: A circle is the set of ALL points at a fixed distance from a center point. The diameter is the longest chord of a circle.",
                    "formulas": ["Triangle: 3 sides, angle sum = 180°", "Quadrilateral: 4 sides, angle sum = 360°", "Polygon with n sides: angle sum = (n-2) × 180°", "Diameter = 2 × Radius", "Circumference = 2πr"],
                    "examples": ["Triangle with angles 60°, 80°: third angle = 180° - 140° = 40°", "A chord that passes through center = diameter (longest chord)", "A circle with radius 5cm has diameter 10cm"]
                }
            ]
        },
        {
            "id": "6-5",
            "title": "Understanding Elementary Shapes",
            "description": "Measuring line segments, angles, perpendicular lines, classifying triangles and quadrilaterals, 3D shapes",
            "concepts": [
                {
                    "title": "Measuring and Classifying Angles",
                    "explanation": "MEASURING LINE SEGMENTS:\nWe use a ruler (in cm/mm) or a divider for precise measurement.\n\nCLASSIFYING TRIANGLES BY ANGLES:\n- Acute-angled triangle: All angles < 90°\n- Right-angled triangle: One angle = 90°\n- Obtuse-angled triangle: One angle > 90°\n\nCLASSIFYING TRIANGLES BY SIDES:\n- Equilateral triangle: All 3 sides equal, all angles = 60°\n- Isosceles triangle: 2 sides equal, 2 angles equal\n- Scalene triangle: No sides equal, no angles equal\n\nCLASSIFYING QUADRILATERALS:\n- Trapezium: One pair of parallel sides\n- Parallelogram: Two pairs of parallel sides\n- Rectangle: Parallelogram with all angles 90°\n- Rhombus: Parallelogram with all sides equal\n- Square: Rectangle with all sides equal (or rhombus with all angles 90°)\n\nPERPENDICULAR LINES: Two lines that intersect at 90°.\nPERPENDICULAR BISECTOR: A line perpendicular to a segment that passes through its midpoint.",
                    "formulas": ["Equilateral: all sides equal, all angles 60°", "Isosceles: 2 sides equal, base angles equal", "Rectangle: opposite sides equal, all angles 90°", "Square: all sides equal, all angles 90°"],
                    "examples": ["A triangle with sides 3,3,5 cm is isosceles", "A quadrilateral with all sides 4cm and all angles 90° is a square", "A triangle with angles 40°, 60°, 80° is acute-angled (all < 90°)"]
                },
                {
                    "title": "Three-Dimensional Shapes",
                    "explanation": "DEFINITION: 3D shapes have length, width, AND height (depth). They occupy space.\n\nCOMMON 3D SHAPES:\n- Cuboid: 6 rectangular faces, 12 edges, 8 vertices (e.g., brick, book)\n- Cube: Special cuboid with all faces as equal squares (e.g., dice)\n- Cylinder: 2 circular faces + 1 curved surface (e.g., can, pipe)\n- Cone: 1 circular face + 1 curved surface + 1 vertex (e.g., ice cream cone)\n- Sphere: Completely curved surface, no edges, no vertices (e.g., ball)\n- Prism: Two identical polygon faces connected by rectangles\n- Pyramid: A polygon base with triangular faces meeting at a point\n\nEULER'S FORMULA FOR POLYHEDRA:\nF + V - E = 2\nwhere F = Faces, V = Vertices, E = Edges\n\nINTUITION: 2D shapes are flat (drawn on paper). 3D shapes are solid (exist in real world). A 2D shape is like a shadow of a 3D shape.\n\nFACE: A flat surface\nEDGE: Where two faces meet (a line segment)\nVERTEX: Where edges meet (a corner point)",
                    "formulas": ["Euler's Formula: F + V - E = 2", "Cube: 6 faces, 8 vertices, 12 edges", "Cuboid: 6 faces, 8 vertices, 12 edges", "Cylinder: 2 flat faces + 1 curved, 0 vertices"],
                    "examples": ["Cube: F=6, V=8, E=12 → 6+8-12 = 2 ✓", "Triangular prism: F=5, V=6, E=9 → 5+6-9 = 2 ✓", "A football is approximately a sphere"]
                }
            ]
        },
        {
            "id": "6-6",
            "title": "Integers",
            "description": "Introduction to negative numbers, number line, addition and subtraction of integers",
            "concepts": [
                {
                    "title": "Understanding Integers",
                    "explanation": "DEFINITION: Integers are the set of whole numbers and their negatives.\nZ = {..., -3, -2, -1, 0, 1, 2, 3, ...}\n\nWHY DO WE NEED NEGATIVE NUMBERS?\n- Temperature: -5°C means 5 degrees below zero\n- Debt: If you owe Rs 100, your balance is -100\n- Altitude: Below sea level is negative (Dead Sea: -430m)\n- Floors: Basement levels are B1, B2 → -1, -2\n\nNUMBER LINE REPRESENTATION:\n- Positive integers are to the RIGHT of 0\n- Negative integers are to the LEFT of 0\n- 0 is neither positive nor negative\n- Every positive integer has a corresponding negative integer (called opposite or additive inverse)\n\nORDERING INTEGERS:\n- On a number line, the number to the RIGHT is always greater\n- Every positive integer > 0 > every negative integer\n- -1 > -2 > -3 (closer to 0 means greater for negatives)\n\nABSOLUTE VALUE: |a| = distance of a from 0 on the number line\n|5| = 5, |-5| = 5, |0| = 0",
                    "formulas": ["Z = {..., -3, -2, -1, 0, 1, 2, 3, ...}", "Opposite of a = -a", "|a| = distance from 0", "a + (-a) = 0"],
                    "examples": ["-7 < -3 < 0 < 2 < 5 (ordering on number line)", "Opposite of 8 is -8, opposite of -3 is 3", "|-15| = 15, |15| = 15 (same absolute value)"]
                },
                {
                    "title": "Operations on Integers",
                    "explanation": "ADDITION OF INTEGERS:\nRules:\n1. Same sign: Add the absolute values, keep the common sign\n   (+5) + (+3) = +8\n   (-5) + (-3) = -8\n2. Different signs: Subtract smaller absolute value from larger, keep sign of the larger absolute value\n   (+5) + (-3) = +2\n   (-5) + (+3) = -2\n\nINTUITION: Think of positive as 'earning' and negative as 'spending'.\nIf you earn Rs 500 (+500) and spend Rs 300 (-300), you have +200.\n\nSUBTRACTION OF INTEGERS:\nTo subtract an integer, ADD its opposite (additive inverse).\na - b = a + (-b)\na - (-b) = a + b\n\nINTUITION: Subtracting a negative is like removing a debt — it makes you richer! 'Double negative = positive'\n\nPROPERTIES:\n- Closure: Integers are closed under addition and subtraction\n- Commutative: a + b = b + a (addition only)\n- Associative: (a+b)+c = a+(b+c) (addition only)\n- Additive identity: a + 0 = a\n- Additive inverse: a + (-a) = 0",
                    "formulas": ["Same signs: add, keep sign", "Different signs: subtract, keep sign of larger |value|", "a - b = a + (-b)", "a - (-b) = a + b"],
                    "examples": ["(-7) + (-5) = -12 (same sign, add)", "(-9) + 4 = -5 (different sign, 9-4=5, larger is negative)", "5 - (-3) = 5 + 3 = 8 (subtracting negative = adding)", "(-3) - (-8) = -3 + 8 = 5"]
                }
            ]
        },
        {
            "id": "6-7",
            "title": "Fractions",
            "description": "Understanding fractions, types, equivalent fractions, comparison, addition and subtraction",
            "concepts": [
                {
                    "title": "Understanding Fractions",
                    "explanation": "DEFINITION: A fraction represents a part of a whole. Written as a/b where:\n- a = numerator (number of parts taken)\n- b = denominator (total equal parts the whole is divided into)\n- b ≠ 0 (denominator can never be zero)\n\nINTUITION: If you cut a pizza into 8 equal slices and eat 3, you ate 3/8 of the pizza.\n\nTYPES OF FRACTIONS:\n1. Proper fraction: numerator < denominator (value < 1). Example: 3/4\n2. Improper fraction: numerator ≥ denominator (value ≥ 1). Example: 7/4\n3. Mixed fraction: A whole number + proper fraction. Example: 1¾\n4. Unit fraction: numerator = 1. Example: 1/5\n5. Like fractions: Same denominator. Example: 2/7, 5/7\n6. Unlike fractions: Different denominators. Example: 1/3, 2/5\n\nCONVERSIONS:\n- Mixed to Improper: a(b/c) = (a×c + b)/c\n- Improper to Mixed: Divide numerator by denominator. Quotient = whole part, Remainder = numerator of fraction part.\n\nFRACTION ON NUMBER LINE:\nEvery fraction has a definite position on the number line. For example, 1/2 is exactly halfway between 0 and 1.",
                    "formulas": ["Fraction = Numerator/Denominator", "Mixed to Improper: a(b/c) = (ac+b)/c", "Improper to Mixed: divide, quotient + remainder/divisor"],
                    "examples": ["3/4 is proper (3<4), 5/3 is improper (5>3)", "2¾ = (2×4+3)/4 = 11/4", "11/4 → 11÷4 = 2 remainder 3, so 2¾"]
                },
                {
                    "title": "Equivalent Fractions and Comparison",
                    "explanation": "EQUIVALENT FRACTIONS:\nFractions that represent the same value. You get equivalent fractions by multiplying or dividing both numerator and denominator by the SAME non-zero number.\n\n1/2 = 2/4 = 3/6 = 4/8 = 5/10 = ...\n\nSIMPLEST FORM:\nA fraction is in simplest form when HCF(numerator, denominator) = 1.\nTo simplify: divide both by their HCF.\n12/18 → HCF(12,18)=6 → 12÷6/18÷6 = 2/3\n\nCOMPARING FRACTIONS:\n1. Like fractions (same denominator): Compare numerators directly.\n   3/7 < 5/7 (because 3 < 5)\n\n2. Unlike fractions: Convert to like fractions using LCM of denominators.\n   Compare 2/3 and 3/5:\n   LCM(3,5) = 15\n   2/3 = 10/15, 3/5 = 9/15\n   10/15 > 9/15, so 2/3 > 3/5\n\n3. Cross multiplication shortcut: Compare a/b and c/d\n   If ad > bc, then a/b > c/d\n\nINTUITION: For unit fractions (numerator = 1), the one with SMALLER denominator is LARGER.\n1/2 > 1/3 > 1/4 > 1/5 (more pieces = smaller each piece)",
                    "formulas": ["Equivalent: a/b = (a×n)/(b×n)", "Simplest form: divide by HCF", "Cross multiply: a/b vs c/d → compare ad with bc"],
                    "examples": ["3/5 = 6/10 = 9/15 = 12/20 (all equivalent)", "Simplify 24/36: HCF=12, so 24/36 = 2/3", "Compare 4/7 and 3/5: 4×5=20, 3×7=21 → 20<21 → 4/7 < 3/5"]
                },
                {
                    "title": "Addition and Subtraction of Fractions",
                    "explanation": "LIKE FRACTIONS (same denominator):\nAdd/subtract numerators, keep denominator same.\na/c + b/c = (a+b)/c\na/c - b/c = (a-b)/c\n\nUNLIKE FRACTIONS (different denominators):\n1. Find LCM of denominators\n2. Convert to equivalent fractions with LCM as denominator\n3. Add/subtract the numerators\n\nMIXED FRACTIONS:\nMethod 1: Convert to improper fractions, then add/subtract\nMethod 2: Add whole parts and fraction parts separately\n\nINTUITION: You can only add fractions directly when they have the same denominator — just like you can only add apples to apples. Converting to like fractions is like converting different currencies to the same currency before adding.",
                    "formulas": ["Like: a/c ± b/c = (a±b)/c", "Unlike: find LCM, convert, then add/subtract", "a/b + c/d = (ad + bc)/bd"],
                    "examples": ["3/8 + 2/8 = 5/8 (like fractions)", "1/3 + 1/4 = 4/12 + 3/12 = 7/12 (LCM of 3,4 = 12)", "2½ + 1¾ = 5/2 + 7/4 = 10/4 + 7/4 = 17/4 = 4¼"]
                }
            ]
        },
        {
            "id": "6-8",
            "title": "Decimals",
            "description": "Decimal fractions, place value in decimals, comparison, addition, subtraction",
            "concepts": [
                {
                    "title": "Understanding Decimals",
                    "explanation": "DEFINITION: A decimal number is another way to represent fractions, especially those with denominators that are powers of 10 (10, 100, 1000, ...).\n\nThe decimal point separates the whole number part from the fractional part.\n\nPLACE VALUE AFTER DECIMAL:\n- First place: Tenths (1/10 = 0.1)\n- Second place: Hundredths (1/100 = 0.01)\n- Third place: Thousandths (1/1000 = 0.001)\n\nCONVERTING FRACTIONS TO DECIMALS:\n- 1/2 = 5/10 = 0.5\n- 1/4 = 25/100 = 0.25\n- 3/5 = 6/10 = 0.6\n\nCONVERTING DECIMALS TO FRACTIONS:\n0.35 = 35/100 = 7/20\n\nINTUITION: Decimals extend the place value system to the RIGHT of the ones place, just as whole numbers extend to the LEFT. Each position is 1/10 of the one to its left.\n\nCOMPARING DECIMALS:\n1. Compare whole number parts first\n2. If equal, compare tenths\n3. If equal, compare hundredths, and so on\n\nNote: 0.5 = 0.50 = 0.500 (trailing zeros don't change value)",
                    "formulas": ["Tenths = first decimal place (0.1)", "Hundredths = second decimal place (0.01)", "Thousandths = third decimal place (0.001)", "0.5 = 5/10 = 1/2"],
                    "examples": ["3.75 = 3 + 7/10 + 5/100 = 3 + 75/100", "Compare 4.56 and 4.509: 4=4, 5=5, 6>0 → 4.56 > 4.509", "Convert 7/8 to decimal: 7÷8 = 0.875"]
                },
                {
                    "title": "Operations on Decimals",
                    "explanation": "ADDITION OF DECIMALS:\n1. Write numbers one below the other, aligning decimal points\n2. Add zeros to make equal decimal places if needed\n3. Add as usual, place decimal in the answer directly below\n\nSUBTRACTION OF DECIMALS:\nSame process as addition, but subtract instead.\n\nAPPLICATIONS:\n- Money: Rs 25.50 + Rs 13.75 = Rs 39.25\n- Measurement: 3.5 m + 2.75 m = 6.25 m\n- Weight: 5.2 kg - 1.75 kg = 3.45 kg\n\nINTUITION: Adding decimals is just like adding whole numbers — you just need to keep the decimal points aligned so that tenths add to tenths, hundredths to hundredths, etc.\n\nCONVERTING UNITS WITH DECIMALS:\n- 1 cm = 0.01 m\n- 1 mm = 0.1 cm = 0.001 m\n- 1 g = 0.001 kg\n- 1 paise = Rs 0.01",
                    "formulas": ["Align decimal points vertically", "Fill with trailing zeros if needed", "1 cm = 0.01 m", "1 g = 0.001 kg"],
                    "examples": ["23.54 + 8.7 = 23.54 + 08.70 = 32.24", "50.00 - 27.85 = 22.15", "3 m 45 cm = 3.45 m, 2 km 350 m = 2.350 km"]
                }
            ]
        },
        {
            "id": "6-9",
            "title": "Data Handling",
            "description": "Collection and organization of data, pictographs, bar graphs",
            "concepts": [
                {
                    "title": "Data Collection and Organization",
                    "explanation": "DEFINITION: Data is a collection of numbers or facts gathered for information.\n\nTYPES OF DATA:\n- Raw data: Unorganized data as collected\n- Organized data: Data arranged in a meaningful way\n\nFREQUENCY: The number of times a value occurs in the data.\nFREQUENCY TABLE: A table showing each value and its frequency.\n\nTALLY MARKS: A way to count frequencies using groups of 5.\n| = 1, || = 2, ||| = 3, |||| = 4, ⦀ = 5 (four vertical with one diagonal)\n\nPICTOGRAPH: Data represented using pictures/symbols.\n- Each symbol represents a fixed number of items\n- A key/legend explains what each symbol represents\n\nBAR GRAPH: Data represented using rectangular bars.\n- All bars have equal width\n- Height of bar = value it represents\n- Equal gaps between bars\n- Bars can be vertical or horizontal\n\nINTUITION: Data by itself is just numbers. When organized and visualized through graphs, it tells a story and helps us make decisions.",
                    "formulas": ["Frequency = number of times a value occurs", "Pictograph: count symbols × value per symbol", "Bar graph: height of bar = data value"],
                    "examples": ["If key says 1 symbol = 5 cars, then 3 symbols = 15 cars", "In a bar graph, the tallest bar represents the highest value", "Data: 3,5,3,7,5,3,7,3 → Frequency of 3 is 4, 5 is 2, 7 is 2"]
                }
            ]
        },
        {
            "id": "6-10",
            "title": "Mensuration",
            "description": "Perimeter and area of rectangles, squares, triangles, and irregular shapes",
            "concepts": [
                {
                    "title": "Perimeter",
                    "explanation": "DEFINITION: Perimeter is the total length of the boundary of a closed figure. It is the distance around the outside of a shape.\n\nINTUITION: If you walk along the boundary of a field and come back to where you started, the total distance you walked is the perimeter.\n\nFORMULAS:\n- Rectangle: P = 2(l + b) where l = length, b = breadth\n- Square: P = 4s where s = side\n- Triangle: P = a + b + c (sum of all sides)\n- Regular polygon with n sides: P = n × side length\n\nUNITS: cm, m, km (linear units)\n\nAPPLICATIONS:\n- Fencing a garden = perimeter\n- Border/frame around a photo = perimeter\n- Track for running = perimeter",
                    "formulas": ["Rectangle: P = 2(l + b)", "Square: P = 4s", "Triangle: P = a + b + c", "Regular polygon: P = n × s"],
                    "examples": ["Rectangle 12m × 8m: P = 2(12+8) = 40m", "Square with side 7cm: P = 4×7 = 28cm", "Equilateral triangle side 5cm: P = 3×5 = 15cm"]
                },
                {
                    "title": "Area",
                    "explanation": "DEFINITION: Area is the amount of surface enclosed by a closed figure. It measures the 'space inside' a shape.\n\nINTUITION: If you want to cover a floor with tiles, you need to know the area. If you want to fence it, you need the perimeter.\n\nFORMULAS:\n- Rectangle: A = l × b\n- Square: A = s × s = s²\n- Triangle (right-angled): A = ½ × base × height\n\nUNITS: cm², m², km² (square units)\n\nCOUNTING METHOD: For irregular shapes on graph paper, count the number of complete squares, half squares, and more-than-half squares enclosed.\n- Complete squares: count as 1\n- More than half: count as 1\n- Exactly half: count as ½\n- Less than half: count as 0\n\nRELATIONSHIP BETWEEN PERIMETER AND AREA:\nTwo shapes can have the same perimeter but different areas (and vice versa). A square has the maximum area for a given perimeter among rectangles.",
                    "formulas": ["Rectangle: A = l × b", "Square: A = s²", "Right triangle: A = ½ × b × h", "Units: square units (cm², m²)"],
                    "examples": ["Rectangle 10m × 6m: A = 60 m²", "Square side 9cm: A = 81 cm²", "Room 5m × 4m: Area = 20 m², cost at Rs50/m² = Rs1000", "Same P=20cm: Square 5×5=25cm² vs Rectangle 9×1=9cm² → square has more area"]
                }
            ]
        },
        {
            "id": "6-11",
            "title": "Algebra",
            "description": "Introduction to variables, expressions, equations, and their use in formulas",
            "concepts": [
                {
                    "title": "Variables and Expressions",
                    "explanation": "DEFINITION:\n- Variable: A letter (like x, y, n) that represents an unknown or changing value.\n- Constant: A fixed value that doesn't change (like 5, -3, π).\n- Algebraic Expression: A combination of variables, constants, and operations (+, -, ×, ÷).\n\nWHY VARIABLES?\nInstead of saying 'a number plus 5', we write 'x + 5'. This lets us work with unknown values and create general rules that work for ALL numbers.\n\nEXAMPLES OF EXPRESSIONS:\n- x + 3 (a number plus 3)\n- 2n (twice a number)\n- 3x + 5 (three times a number plus 5)\n- n/2 - 7 (half a number minus 7)\n\nFORMING EXPRESSIONS FROM STATEMENTS:\n- 'Ravi's age after 5 years' → if present age = x, then x + 5\n- 'Cost of n pens at Rs 10 each' → 10n\n- 'Perimeter of square with side s' → 4s\n\nINTUITION: A variable is like a box that can hold any number. When we write x + 5, we mean 'whatever number is in the box, add 5 to it'.",
                    "formulas": ["Variable: letter representing unknown value", "Expression: combination of variables, constants, operations", "2n means 2 × n", "x² means x × x"],
                    "examples": ["If x = 3: 2x + 5 = 2(3) + 5 = 11", "Perimeter of rectangle: 2(l + b) — l and b are variables", "'Sum of a number and 7' → x + 7", "Pattern: 2,5,8,11,... → nth term = 3n - 1"]
                },
                {
                    "title": "Equations",
                    "explanation": "DEFINITION: An equation is a statement of equality between two expressions. It has an '=' sign.\n\nExamples: x + 3 = 7, 2n = 10, 3y - 5 = 16\n\nAn equation has:\n- LHS (Left Hand Side)\n- RHS (Right Hand Side)\n- The '=' sign says LHS equals RHS\n\nSOLUTION OF AN EQUATION:\nThe value of the variable that makes the equation true.\nFor x + 3 = 7: x = 4 is the solution (because 4 + 3 = 7)\n\nMETHODS TO SOLVE:\n1. Trial and Error: Try different values until the equation is satisfied\n2. Balancing Method: Whatever you do to one side, do the same to the other side\n   x + 3 = 7\n   x + 3 - 3 = 7 - 3 (subtract 3 from both sides)\n   x = 4\n\nINTUITION: Think of an equation like a balance scale. Both sides must weigh the same. To find the unknown, you remove/add equal weights from both sides until the variable is alone.\n\nIMPORTANT: An expression (like 2x + 5) is NOT an equation — it doesn't have '='.",
                    "formulas": ["Equation: LHS = RHS", "Solution: value that satisfies the equation", "Balancing: do same operation to both sides"],
                    "examples": ["x + 5 = 12 → x = 12 - 5 = 7", "3n = 21 → n = 21/3 = 7", "2x - 1 = 9 → 2x = 10 → x = 5", "Verify: if x=5, 2(5)-1 = 10-1 = 9 ✓"]
                }
            ]
        },
        {
            "id": "6-12",
            "title": "Ratio and Proportion",
            "description": "Comparing quantities using ratios, equivalent ratios, proportion, unitary method",
            "concepts": [
                {
                    "title": "Ratio",
                    "explanation": "DEFINITION: A ratio is a comparison of two quantities of the SAME kind by division. The ratio of a to b is written as a:b or a/b.\n\nIMPORTANT POINTS:\n1. Both quantities must be in the SAME unit\n2. Order matters: a:b ≠ b:a (unless a = b)\n3. A ratio has no unit (it's just a comparison)\n4. A ratio can be simplified by dividing both terms by their HCF\n\nEQUIVALENT RATIOS:\nJust like equivalent fractions, multiplying/dividing both terms by the same number gives equivalent ratios.\n2:3 = 4:6 = 6:9 = 8:12\n\nSIMPLEST FORM:\nA ratio a:b is in simplest form when HCF(a,b) = 1.\n12:18 → HCF = 6 → 2:3\n\nINTUITION: A ratio tells you 'for every a of one thing, there are b of another.' If boys:girls = 3:2, it means for every 3 boys, there are 2 girls.\n\nCOMPARING RATIOS:\nConvert to fractions, make denominators equal, then compare.\nOr convert to decimal form.",
                    "formulas": ["Ratio a:b = a/b", "Simplify by dividing by HCF", "a:b = (a×n):(b×n) (equivalent ratio)", "Both quantities must be in same units"],
                    "examples": ["Ratio of 2m to 50cm: Convert → 200cm:50cm = 4:1", "Simplify 24:36 → HCF=12 → 2:3", "If ratio of boys to total is 3:5, and total = 40, boys = (3/5)×40 = 24"]
                },
                {
                    "title": "Proportion and Unitary Method",
                    "explanation": "DEFINITION: A proportion is a statement that two ratios are equal.\na:b = c:d or a/b = c/d\nRead as 'a is to b as c is to d'\n\nThe four numbers a, b, c, d are in proportion.\n- a, d are called extremes\n- b, c are called means\n\nTEST FOR PROPORTION:\na:b :: c:d if and only if a × d = b × c (product of extremes = product of means)\n\nUNITARY METHOD:\nA method of solving problems by first finding the value of ONE unit, then finding the value of the required number of units.\n\nSteps:\n1. Find the value/cost of 1 unit\n2. Multiply by the required number of units\n\nINTUITION: The unitary method works because of direct proportion — if you double the quantity, you double the cost. Finding the cost of 1 item is the 'bridge' to find the cost of any number of items.\n\nDIRECT PROPORTION: When one quantity increases, the other also increases in the same ratio.",
                    "formulas": ["a:b :: c:d ↔ ad = bc", "Product of extremes = Product of means", "Unitary: value of 1 unit = total value / number of units", "Value of n units = value of 1 unit × n"],
                    "examples": ["Are 2:3 and 4:6 in proportion? 2×6=12, 3×4=12 → Yes!", "If 5 books cost Rs 150, cost of 1 book = 150/5 = Rs 30, cost of 8 books = 30×8 = Rs 240", "A car travels 240km in 4 hours. Speed = 240/4 = 60 km/h. In 7 hours: 60×7 = 420 km"]
                }
            ]
        },
        {
            "id": "6-13",
            "title": "Symmetry",
            "description": "Line symmetry, lines of symmetry in regular shapes, reflection",
            "concepts": [
                {
                    "title": "Line Symmetry and Reflection",
                    "explanation": "DEFINITION: A figure has line symmetry if there is a line that divides it into two identical halves that are mirror images of each other. This line is called the LINE OF SYMMETRY or AXIS OF SYMMETRY.\n\nINTUITION: If you fold the figure along the line of symmetry, the two halves overlap exactly.\n\nLINES OF SYMMETRY IN COMMON SHAPES:\n- Isosceles triangle: 1 line of symmetry\n- Equilateral triangle: 3 lines of symmetry\n- Rectangle: 2 lines of symmetry\n- Square: 4 lines of symmetry\n- Circle: Infinite lines of symmetry (every diameter)\n- Regular polygon with n sides: n lines of symmetry\n- Scalene triangle: 0 lines of symmetry\n- Parallelogram (non-rectangular): 0 lines of symmetry\n\nREFLECTION SYMMETRY:\nThe image seen in a mirror is a reflection. A line of symmetry acts like a mirror.\n\nSYMMETRY IN NATURE: Butterfly wings, human face, leaves, snowflakes.\nSYMMETRY IN LETTERS: A, H, M, O, T, U, V, W, X, Y have vertical symmetry. B, C, D, E, K have horizontal symmetry. H, I, O, X have both.\n\nIMPORTANT: A figure can have multiple lines of symmetry.",
                    "formulas": ["Equilateral triangle: 3 lines", "Square: 4 lines", "Rectangle: 2 lines", "Circle: infinite lines", "Regular n-gon: n lines"],
                    "examples": ["Letter A has 1 vertical line of symmetry", "Square has 4: 2 through midpoints of opposite sides + 2 along diagonals", "The word 'BOOK' has a horizontal line of symmetry"]
                }
            ]
        },
        {
            "id": "6-14",
            "title": "Practical Geometry",
            "description": "Constructions using ruler, compass, protractor — line segments, angles, perpendiculars, circles",
            "concepts": [
                {
                    "title": "Basic Constructions",
                    "explanation": "TOOLS:\n1. Ruler: For measuring and drawing straight lines\n2. Compass: For drawing circles and arcs, transferring lengths\n3. Protractor: For measuring and constructing angles\n4. Set squares: For drawing perpendicular and parallel lines\n5. Divider: For measuring and comparing lengths\n\nCONSTRUCTIONS COVERED:\n\n1. DRAWING A LINE SEGMENT OF GIVEN LENGTH:\n   - Using ruler: Mark two points at required distance\n   - Using compass: Open compass to required length on ruler, draw arc\n\n2. CONSTRUCTING A COPY OF A LINE SEGMENT:\n   - Use compass to measure the original segment\n   - Transfer this measurement to new position\n\n3. DRAWING PERPENDICULAR TO A LINE:\n   - At a point ON the line: Using compass, create arcs on both sides, then arc from those points to find perpendicular point\n   - From a point NOT on the line: Similar arc construction\n\n4. CONSTRUCTING ANGLES:\n   - Using protractor: Place center at vertex, mark required angle\n   - 60° using compass: Draw arc, same radius arc from point on first arc\n   - 120° = 2 × 60°\n   - 90° = bisect 180° (or use perpendicular construction)\n   - 30° = bisect 60°\n   - 45° = bisect 90°\n\n5. BISECTING AN ANGLE:\n   - Draw arcs from vertex to cut both arms\n   - From these intersection points, draw equal arcs to meet\n   - Join vertex to meeting point = angle bisector\n\n6. PERPENDICULAR BISECTOR OF A SEGMENT:\n   - Open compass to more than half the segment length\n   - Draw arcs from both endpoints\n   - Line through intersection points = perpendicular bisector",
                    "formulas": ["60° = equilateral triangle angle (compass construction)", "90° = perpendicular", "Bisect = divide into 2 equal parts", "Perpendicular bisector: passes through midpoint at 90°"],
                    "examples": ["To construct 75°: construct 60° + bisect the remaining 30° (60° + 15° = 75°)", "To construct 105°: construct 90° + bisect 30° above (90° + 15° = 105°)", "To construct 135°: construct 90° + 45° (or 180° - 45°)"]
                }
            ]
        }
    ]
}

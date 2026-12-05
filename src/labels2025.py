# -*- coding: utf-8 -*-
"""Hand-assigned subject for every question in the 2025 memory-based shift papers.

collegedunia's 2025 PDFs carry no section headings and the questions are not always
grouped by subject, so these were read and labelled one at a time.  The key is a
distinctive fragment of the question stem (matched case-insensitively against the
question block), NOT the question number - the numbering in the *solutions* files
drifts where a multi-step solution gets picked up as a new numbered item.

P = Physics  C = Chemistry  M = Mathematics  E = English-Proficiency  L = Logical-Reasoning
X = not a BITSAT subject (collegedunia noise) - excluded from the subject folders.
"""

SUB = {"P":"Physics","C":"Chemistry","M":"Mathematics",
       "E":"English-Proficiency","L":"Logical-Reasoning","X":None}

# (month, day, shift) -> [(subject-code, stem fragment), ...] in paper order
LABELS = {
(5,26,1): [
 ("M","find ⃗a · (⃗b ×"), ("L","GIFT"), ("M","angles of depression to two points"),
 ("M","Maximize z = 3x + 4y"), ("M","sum of the series 1 + 3 + 5"),
 ("M","find p⃗ · (⃗q ×"), ("L","BITS"), ("M","Maximize z = 5x + 2y"),
 ("M","50 m tall building"), ("P","projectile is launched"),
 ("P","raise the temperature of 2 kg of water from 25"),
 ("C","electronic configuration of Cr"), ("C","rate law is found to be"),
 ("C","equilibrium constant Kc"), ("C","electrolysis of molten NaCl"),
],
(5,26,2): [
 ("P","distance traveled in"), ("P","opposite corners of a cube"),
 ("P","de-Broglie wavelength of an electron accelerated"),
 ("P","frequency of an incident photon is doubled"),
 ("C","phenol reacts with bromine water"), ("C","coordination number of the central metal"),
 ("C","mass of urea"), ("C","noble gases has the lowest boiling point"),
 ("M","are coplanar"), ("M","e x (sin x + cos x)"),
 ("M","roots of the equation x 2 − 5x + 6"), ("M","area bounded by the curve y = x 2"),
],
(5,27,2): [
 ("M","determinant of the adjoint"), ("M","sin−1 (2x"), ("M","then dy dx"),
 ("M","x2 + 4x + k = 0 are real and equal"), ("M","f (x) = x2 + 3x"),
 ("M","slope of the line passing through the points (1, 2)"),
 ("P","covers a distance of 40 m in 4 seconds"), ("P","force of 10 N displaces a body"),
 ("P","block of mass 5 kg is placed on a rough"), ("P","Three resistors of 2"),
 ("C","moles are present in 22 g of carbon dioxide"),
 ("C","highest electronegativity"), ("C","linear shape"),
 ("C","strong acid"), ("C","is an alkene"),
],
(5,28,1): [
 ("M","xex dx"), ("M","circle passing through the points (1,2), (4,3)"),
 ("M","x2 +1 dx"), ("M","distance between the points (2,"),
 ("M","tan A + cot A = 2"), ("M","first 20 terms of the arithmetic progression 7, 10, 13"),
 ("P","How much work is required to sto"), ("P","current of 3 A flows through a resistor"),
 ("P","accelerates uniformly at 4 m/s"), ("P","Two charges of +3"),
 ("C","combust 1 mole of propane"), ("C","highest electronegativity"),
 ("C","enthalpy change"), ("C","highest bond angle"), ("C","IUPAC name of the compound"),
 ("E","Candid"), ("E","did not knew"), ("E","Despite of being tired"), ("E","Benevolent"),
],
(5,28,2): [
 ("M","x2 − 5x + k = 0 has equal roots"), ("M","Sn = 3n2 + 5n"),
 ("M","first quadrant, find cos"), ("M","BINARY"),
 ("M","circle which passes through the points (1, 2)"),
 ("M","tangent to the curve y = x3 − 3x + 1"), ("M","Two dice are rolled"),
 ("M","log2 (x − 1)"), ("M","det(A) = 7"), ("M","infinite geometric series"),
 ("P","projected vertically upward with an initial velocity of 20"),
 ("P","raise the temperature of 2 kg of water from 20"),
 ("P","resistor of resistance 10"), ("P","30 cm in front of a convex lens"),
 ("C","rate constant k of a reaction doubles"),
 ("C","de Broglie wavelength of an electron moving with velocity 6"),
 ("C","trigonal planar shape"),
 ("E","Eloquent"), ("E","Neither the manager"), ("E","Climate change is one of the biggest"),
 ("E","Benevolent"), ("E","beautiful speech"), ("E","Each of the stude"),
],
(5,29,1): [
 ("M","is double the other"), ("M","Evaluate the integral"),
 ("M","angle θ between"), ("M","locus of z"), ("M","first 6 natural number"),
 ("M","log2 (x2 − 5x + 6)"), ("M","then the value of A is"),
 ("M","tan A + tan B + tan C"),
 ("P","uniformly charged ring of radius R"), ("P","400 nm falls on a metal with work function"),
 ("P","disc of moment of inertia"), ("P","damped harmonic oscillator"),
 ("P","adiabatic expansion from volume V to 2V"),
 ("C","buffer solution is prepared"), ("C","linkage isomerism"),
 ("C","electrophilic substitution most"), ("C","first-order reaction is 25% complete"),
 ("E","esoteric"), ("E","Hardly had he entered"), ("E","initially met with"),
 ("E","throw in the towel"), ("E","Rearrange the following parts"),
],
(5,29,2): [
 ("M","Evaluate the integral:"), ("M","distance from the point (3,"),
 ("M","domain of f (x)"), ("M","Evaluate the sum"), ("M","minimum value of f (x)"),
 ("M","Let vectors a, b, c"), ("M","5 red balls and 4 green balls"), ("M","Evaluate:"),
 ("P","force F (x) = 6x2"), ("P","Carnot engine"),
 ("P","400 nm falls on a metal surface"), ("P","Two capacitors C1"),
 ("P","proton enters a uniform magnetic field"),
 ("C","0.01 M solution of a weak acid"), ("C","geometrical isomers"),
 ("C","standard electrode potential"), ("C","acidic character of the oxides"),
 ("C","first-order reaction is 25% complete"),
],
(5,30,1): [
 ("M","5th term of an AP"), ("M","sin2 30"), ("M","infinite geometric series"),
 ("M","sin 75"), ("M","Given the sets A"), ("M","area of a triangle with vertices"),
 ("P","frictionless incline"), ("P","4 Ω and 6 Ω, are connected in parallel"),
 ("P","work function of a metal is 2 eV"), ("P","2 kg object is moving with a velocity of 5"),
 ("C","moles of CO2 produced"), ("C","volume of CO2 gas at STP"),
 ("C","Al2 (SO4 )3"), ("C","empirical formula"),
],
(5,30,2): [
 ("M","x + x1 = 4"), ("M","equal intercepts"), ("M","tan θ + cot θ = 4"),
 ("M","y = ln(x2 + 1)"), ("M","a, b are roots of the equation"),
 ("M","triangle ABC"), ("M","f (x) = e2x sin x"),
 ("P","half-life of a radioactive substance is 4 hours"),
 ("P","fluid flows through a pipe"), ("P","escape velocity from the surface of a planet is 11.2"),
 ("P","Two identical charges q"), ("P","charged particle moves in a magnetic field"),
 ("C","How much water must be added"), ("C","10 g of C2 H6"),
 ("C","2 L container holds oxygen"), ("C","if initially 1 mole of N2"),
],
(6,22,1): [
 ("P","collides elastic"), ("M","5 red, 3 blue, and 2 green balls"),
 ("M","angle between the vectors a = (2, −1, 3)"), ("M","determinant of A2"),
],
(6,22,2): [
 ("P","radio wave travels in a medium"), ("P","concave mirror produces an image"),
 ("P","isobaric process"),
 ("C","rate of a reaction doubles"), ("C","1-bromopropane"),
 ("M","dot product of the vectors"), ("M","sin2 (x) dx"),
 ("M","5 red balls and 3 blue balls"), ("M","angle between the vectors a = (2, 3, 1)"),
 ("M","determinant of the matrix"),
],
(6,23,1): [
 ("P","uniformly charged spherical shell"), ("P","brought into thermal contact"),
 ("P","focal length of a lens in a compound lens"), ("P","de Broglie wavelength of an electron moving with a given"),
 ("C","alkene with bromine water"), ("C","hybridization of the central atom in SF"),
 ("C","oxidation state of chromium"), ("C","molecular geometry of the water molecule"),
 ("C","rate constant of a reaction with a given half-life"),
 ("X","primary key in a relational database"),
],
(6,23,2): [
 ("M","x2 +1 dx"), ("M","Solve the system of equations"),
 ("M","tangent to the curve y = x2"), ("M","area of a circle with diameter"),
 ("P","What is its kinetic energy"), ("P","unit of electric field"),
 ("P","series circuit"),
 ("C","IUPAC name of CH3 CH2 OH"), ("C","pH of a solution"),
 ("E","benevolent"), ("L","all roses are flowers"),
],
(6,24,1): [
 ("P","dust particle of mass"), ("P","eight liquid drops are combined"),
 ("P","simple pendulum performing small oscillations"),
 ("M","y = loge (x + e)"),
 ("P","supplies heat to a system at the rate of 1000 W"),
 ("M","y = loge (x + e)"),
 ("P","average number of degrees of freedom"),
 ("L","2, 6, 12, 20"), ("L","Pointing to a photograph"),
],
(6,24,2): [
 ("P","frictionless surface and a force of 20 N"), ("C","pH of a 0.01 M solution of HCl"),
 ("M","derivative of y = sin(x2 )"), ("P","equivalent resistance between points A and B"),
 ("C","IUPAC name of CH3 CH(OH)CH3"), ("P","time period of 2 s on Earth"),
 ("M","log10 (x2 ) = 2"), ("E","Candid"), ("L","CAT"),
 ("P","isothermal expansion from 2 L to 4 L"),
],
(6,25,1): [
 ("P","thrown vertically upward with a speed of 49"),
 ("P","escape velocity from the surface of a planet is ve"),
 ("C","Iodoform test"), ("C","colligative property"),
 ("M","real and equal, then"), ("M","determinant of A3"),
 ("E","keep her eyes ope"), ("L","All flowers are beautiful"), ("L","3, 6, 11, 18, 27"),
],
(6,25,2): [
 ("P","car accelerates from rest"), ("P","correct unit for electric charge"),
 ("C","greatest electronegativity"), ("M","value of sin 30"),
 ("P","significant figures"), ("C","electronic configuration for Oxygen"),
 ("P","scalar quantity"), ("M","slope of the line"),
 ("C","is a non-metal"), ("M","roots of the equation x2 + 5x + 6"),
],
(6,26,2): [
 ("P","circular path of radius 2 m"), ("P","capacitor of capacitance 5"),
 ("C","highest rate of diffusion"), ("C","pH of a 0.01 M solution of HCl"),
 ("M","real and distinct"), ("M","sin x cos x dx"),
 ("P","velocity of 10 m/s"), ("C","highest electronegativity"),
 ("M","sin θ + cos θ"), ("P","simple pendulum of length 1 m"),
 ("C","2SO2 + O2"), ("M","first 10 terms of the arithmetic progression"),
 ("E","Candid"), ("M","an = an−1 + an−2"),
],

(6,26,1): [
 ("P","coil of resistance 10"), ("P","Two identical bodies of mass 1 kg"),
 ("C","highest boiling point"), ("C","pH of a solution is 3"),
 ("M","2x2 − 5x + k = 0 are real and distinct"), ("M","log10 (x + 1) = 2"),
 ("P","circle of radius 2 m with a speed of 6"), ("P","convex lens has focal length 20 cm"),
 ("C","does not undergo hydrolysis"), ("C","oxidation state of chl"),
 ("M","first 30 terms of an arithmetic progression is 930"),
 ("M","sin θ + cos θ = 1"),
],
}

# collegedunia published some PDFs on the wrong article, or with a title that
# contradicts the article they sit on.  Checked question by question.
OVERRIDE = {
  # this file's own title says "June 25 Shift 2" but its twelve questions are
  # nothing like the real June 25 Shift 2 paper; it was published on the
  # june-26-shift-1 article, and that is what it is.
  "Solutions_BITSAT_f6c983e1d0f5737489643009de056c19.pdf": dict(month=6, day=26, shift=1),
  # published on the may-25-shift-1 article under a "Shift_2" filename; the
  # title inside both files says Shift 1, which is what the parser already took.
}

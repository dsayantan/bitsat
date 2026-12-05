# -*- coding: utf-8 -*-
"""BITSAT syllabus taxonomy, and the rules that put a past question in a chapter.

UNITS follows the official BITSAT syllabus (the annexure of the Information
Brochure): 18 Physics units, 15 Chemistry, 12 Mathematics, 4 English Proficiency,
2 Logical Reasoning.  A few official units are too coarse to revise from - the
whole of "Algebra" is one unit - so each is broken into CHAPTERS, and the
weightage is counted per chapter and rolled up to the unit.

CHAPTERS entries are  (subject, unit, chapter, regex)  and are tried IN ORDER,
first match wins, so put the specific rule above the general one.  Everything
the rules miss is labelled by hand in overrides.py.
"""

UNITS = {
"Physics": ["Units & Measurement","Kinematics","Newton's Laws of Motion","Impulse and Momentum",
    "Work and Energy","Rotational Motion","Gravitation","Mechanics of Solids and Fluids",
    "Oscillations","Waves","Heat and Thermodynamics","Electrostatics","Current Electricity",
    "Magnetic Effect of Current","Electromagnetic Induction","Optics","Modern Physics",
    "Electronic Devices"],
"Chemistry": ["States of Matter","Atomic Structure","Periodicity","Thermodynamics",
    "Physical and Chemical Equilibria","Electrochemistry","Chemical Kinetics","Surface Chemistry",
    "Hydrogen and s-block Elements","p-, d- and f-block Elements",
    "Principles of Organic Chemistry and Hydrocarbons","Stereochemistry",
    "Organic Compounds with Oxygen and Nitrogen","Biological, Industrial and Environmental Chemistry",
    "Theoretical Principles of Experimental Chemistry"],
"Mathematics": ["Algebra","Trigonometry","Two-dimensional Coordinate Geometry",
    "Three-dimensional Coordinate Geometry","Differential Calculus","Integral Calculus",
    "Ordinary Differential Equations","Probability","Vectors","Statistics","Linear Programming",
    "Mathematical Modelling"],
"English-Proficiency": ["Grammar","Vocabulary","Reading Comprehension","Composition"],
"Logical-Reasoning": ["Verbal Reasoning","Nonverbal Reasoning"],
}

# (subject, unit, chapter, regex) - order matters, first match wins
CHAPTERS = [
# ---------------------------------------------------------------- PHYSICS
("Physics","Modern Physics","Dual Nature & Photoelectric Effect",
 r"photoelectric|work function|stopping potential|threshold (frequency|wavelength)|de[- ]?broglie|photon"),
("Physics","Modern Physics","Atoms & Nuclei",
 r"bohr|hydrogen (atom|spectrum)|balmer|lyman|excitation energy|binding energy|mass defect|"
 r"radioactiv|half[- ]life|decay constant|nucle(us|ar|i|on)|fission|fusion|isotope.*mass|alpha particle"),
("Physics","Electronic Devices","Semiconductors & Logic Gates",
 r"semiconductor|forbidden energy gap|\bp-n\b|\bpn junction|zener|diode|transistor|logic gate|"
 r"\bnand\b|\bnor\b|rectifier|doping|intrinsic carrier|valence band|conduction band"),
("Physics","Optics","Wave Optics",
 r"interference|diffraction|polaris|polariz|young'?s double|fringe|huygen|coherent|"
 r"brewster|malus|path difference|wavefront"),
("Physics","Optics","Ray Optics & Optical Instruments",
 r"\blens\b|\blenses\b|mirror|refractive index|refraction|total internal reflection|prism|"
 r"focal length|magnif|microscope|telescope|dispersion|critical angle|image (is|at|formed|distance)|"
 r"objective|eyepiece|power of the? (lens|combination)"),
("Physics","Electromagnetic Induction","EMI, AC & EM Waves",
 r"induced (emf|current)|faraday|lenz|self[- ]?induct|mutual induct|inductor|inductance|"
 r"transformer|alternating current|\bac (circuit|source|voltage)|impedance|reactance|"
 r"resonant frequency|\blcr\b|\brms\b (current|voltage)|power factor|eddy current|"
 r"electromagnetic wave|displacement current|maxwell"),
("Physics","Magnetic Effect of Current","Magnetic Effect of Current & Magnetism",
 r"magnetic (field|flux|force|moment|dipole)|solenoid|toroid|biot|amp[eè]re'?s? (law|circuital)|"
 r"lorentz|cyclotron|galvanometer|current[- ]carrying (wire|conductor|loop)|"
 r"torque on (a|the) (coil|loop)|tesla|weber|magnetis|magnetiz|permeability"),
("Physics","Current Electricity","Current Electricity",
 r"resistor|resistance|resistivity|ohm'?s? law|kirchhoff|wheatstone|meter bridge|metre bridge|"
 r"potentiometer|\bemf\b|internal resistance|drift velocity|electric current|ammeter|voltmeter|"
 r"heat produced|joule'?s law|series circuit|parallel.*(resistor|resistance)|current flowing|"
 r"shunt|conductivity of a (wire|conductor)|\bcell\b.*\bcircuit"),
("Physics","Electrostatics","Electrostatics & Capacitors",
 r"electric field|electric potential|electric flux|capacitor|capacitance|dielectric|coulomb|"
 r"charge[sd]?\b.*(placed|apart|sphere|shell)|gauss'?s? law|dipole moment of|electrostatic|"
 r"equipotential|point charge|surface charge density|electric charge"),
("Physics","Heat and Thermodynamics","Thermodynamics & Kinetic Theory",
 r"adiabatic|isotherm|isobaric|isochoric|carnot|entropy|internal energy|first law of thermo|"
 r"second law of thermo|heat engine|efficiency of the (engine|cycle)|specific heat|calorimet|"
 r"latent heat|thermal (conductivity|expansion|equilibrium|contact)|ideal gas|kinetic theory|"
 r"degrees of freedom|rms speed|mean free path|\bstefan\b|wien|black ?body|"
 r"coefficient of (linear|volume|cubical) expansion|temperature.*(raise|rise|increase).*(heat|water)"),
("Physics","Waves","Waves & Sound",
 r"\bwave (equation|speed|travels|motion|number)|speed of sound|velocity of sound|doppler|beats|"
 r"resonance (column|tube)|standing wave|stationary wave|organ pipe|harmonic.*string|"
 r"fundamental frequency|wavelength of (the )?(sound|wave)|transverse wave|longitudinal wave"),
("Physics","Oscillations","Oscillations & SHM",
 r"simple harmonic|\bshm\b|oscillat|pendulum|damped|spring[- ]mass|spring constant|time period of"),
("Physics","Impulse and Momentum","Impulse, Momentum & Collisions",
 r"momentum|impulse|collision|collides|coefficient of restitution|recoil|"
 r"bullets? (per|are) |average force exerted"),
("Physics","Mechanics of Solids and Fluids","Mechanical Properties of Solids & Fluids",
 r"young'?s modulus|bulk modulus|modulus of rigidity|elastic(ity|ic limit)?\b(?! collision)|"
 r"stress|strain|"
 r"surface tension|viscosity|bernoulli|pascal|archimedes|buoyan|terminal velocity|"
 r"capillary|excess pressure|liquid drop|relative density|fluid|streamline|cross[- ]section.*pipe"),
("Physics","Gravitation","Gravitation",
 r"escape velocity|gravitational|orbital velocity|satellite|kepler|\bgravity\b.*(planet|earth)|"
 r"acceleration due to gravity at"),
("Physics","Rotational Motion","Rotational Motion",
 r"moment of inertia|angular (velocity|momentum|acceleration)|torque|rolling|"
 r"centre of mass|center of mass|radius of gyration|rotating (disc|disk|ring|rod)"),
("Physics","Work and Energy","Work, Energy and Power",
 r"work done|kinetic energy|potential energy|\bpower\b|work[- ]energy|conservation of energy"),
("Physics","Newton's Laws of Motion","Laws of Motion & Friction",
 r"friction|coefficient of friction|inclined plane|newton'?s (first|second|third|law)|tension in|"
 r"free body|\bwedge\b|banking|centripetal|pseudo force|\bnormal reaction"),
("Physics","Kinematics","Kinematics",
 r"projectile|velocity[- ]time|displacement.*time|accelerat\w+.*(rest|uniform|constant)|"
 r"thrown vertically|relative velocity|distance (travel|covered)|average (speed|velocity)|"
 r"position is given by|\bx\(t\)\s*=|nth second"),
("Physics","Units & Measurement","Units, Dimensions & Errors",
 r"significant figures|dimensional|dimensions of|vernier|screw gauge|least count|"
 r"percentage error|relative error|\berror in\b|order of magnitude|\bsi unit"),
# ---------------------------------------------------------------- CHEMISTRY
("Chemistry","Organic Compounds with Oxygen and Nitrogen","Biomolecules & Polymers",
 r"carbohydrate|glucose|fructose|sucrose|amino acid|protein|peptide|enzyme|vitamin|"
 r"nucleic acid|\bdna\b|\brna\b|polymer|nylon|bakelite|teflon|polythene|monomer|"
 r"glucaric|gluconic|saccharic|sorbose"),
("Chemistry","Organic Compounds with Oxygen and Nitrogen","Amines & Nitrogen Compounds",
 r"\bamine\b|amines|aniline|diazonium|nitro compound|sandmeyer|hoffmann|carbylamine|"
 r"gabriel|azo dye|\bamide\b"),
("Chemistry","Organic Compounds with Oxygen and Nitrogen","Aldehydes, Ketones & Carboxylic Acids",
 r"aldehyde|ketone|carboxylic|\bester\b|esterif|aldol|cannizzaro|iodoform|tollens|fehling|"
 r"acetic acid|formic acid|benzoic acid|clemmensen|wolff|\bacyl|acetophenone|benzaldehyde"),
("Chemistry","Organic Compounds with Oxygen and Nitrogen","Alcohols, Phenols & Ethers",
 r"alcohol|\bphenol|\bether\b|methanol|ethanol|propanol|butanol|glycol|"
 r"williamson|lucas (test|reagent)|\bch3\s?ch2\s?oh|\boh\b.*(group|substitut)"),
("Chemistry","Principles of Organic Chemistry and Hydrocarbons","Haloalkanes & Haloarenes",
 r"haloalkane|haloarene|chlorobenzene|bromopropane|\balkyl halide|\bsn1\b|\bsn2\b|"
 r"wurtz|grignard|\bc\s?-\s?x bond|bromoethane|chloroethane"),
("Chemistry","Principles of Organic Chemistry and Hydrocarbons","GOC, Hydrocarbons & Aromaticity",
 r"alkane|alkene|alkyne|benzene|aromatic|arene|markovnikov|saytzeff|electrophilic substitution|"
 r"nucleophilic substitution|carbocation|carbanion|free radical|inductive effect|resonance (effect|structure)|"
 r"hyperconjugation|iupac name|friedel|ozonolysis|\bc2h4\b|\bc2h6\b|\bc3h8\b|hydrocarbon|"
 r"degree of unsaturation|homolytic|heterolytic"),
("Chemistry","Stereochemistry","Stereochemistry & Isomerism",
 r"stereo|enantiomer|racemic|chiral|optical (isomer|activity|rotation)|geometrical isomer|"
 r"\bcis\b|\btrans\b|conformation|newman|\br/s\b|tautomer|structural isomer|isomerism|isomers"),
("Chemistry","Chemical Kinetics","Chemical Kinetics",
 r"rate (constant|law|of (the )?reaction|doubles)|order of (the )?reaction|molecularity|"
 r"activation energy|arrhenius|first[- ]order reaction|zero[- ]order|half[- ]life of.*reaction|"
 r"initial concentrations and corresponding rates"),
("Chemistry","Electrochemistry","Electrochemistry",
 r"electrochem|electrolysis|electrolytic|nernst|galvanic|voltaic|electrode potential|"
 r"\bemf of the cell|cell potential|faraday'?s? law|conductivity|molar conductance|"
 r"anode|cathode|salt bridge|\bzn2\+|\bcu2\+"),
("Chemistry","Physical and Chemical Equilibria","Equilibrium, Ionic Equilibrium & Solutions",
 r"equilibrium constant|le chatelier|\bkp\b|\bkc\b|\bph\b|p\s?h of|buffer|"
 r"solubility product|\bksp\b|common ion|dissociation constant|degree of dissociation|"
 r"hydrolysis|weak acid|strong acid|weak base|\bka\b|\bkb\b|molar solubility|ionic product|"
 r"colligative|raoult|osmotic|elevation of boiling|depression (in|of) freezing|van'?t hoff|"
 r"mola(l|r)ity|mole fraction|\bppm\b|normality|\bformality\b|dissolved in.*(water|solution)|"
 r"molal|concentration of.*solution"),
("Chemistry","Thermodynamics","Chemical Thermodynamics",
 r"enthalp|\bdelta h\b|\b∆h\b|\bgibbs\b|free energy|spontane|exothermic|endothermic|"
 r"hess'?s? law|bond (dissociation )?enthalpy|heat of (formation|combustion|neutralis)|"
 r"entropy change|calorific|intensive property|extensive property"),
("Chemistry","Surface Chemistry","Surface Chemistry & Colloids",
 r"adsorption|adsorb|colloid|\bsol\b|micelle|tyndall|freundlich|emulsion|coagulation|"
 r"peptization|catalys|brownian|detergent"),
("Chemistry","States of Matter","Mole Concept & Stoichiometry",
 r"\bmole[s]? of\b|\bmole concept|stoichiometr|limiting reagent|empirical formula|"
 r"molar mass|percentage (of|composition) (of|by)|grams? of .* (produced|required|combust)|"
 r"completely (burnt|combust)|law of (conservation|definite|multiple) proportion|"
 r"\bavogadro'?s? number|equivalent weight"),
("Chemistry","States of Matter","States of Matter & Solid State",
 r"ideal gas equation|van der waals|partial pressure|dalton'?s law|graham'?s law|diffusion|"
 r"critical temperature|compressibility factor|\bstp\b|boyle|charles|avogadro|"
 r"frenkel|schottky|unit cell|\bfcc\b|\bbcc\b|crystal lattice|packing (fraction|efficiency)|"
 r"antifluorite|coordination number of the (crystal|lattice)|boiling point|melting point|"
 r"vapour pressure|\bvolume.*at stp"),
("Chemistry","Atomic Structure","Atomic Structure & Chemical Bonding",
 r"electronic configuration|\borbital\b|quantum number|aufbau|hund|pauli|azimuthal|"
 r"\bhybrid(is|iz)ation|\bsp3\b|\bsp2\b|\bvsepr\b|lone pair|bond (order|angle|length)|"
 r"molecular geometry|shape of the molecule|linear shape|trigonal|tetrahedral|octahedral|"
 r"dipole moment|hydrogen bonding|sigma bond|\bpi bond|formal charge|bohr orbit radius|"
 r"magnetic moment|\bmot\b|molecular orbital|\bsf4\b|\bsf6\b|\bbf3\b|\bch4\b|\bh2o\b.*(molecule|shape)"),
("Chemistry","Periodicity","Periodic Table & Periodicity",
 r"periodic|periodicity|electronegativit|ionisation (energy|enthalpy)|ionization energy|"
 r"electron affinity|atomic (radius|size)|ionic radius|isoelectronic|screening effect|"
 r"shielding|effective nuclear charge|across the period|down the group"),
("Chemistry","p-, d- and f-block Elements","p-, d- and f-block Elements",
 r"\bp-block|\bd-block|\bf-block|transition (element|metal)|lanthan|actin(ide|oid)|"
 r"noble gas|halogen|interhalogen|oxoacid|\bxenon\b|\bsulphur|\bphosphor|nitrogen family|"
 r"spin only magnetic moment|coordination (compound|number|complex)|ligand|crystal field|"
 r"werner|linkage isomer|\bcomplex \[|quicklime|slaked lime|\bso2\b|\bso3\b|\bpo43|\bnh3\b|"
 r"\bkmno4|\bk2cr2o7|potassium ferrocyanide|oxidation state of (chromium|manganese|chlorine|nitrogen|sulphur)"),
("Chemistry","Hydrogen and s-block Elements","Hydrogen & s-block Elements",
 r"\bs-block|alkali metal|alkaline earth|\bh2o2\b|hydrogen peroxide|heavy water|hydride|"
 r"permanent hardness|temporary hardness|quicklime|slaked lime|plaster of paris|"
 r"washing soda|baking soda|\bcaco3|\bnaoh\b|\bcaso4"),
("Chemistry","Theoretical Principles of Experimental Chemistry","Practical & Analytical Chemistry",
 r"carius|kjeldahl|dumas|lassaigne|qualitative analysis|chromatograph|distillation|"
 r"immiscible liquids|crystallis|sublimation|titration|\bindicator\b|"
 r"detection of|estimation of|purification of"),
("Chemistry","Biological, Industrial and Environmental Chemistry","Everyday, Industrial & Environmental Chemistry",
 r"antidepressant|antibiotic|analgesic|antiseptic|drug|medicine|tranquil|"
 r"pollut|ozone layer|greenhouse|acid rain|smog|\bbod\b|\bcod\b|fertilis|fertiliz|"
 r"metallurg|\bore\b|froth flotation|calcination|roasting|blast furnace|extraction of"),
# ---------------------------------------------------------------- MATHEMATICS
("Mathematics","Probability","Probability",
 r"probability|\bdice\b|\bdie\b.*(roll|thrown)|balls? are drawn|at random|bayes|"
 r"binomial distribution|mutually exclusive|independent events|\bp\(a\b|\bp\(b\b"),
("Mathematics","Statistics","Statistics",
 r"mean deviation|standard deviation|\bvariance\b|median|\bmode of\b|"
 r"mean of (the )?(given |following )?data|arithmetic mean of the observations|frequency distribution"),
("Mathematics","Linear Programming","Linear Programming",
 r"linear programming|\blpp\b|maximi[sz]e z|minimi[sz]e z|objective function|feasible region|corner point"),
("Mathematics","Mathematical Modelling","Mathematical Logic & Modelling",
 r"boolean expression|\bnegation of\b|logically equivalent|truth table|"
 r"\bp ⇔\b|\bq ⇒\b|statement is a tautology|contrapositive of the statement"),
("Mathematics","Vectors","Vectors",
 r"vector|\bdot product|\bcross product|scalar (triple|product)|coplanar vectors|"
 r"unit vector|\bî\b|\bĵ\b|\bk̂\b|direction cosine|direction ratio|magnitude of the resultant"),
("Mathematics","Three-dimensional Coordinate Geometry","3-D Geometry",
 r"three dimensional|shortest distance between the lines|equation of the plane|"
 r"plane (passing|through|containing)|angle between two lines in 3|skew lines|"
 r"foot of the perpendicular from the point.*plane|\bx−1\b.*\by−2\b.*\bz−3\b|are coplanar"),
("Mathematics","Algebra","Complex Numbers",
 r"complex number|\bz = x \+ iy|\|z\b|argand|conjugate|modulus and argument|\biota\b|"
 r"\bz1\b|\bz2\b|cube root of unity"),
("Mathematics","Ordinary Differential Equations","Differential Equations",
 r"differential equation|order and degree|integrating factor|general solution of|"
 r"homogeneous equation|\bdy/dx\b.*=.*(solve|solution)|satisfies the differential"),
("Mathematics","Integral Calculus","Area under Curves",
 r"area (bounded|enclosed|under|of the region)|area between the curve"),
("Mathematics","Integral Calculus","Definite Integrals & Properties",
 r"definite integral|\bz\s*(π|1|a|b|∞)|\bint_|evaluate:?\s*z|integral.*from 0 to|"
 r"\br\s*(π|1|0)\b.*d\s?x|property of definite"),
("Mathematics","Integral Calculus","Indefinite Integration",
 r"integra(l|te|tion)|\bantiderivative|\bdx\b\s*$|\bd x\b|by parts|partial fraction"),
("Mathematics","Differential Calculus","Applications of Derivatives",
 r"tangent to the curve|normal to the curve|maxima|minima|maximum value of|minimum value of|"
 r"increasing function|decreasing function|monotonic|rate of change|rolle|lagrange|mean value theorem|"
 r"approximate (value|change)|greatest.*(than|value)"),
("Mathematics","Differential Calculus","Limits, Continuity & Differentiability",
 r"\blim\b|limit of|continuity|continuous at|differentiable|discontinu"),
("Mathematics","Differential Calculus","Differentiation",
 r"derivative|differentiate|\bf ?'\s?\(x\)|\bdy\s*/?\s*dx\b|\bdy\b\s*dx|chain rule|"
 r"implicit|parametric.*differen"),
("Mathematics","Two-dimensional Coordinate Geometry","Conic Sections",
 r"parabola|ellipse|hyperbola|latus rectum|eccentricity|directrix|\bfocus\b|\bfoci\b|conic"),
("Mathematics","Two-dimensional Coordinate Geometry","Circles",
 r"\bcircle\b|circles|concyclic|radius of the circle|common chord"),
("Mathematics","Two-dimensional Coordinate Geometry","Straight Lines & Coordinate Basics",
 r"straight line|slope of the line|equation of the line|intercept|"
 r"distance between the points|locus of|area of (a|the) triangle with vertices|collinear|"
 r"coordinates of|angle between the lines"),
("Mathematics","Trigonometry","Inverse Trigonometric Functions",
 r"sin−1|cos−1|tan−1|cot−1|sec−1|cosec−1|inverse trigonometric|arctan|arcsin"),
("Mathematics","Trigonometry","Trigonometric Functions, Identities & Equations",
 r"\bsin\b|\bcos\b|\btan\b|\bcot\b|\bsec\b|\bcosec\b|trigonometr|general (value|solution) of|"
 r"heights and distances|angle of (elevation|depression)|triangle abc"),
("Mathematics","Algebra","Matrices & Determinants",
 r"matri(x|ces)|determinant|adjoint|\binverse of\b.*matrix|singular|symmetric|skew|"
 r"eigenvalue|\bdet\(|transpose|\bat = a\b|system of (linear )?equations"),
("Mathematics","Algebra","Permutations, Combinations & Binomial Theorem",
 r"permutation|combination|\bncr\b|\bnpr\b|factorial|arrangement|how many (different )?(ways|words|numbers)|"
 r"binomial (theorem|expansion|coefficient)|term independent of x|middle term|coefficient of x"),
("Mathematics","Algebra","Sequences & Series",
 r"arithmetic progression|geometric (progression|series)|harmonic progression|\bap\b.*term|"
 r"\bgp\b|common difference|common ratio|sum of the (first|infinite)|\bnth term\b|"
 r"sum of the series|sequence is defined|\bsn\b\s*=|summation|\bsigma\b"),
("Mathematics","Algebra","Quadratic Equations & Theory of Equations",
 r"quadratic|roots of the equation|real and (equal|distinct|unequal)|discriminant|"
 r"\bα\b.*\bβ\b.*root|\bax2 \+ bx \+ c\b|other root"),
("Mathematics","Algebra","Sets, Relations & Functions",
 r"\bset[s]?\b|relation|\bfunction f\b|\bf : r\b|\bf\(x\) =\b.*domain|domain of|range of the function|"
 r"injective|surjective|bijective|one[- ]one|onto|inverse function|\bf −1\b|composite function"),
("Mathematics","Algebra","Logarithms, Inequalities & Number Theory",
 r"\blog\b|logarithm|log2|log10|log8|loge|\bln\b|inequality|inequalities|greater than|"
 r"divisible|remainder when|\bhcf\b|\blcm\b"),
# ------------------------------------------------ ENGLISH & LOGICAL REASONING
("English-Proficiency","Vocabulary","Synonyms, Antonyms & One-word Substitution",
 r"closest in meaning|nearly opposite|opposite in meaning|similar in meaning|synonym|antonym|"
 r"most nearly means|one word substitut|best expresses the meaning"),
("English-Proficiency","Vocabulary","Idioms & Phrasal Verbs",
 r"\bidiom\b|phrasal verb|\bproverb\b|meaning of the (phrase|expression)"),
("English-Proficiency","Reading Comprehension","Reading Comprehension",
 r"read the passage|the passage|comprehension|according to the (author|passage)"),
("English-Proficiency","Composition","Rearrangement & Sentence Improvement",
 r"rearrange|jumbled|coherent (order|paragraph)|form a meaningful sentence|"
 r"best alternative|improve the (sentence|underlined)|\bp\s*:\s|\bq\s*:\s|\br\s*:\s"),
("English-Proficiency","Grammar","Grammar & Sentence Correction",
 r"grammatical error|contains an error|error in the sentence|part of the sentence|"
 r"correct version|fill in the blank|choose the correct (word|option|form|preposition|article)|"
 r"active|passive voice|direct and indirect|reported speech|tense|complex form of the sentence|"
 r"spelt|spelling|\bnarration\b"),
("Logical-Reasoning","Nonverbal Reasoning","Figure Series, Matrices & Pattern Perception",
 r"figure that can replace|series of figures|\bfigure (series|matrix|pattern)|"
 r"mirror image|water image|paper (cutting|folding)|embedded figure|dot situation|"
 r"which of the following diagrams|non[- ]?verbal|cube.*faces|\bdice\b.*face"),
("Logical-Reasoning","Verbal Reasoning","Logical Deduction & Syllogism",
 r"syllogism|statements?\s*[:•].*conclusion|conclusion i\b|all .* are .* and some|"
 r"must be true|assumption|course of action|\bvalid conclusion"),
("Logical-Reasoning","Verbal Reasoning","Coding-Decoding & Blood Relations",
 r"is coded as|coding|\bcode\b|written as|blood relation|how is .* related to|"
 r"pointing to (a|the) (photograph|picture)|\bfather of\b|\bmother of\b"),
("Logical-Reasoning","Verbal Reasoning","Series Completion & Alphabet Tests",
 r"number comes next|next (number|term) in the series|missing (number|term)|letter[- ]cluster|"
 r"letter series|which letter will come|set of letters|order in the dictionary|"
 r"cannot be formed (from|using) the letters|series\?|\b\d+, \d+, \d+, \d+"),
("Logical-Reasoning","Verbal Reasoning","Arrangements & Puzzles",
 r"sitting (around|in a row)|seated|seating|round table|facing the centre|"
 r"friends [A-Z], [A-Z]|the conditions are|arrangement of the"),
("Logical-Reasoning","Verbal Reasoning","Analogy, Classification & Chart Logic",
 r"analog|related word|odd one out|does not belong|classification|"
 r"seating arrangement|sitting in a row|direction sense|walks? \d+ ?(km|m)|"
 r"chart|table below|does not use the same"),
]

import re

SUBJECTS = ["Physics","Chemistry","Mathematics","English-Proficiency","Logical-Reasoning","Biology"]

KW = {
"Physics": r"""velocity|acceleration|momentum|newton|friction|projectile|kinetic energy|potential energy|
 work done|power\b|torque|moment of inertia|angular (velocity|momentum|acceleration)|gravitation|escape velocity|
 orbit|elasticity|young'?s modulus|surface tension|viscosity|bernoulli|pascal|archimedes|
 thermodynamic|adiabatic|isothermal|carnot|entropy|specific heat|calorimet|latent heat|
 simple harmonic|oscillat|pendulum|damped|resonan(ce|t)|wave(length)? of sound|doppler|beats|
 electric field|electric potential|capacitor|capacitance|dielectric|coulomb|gauss'?s? law|
 current|resistor|resistance|ohm'?s? law|kirchhoff|wheatstone|potentiometer|emf\b|drift velocity|
 magnetic field|magnetic flux|solenoid|toroid|biot|ampere'?s? law|lorentz|cyclotron|galvanometer|
 induct(ance|ion)|faraday|lenz|transformer|alternating current|\bac circuit|impedance|reactance|
 electromagnetic wave|displacement current|
 refract|reflect|lens|mirror|prism|total internal reflection|interference|diffraction|polaris|polariz|
 young'?s double slit|fringe|optical|microscope|telescope|
 photoelectric|work function|de broglie|bohr|hydrogen atom|nucle(us|ar|i)|radioactiv|half-life|
 binding energy|fission|fusion|photon|\bquanta|semiconductor|diode|transistor|logic gate|\bp-n\b|zener|
 rms speed|mean free path|degrees of freedom|kinetic theory|stefan|wien|black ?body|
 coefficient of restitution|centre of mass|banking of road|terminal velocity|
 tesla|weber|henry\b|farad|ohm\b|joule|watt\b|newton'?s law""",

"Chemistry": r"""mole\b|molar|molal|stoichiometr|empirical formula|oxidation state|oxidising|reducing agent|redox|
 atomic (number|radius|orbital)|electronic configuration|periodic table|periodicity|ionisation enthalpy|ionization energy|
 electronegativit|electron affinity|\bs-block|\bp-block|\bd-block|\bf-block|lanthan|actin(ide|oid)|
 hybrid(isation|ization)|sigma bond|pi bond|vsepr|lone pair|bond (order|angle|length|enthalpy)|
 resonance structure|dipole moment of|coordinate bond|
 ideal gas equation|van der waals|partial pressure|
 enthalp|\bgibbs|spontaneit|equilibrium constant|le chatelier|\bkp\b|\bkc\b|buffer|\bph\b|p\^?H\b|
 acid|base\b|salt hydrolysis|solubility product|ksp|common ion|
 electrochemi|electrolysis|nernst|faraday'?s? law of electrolysis|galvanic|electrode potential|conductivit|
 rate constant|order of (the )?reaction|rate law|activation energy|arrhenius|half.life of.*reaction|catalys|
 colligative|raoult|osmotic|elevation of boiling|depression in freezing|molecularity|
 adsorption|colloid|micelle|tyndall|freundlich|
 alkane|alkene|alkyne|benzene|aromatic|arene|haloalkane|haloarene|alcohol|phenol|ether|
 aldehyde|ketone|carboxylic|ester|amine|amide|nitro|diazonium|
 nucleophil|electrophil|carbocation|carbanion|free radical|substitution reaction|elimination reaction|
 markovnikov|saytzeff|aldol|cannizzaro|friedel|grignard|wurtz|sandmeyer|hoffmann|clemmensen|
 tautomer|isomer|chiral|enantiomer|racemic|stereochem|
 biomolecule|carbohydrate|glucose|amino acid|protein|nucleic acid|\bdna\b|\brna\b|vitamin|enzyme|
 polymer|nylon|bakelite|teflon|
 coordination (compound|complex)|ligand|crystal field|spectrochemical|linkage isomer|werner|
 ore\b|metallurg|froth flotation|calcination|roasting|
 \bso2\b|\bso3\b|\bnh3\b|\bhcl\b|\bh2o2\b|\bkmno4\b|\bk2cr2o7\b|\bnacl\b|\bch3|\bc2h5|\bco2\b""",

"Mathematics": r"""integral|integrat|differentiat|derivative|\bdy/dx|limit of|continuity|differentiable|
 matrix|matrices|determinant|adjoint|inverse of the matrix|
 quadratic equation|roots of the equation|arithmetic progression|geometric (progression|series)|
 binomial (theorem|expansion|coefficient)|permutation|combination|\bnCr\b|\bnPr\b|factorial|
 complex number|argand|modulus of|conjugate|\biota\b|
 trigonometric|\bsin\b|\bcos\b|\btan\b|cot|sec|cosec|inverse trigonometric|
 straight line|circle (passes|whose|with centre)|parabola|ellipse|hyperbola|conic|
 vector|dot product|cross product|scalar triple|coplanar|direction cosine|direction ratio|
 three dimensional|plane (passing|through)|shortest distance between the lines|
 probability|bayes|binomial distribution|mean and variance|standard deviation|median|mode of|
 set (theory|a|b)|relation|function (f|defined)|domain|range of the function|injective|surjective|bijective|
 differential equation|order and degree|homogeneous|integrating factor|
 area (bounded|under the curve)|maxima|minima|monotonic|increasing function|rolle|lagrange|mean value theorem|
 \blogx|\blog_?2|\bln\b|exponential function|
 maximis|minimis|tangent to the curve|normal to the curve|
 solution of the equation|value of the expression|summation|series 1/|\bsigma\b|
 locus of|coordinate|slope of""",

"English-Proficiency": r"""closest in meaning|opposite in meaning|synonym|antonym|
 idiom|phrase\b|proverb|one word substitut|
 fill in the blank|choose the (correct|appropriate) (word|option|preposition|article|form)|
 grammatical error|part of the sentence|error in the sentence|correct(ly)? spelt|spelling|
 rearrange|jumbled|meaningful sentence|para ?jumble|
 read the passage|comprehension|
 active (and|to) passive|passive voice|direct and indirect|reported speech|narration|
 preposition|conjunction|article\b|tense|subject.verb agreement|
 analog(y|ies) of words|correct version of the sentence|closest in meaning to""",

"Logical-Reasoning": r"""figure that can replace|series of figures|\bfigure (series|matrix|pattern)|
 odd one out|find the missing (number|term|figure)|
 if .* is coded as|coding.decoding|
 blood relation|how is .* related to|
 seating arrangement|sitting in a row|
 syllogism|statements? (and|followed by) conclusions?|
 venn diagram|
 mirror image|water image|paper folding|embedded figure|
 direction sense|walks? \d+ ?(km|m) towards|
 analogy\b|non.?verbal|alphabet series|number series|
 which of the following diagrams|dice\b.*faces""",

"Biology": r"""photosynthesis|respiration in plants|mitosis|meiosis|chromosome|genetics|mendel|
 ecosystem|biodiversity|evolution|natural selection|
 digestive system|circulatory|nervous system|hormone|endocrine|excretory|
 plant tissue|animal tissue|cell (wall|membrane|organelle)|mitochondri|chloroplast|ribosome|
 bacteria|virus|immun|antibody|antigen|
 pollination|fertilisation in|reproduction in""",
}

def _clean(v):
    # join the multi-line source without eating the spaces inside phrases
    return "".join(line.strip() for line in v.strip().splitlines())

COMP = {k: re.compile(_clean(v), re.I) for k, v in KW.items()}

def classify(text):
    """Return (subject, scores). text = one question block."""
    t = text[:1500]
    scores = {k: len(set(m.group(0).lower() for m in COMP[k].finditer(t))) for k in COMP}
    # Math symbols nudge
    best = max(scores, key=lambda k: scores[k])
    if scores[best] == 0:
        return None, scores
    # tie-break: prefer the more specific subject
    order = ["Logical-Reasoning","English-Proficiency","Biology","Chemistry","Physics","Mathematics"]
    top = max(scores.values())
    cands = [k for k in order if scores[k] == top]
    return cands[0], scores

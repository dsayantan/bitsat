# -*- coding: utf-8 -*-
"""Chemistry for the three mock papers: 30 a paper, in the measured weightage."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mock_kit import Q

T1 = [
Q("Atomic Structure & Chemical Bonding",
  "The electronic configuration of Cu (Z = 29) in the ground state is:",
  "[Ar] 3d<sup>10</sup> 4s<sup>1</sup> | [Ar] 3d<sup>9</sup> 4s<sup>2</sup> | "
  "[Ar] 3d<sup>10</sup> 4s<sup>2</sup> | [Ar] 3d<sup>8</sup> 4s<sup>2</sup> 4p<sup>1</sup>",
  "A fully filled 3d subshell is more stable than 3d<sup>9</sup>4s<sup>2</sup>, so one 4s electron "
  "moves across - the same exception as chromium.",
  src="2025 May 26 Shift 1 Q12, configuration of Cr"),
Q("Atomic Structure & Chemical Bonding",
  "The bond order in the superoxide ion O<sub>2</sub><sup>&minus;</sup> is:",
  "1.5 | 1.0 | 2.0 | 2.5",
  "O<sub>2</sub> has bond order 2; the extra electron goes into an antibonding &pi;* orbital, "
  "giving (10 &minus; 7)/2 = 1.5.",
  src="2024 bank, stronger bond in the first species", chk=lambda: 1.5),
Q("Atomic Structure & Chemical Bonding",
  "Which molecule is non-polar despite having polar bonds?",
  "BF<sub>3</sub> | NH<sub>3</sub> | H<sub>2</sub>O | SO<sub>2</sub>",
  "BF<sub>3</sub> is trigonal planar and symmetric, so the three B&ndash;F dipoles cancel. "
  "The other three are bent or pyramidal and do not.",
  src="2025 May 27 Shift 2 Q13, linear shape"),
Q("Atomic Structure & Chemical Bonding",
  "The hybridisation of the central atom in SF<sub>6</sub> is:",
  "sp<sup>3</sup>d<sup>2</sup> | sp<sup>3</sup>d | sp<sup>3</sup> | sp<sup>2</sup>",
  "Six &sigma; bonds and no lone pair on sulphur give six electron domains, hence "
  "sp<sup>3</sup>d<sup>2</sup> and an octahedral shape.",
  src="2025 June 23 Shift 1 Q6, geometry and hybridisation of SF"),
Q("Atomic Structure & Chemical Bonding",
  "Which of these has the largest bond angle?",
  "CH<sub>4</sub> | NH<sub>3</sub> | H<sub>2</sub>O | H<sub>2</sub>S",
  "All are sp<sup>3</sup>. Lone pairs squeeze the bond angle, and only methane has none: "
  "109.5&deg; against 107&deg;, 104.5&deg; and 92&deg;.",
  src="2025 May 28 Shift 1 Q14, highest bond angle"),
Q("p-, d- and f-block Elements",
  "The oxidation state of manganese in KMnO<sub>4</sub> is:",
  "+7 | +6 | +4 | +2",
  "1 + x + 4(&minus;2) = 0, so x = +7 - the highest Mn reaches, which is why it is such a strong oxidant.",
  src="2025 June 23 Shift 1 Q7, oxidation state of Cr", chk=lambda: 7),
Q("p-, d- and f-block Elements",
  "The spin-only magnetic moment of Mn<sup>2+</sup> is approximately:",
  "5.92 BM | 4.90 BM | 3.87 BM | 1.73 BM",
  "Mn<sup>2+</sup> is d<sup>5</sup> and high spin, so n = 5 and &mu; = &radic;(5 &times; 7) = 5.92 BM.",
  src="2024 bank, spin-only moment of Fe<sup>3+</sup>", chk=lambda: (5*7)**0.5),
Q("p-, d- and f-block Elements",
  "The coordination number of the central metal in [Cr(ox)<sub>3</sub>]<sup>3&minus;</sup> is:",
  "6 | 3 | 4 | 2",
  "Oxalate is bidentate, so three of them donate six pairs. Count donor atoms, not ligands.",
  src="2025 May 26 Shift 2 Q6, [Co(en)<sub>2</sub>Cl<sub>2</sub>]<sup>+</sup>", chk=lambda: 6),
Q("p-, d- and f-block Elements",
  "Which ion is colourless in aqueous solution?",
  "Zn<sup>2+</sup> | Cu<sup>2+</sup> | Ni<sup>2+</sup> | Co<sup>2+</sup>",
  "Colour in transition metal ions comes from d&ndash;d transitions, which need a partly filled "
  "d subshell. Zn<sup>2+</sup> is d<sup>10</sup>.",
  src="2024 bank, complexes and colour"),
Q("Equilibrium, Ionic Equilibrium & Solutions",
  "The pH of a 0.001 M solution of HCl is:",
  "3 | 2 | 11 | 1",
  "HCl is a strong acid and fully dissociates, so [H<sup>+</sup>] = 10<sup>&minus;3</sup> M.",
  src="2025 June 23 Shift 2 Q9", chk=lambda: 3),
Q("Equilibrium, Ionic Equilibrium & Solutions",
  "A buffer contains 0.2 mol of a weak acid (pK<sub>a</sub> = 4.8) and 0.2 mol of its sodium salt "
  "in 1 L. Its pH is:",
  "4.8 | 5.1 | 4.5 | 9.2",
  "pH = pK<sub>a</sub> + log([salt]/[acid]) = 4.8 + log 1 = 4.8. A buffer is most effective here.",
  src="2025 May 29 Shift 1 Q14", chk=lambda: 4.8),
Q("Equilibrium, Ionic Equilibrium & Solutions",
  "Which aqueous solution has the greatest depression of freezing point, at the same molality?",
  "K<sub>2</sub>SO<sub>4</sub> | NaCl | glucose | urea",
  "&Delta;T<sub>f</sub> = iK<sub>f</sub>m and i is 3 for K<sub>2</sub>SO<sub>4</sub>, 2 for NaCl and "
  "1 for the two non-electrolytes.",
  src="2026 May 25 Shift 2 Q7, urea against CaCl<sub>2</sub>"),
Q("Biomolecules & Polymers",
  "Which disaccharide is non-reducing?",
  "Sucrose | Maltose | Lactose | Cellobiose",
  "In sucrose both anomeric carbons are tied up in the glycosidic bond, so no free aldehyde "
  "group can open up to reduce Tollens' or Fehling's reagent.",
  src="2024 May 22 Q6, what sucrose contains"),
Q("Biomolecules & Polymers",
  "Bakelite is a condensation polymer of:",
  "phenol and formaldehyde | melamine and formaldehyde | "
  "hexamethylenediamine and adipic acid | ethylene glycol and terephthalic acid",
  "Phenol and formaldehyde condense through novolac to the cross-linked thermoset.",
  src="2024 bank, Nylon-6,6 is obtained from"),
Q("Biomolecules & Polymers",
  "The deficiency of which vitamin causes scurvy?",
  "Vitamin C | Vitamin A | Vitamin D | Vitamin K",
  "Ascorbic acid is needed for collagen synthesis; it is water soluble and so must be supplied daily.",
  src="2024 bank, cheilosis and digestive disorders"),
Q("GOC, Hydrocarbons & Aromaticity",
  "Which carbocation is the most stable?",
  "C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub><sup>+</sup> | (CH<sub>3</sub>)<sub>3</sub>C<sup>+</sup> | "
  "(CH<sub>3</sub>)<sub>2</sub>CH<sup>+</sup> | CH<sub>3</sub>CH<sub>2</sub><sup>+</sup>",
  "The benzyl cation is stabilised by resonance with the ring, which beats the hyperconjugation "
  "of even a tertiary alkyl cation.",
  src="2024 bank, stability order item"),
Q("GOC, Hydrocarbons & Aromaticity",
  "The IUPAC name of (CH<sub>3</sub>)<sub>2</sub>CHCH<sub>2</sub>CH<sub>2</sub>OH is:",
  "3-methylbutan-1-ol | 2-methylbutan-1-ol | 3-methylbutan-2-ol | pentan-1-ol",
  "Four carbons in the principal chain carrying the &ndash;OH, numbered from the carbon bearing it, "
  "with a methyl branch on C-3.",
  src="2025 May 28 Shift 1 Q15, IUPAC name"),
Q("Hydrogen & s-block Elements",
  "The salt responsible for permanent hardness of water is:",
  "CaSO<sub>4</sub> | Ca(HCO<sub>3</sub>)<sub>2</sub> | Mg(HCO<sub>3</sub>)<sub>2</sub> | NaCl",
  "Bicarbonates give temporary hardness and decompose on boiling; sulphates and chlorides of "
  "Ca and Mg survive boiling.",
  src="2024 May 22 Q1"),
Q("Hydrogen & s-block Elements",
  "Which hydride is electron-deficient?",
  "B<sub>2</sub>H<sub>6</sub> | NH<sub>3</sub> | CH<sub>4</sub> | HF",
  "Diborane has fewer valence electrons than are needed for ordinary two-centre bonds, and uses "
  "two three-centre two-electron bridges instead.",
  src="2022 Q50, 3C&minus;2e bonds in diborane"),
Q("States of Matter & Solid State",
  "The number of atoms per unit cell in a face-centred cubic lattice is:",
  "4 | 2 | 1 | 8",
  "Eight corners contribute 8 &times; 1/8 = 1 and six faces contribute 6 &times; &frac12; = 3.",
  src="2023 Q31, Frenkel and Schottky defects", chk=lambda: 4),
Q("States of Matter & Solid State",
  "At the same temperature and pressure, which gas effuses fastest?",
  "He | O<sub>2</sub> | N<sub>2</sub> | CO<sub>2</sub>",
  "Graham's law gives rate &prop; 1/&radic;M, and helium is the lightest here.",
  src="2025 June 26 Shift 2 Q3, highest rate of diffusion"),
Q("Chemical Thermodynamics",
  "For a reaction &Delta;H = &minus;50 kJ and &Delta;S = &minus;100 J K<sup>&minus;1</sup>. "
  "Above what temperature does it stop being spontaneous?",
  "500 K | 50 K | 5000 K | 200 K",
  "&Delta;G = &Delta;H &minus; T&Delta;S turns positive when T &gt; &Delta;H/&Delta;S = "
  "50 000/100 = 500 K.",
  src="2024 bank, free expansion / spontaneity item", chk=lambda: 50000/100),
Q("Chemical Thermodynamics",
  "Which of these is an intensive property?",
  "Molarity | Enthalpy | Volume | Heat capacity",
  "An intensive property does not depend on how much substance there is; molarity is a ratio, "
  "the other three scale with amount.",
  src="2026 May 27 Shift 2 Q8"),
Q("Chemical Kinetics",
  "A first-order reaction has a rate constant of 2.31 &times; 10<sup>&minus;3</sup> s<sup>&minus;1</sup>. "
  "Its half-life is:",
  "300 s | 150 s | 600 s | 231 s",
  "t<sub>1/2</sub> = 0.693/k = 0.693/(2.31 &times; 10<sup>&minus;3</sup>) = 300 s.",
  src="2026 May 27 Shift 2 Q6", chk=lambda: 0.693/2.31e-3),
Q("Electrochemistry",
  "How long must a current of 2 A pass to deposit 0.5 mol of copper from a Cu<sup>2+</sup> solution?",
  "13.4 hours | 6.7 hours | 26.8 hours | 3.4 hours",
  "n = 2 for Cu<sup>2+</sup>, so Q = 0.5 &times; 2 &times; 96500 = 96 500 C and t = Q/I = 48 250 s.",
  src="2024 bank, current through an electrolytic cell", chk=lambda: 0.5*2*96500/2/3600),
Q("Surface Chemistry & Colloids",
  "Which ion coagulates a negatively charged arsenious sulphide sol most effectively?",
  "Al<sup>3+</sup> | Na<sup>+</sup> | Ba<sup>2+</sup> | Cl<sup>&minus;</sup>",
  "By the Hardy&ndash;Schulze rule the coagulating power of the oppositely charged ion rises steeply "
  "with its charge, and the sol is negative so the cation matters.",
  src="2023 Q39, coagulation of a sol"),
Q("Alcohols, Phenols & Ethers",
  "Phenol is more acidic than ethanol because:",
  "the phenoxide ion is stabilised by resonance with the ring | phenol has a higher boiling point | "
  "the O&ndash;H bond in phenol is longer | ethanol is insoluble in water",
  "Delocalising the negative charge over the ring makes the conjugate base far more stable, so "
  "the proton leaves more readily.",
  src="2026 May 25 Shift 1, phenol item"),
Q("Aldehydes, Ketones & Carboxylic Acids",
  "Which compound does <i>not</i> give the iodoform test?",
  "Benzaldehyde | Acetaldehyde | Acetone | Ethanol",
  "The test needs a CH<sub>3</sub>CO&ndash; group, or an alcohol that oxidises to one. "
  "Benzaldehyde has neither.",
  src="2025 June 25 Shift 1 Q3, positive iodoform test"),
Q("Stereochemistry & Isomerism",
  "Which compound shows geometrical isomerism?",
  "2-butene | 1-butene | 1,1-dichloroethene | propene",
  "Each doubly bonded carbon must carry two different groups. Only 2-butene does.",
  src="2024 bank, geometrical isomerism not shown by"),
Q("Everyday, Industrial & Environmental Chemistry",
  "Which gas is <i>not</i> a constituent of photochemical smog?",
  "Sulphur dioxide | Ozone | Nitrogen dioxide | Peroxyacetyl nitrate",
  "Photochemical smog is oxidising and forms from NO<sub>x</sub> and hydrocarbons in sunlight; "
  "SO<sub>2</sub> belongs to the reducing London smog.",
  src="2024 bank, photochemical smog does not contain"),
]

T2 = [
Q("Atomic Structure & Chemical Bonding",
  "The number of radial nodes in a 3s orbital is:",
  "2 | 0 | 1 | 3",
  "Radial nodes = n &minus; l &minus; 1 = 3 &minus; 0 &minus; 1 = 2.",
  src="2023 Q33, probability density plots of 1s and 2s", chk=lambda: 2),
Q("Atomic Structure & Chemical Bonding",
  "Which species is paramagnetic?",
  "O<sub>2</sub> | N<sub>2</sub> | F<sub>2</sub> | CO",
  "Molecular orbital theory puts two unpaired electrons in the &pi;* orbitals of O<sub>2</sub>; "
  "valence bond theory cannot account for this.",
  src="2024 bank, bond order and magnetism"),
Q("Atomic Structure & Chemical Bonding",
  "The shape of the ClF<sub>3</sub> molecule is:",
  "T-shaped | trigonal planar | pyramidal | tetrahedral",
  "Three bond pairs and two lone pairs give five domains, trigonal bipyramidal; the lone pairs "
  "take equatorial positions and leave a T.",
  src="2024 May 22 Q3, SF<sub>3</sub> and SF<sub>4</sub> lone pairs"),
Q("Atomic Structure & Chemical Bonding",
  "How many sigma and pi bonds are there in a molecule of ethyne, C<sub>2</sub>H<sub>2</sub>?",
  "3 sigma and 2 pi | 2 sigma and 3 pi | 4 sigma and 1 pi | 5 sigma and 0 pi",
  "Two C&ndash;H sigma bonds plus one C&ndash;C sigma, and the triple bond contributes two pi bonds.",
  src="2024 Q14, lone pair-lone pair repulsion / bonding count"),
Q("Atomic Structure & Chemical Bonding",
  "The energy of an electron in the second Bohr orbit of He<sup>+</sup> is:",
  "&minus;13.6 eV | &minus;3.4 eV | &minus;27.2 eV | &minus;54.4 eV",
  "E = &minus;13.6 Z<sup>2</sup>/n<sup>2</sup> with Z = 2 and n = 2.",
  src="2026 April 19 Shift 2 Q5, Bohr orbit radius for hydrogen", chk=lambda: -13.6*4/4),
Q("p-, d- and f-block Elements",
  "Among NH<sub>3</sub>, en, CN<sup>&minus;</sup> and H<sub>2</sub>O, the strongest field ligand is:",
  "CN<sup>&minus;</sup> | en | NH<sub>3</sub> | H<sub>2</sub>O",
  "The spectrochemical series runs H<sub>2</sub>O &lt; NH<sub>3</sub> &lt; en &lt; CN<sup>&minus;</sup>, "
  "so cyanide splits the d orbitals most.",
  src="2024 bank, increasing ligand strength"),
Q("p-, d- and f-block Elements",
  "Which element shows the greatest number of oxidation states?",
  "Mn | Sc | Zn | Cu",
  "Manganese has five unpaired d electrons plus the two 4s electrons available, giving +2 to +7.",
  src="2024 bank, metal with the most oxidation states"),
Q("p-, d- and f-block Elements",
  "The lanthanoid contraction is responsible for:",
  "the close similarity in size of the 4d and 5d elements of a group | "
  "the colour of lanthanoid ions | the radioactivity of actinoids | "
  "the high density of the s-block metals",
  "Poor shielding by the 4f electrons steadily shrinks the lanthanoids, so Hf ends up almost the "
  "same size as Zr.",
  src="2024 bank, transition and inner-transition trends"),
Q("p-, d- and f-block Elements",
  "The number of P&ndash;OH bonds in orthophosphoric acid, H<sub>3</sub>PO<sub>4</sub>, is:",
  "3 | 2 | 1 | 4",
  "One P=O and three P&ndash;OH, which is why it is tribasic. The count of ionisable hydrogens "
  "equals the count of OH groups, not the total hydrogens.",
  src="2024 bank, P&ndash;OH bonds in pyrophosphoric acid", chk=lambda: 3),
Q("Equilibrium, Ionic Equilibrium & Solutions",
  "For N<sub>2</sub>O<sub>4</sub>(g) &#8652; 2NO<sub>2</sub>(g), the relation between K<sub>p</sub> and "
  "K<sub>c</sub> is:",
  "K<sub>p</sub> = K<sub>c</sub>(RT) | K<sub>p</sub> = K<sub>c</sub> | "
  "K<sub>p</sub> = K<sub>c</sub>(RT)<sup>2</sup> | K<sub>p</sub> = K<sub>c</sub>/(RT)",
  "&Delta;n<sub>g</sub> = 2 &minus; 1 = 1, and K<sub>p</sub> = K<sub>c</sub>(RT)<sup>&Delta;n</sup>.",
  src="2024 Q24, the ratio K<sub>p</sub>/K<sub>c</sub> for CO + &frac12;O<sub>2</sub>"),
Q("Equilibrium, Ionic Equilibrium & Solutions",
  "The solubility product of AgCl is 1.6 &times; 10<sup>&minus;10</sup>. Its molar solubility in "
  "pure water is:",
  "1.26 &times; 10<sup>&minus;5</sup> M | 1.6 &times; 10<sup>&minus;10</sup> M | "
  "4.0 &times; 10<sup>&minus;5</sup> M | 8.0 &times; 10<sup>&minus;11</sup> M",
  "For a 1 : 1 salt K<sub>sp</sub> = s<sup>2</sup>, so s = &radic;(1.6 &times; 10<sup>&minus;10</sup>).",
  src="2026 May 25 Shift 2 Q5, ionic product of Ni(OH)<sub>2</sub>", chk=lambda: (1.6e-10)**0.5),
Q("Equilibrium, Ionic Equilibrium & Solutions",
  "Adding a few drops of concentrated HCl to a saturated solution of NaCl precipitates more NaCl "
  "because of:",
  "the common ion effect | the buffer action of chloride | hydrolysis of NaCl | "
  "an increase in the solubility product",
  "The added Cl<sup>&minus;</sup> pushes the ionic product past K<sub>sp</sub>, so solid separates out. "
  "K<sub>sp</sub> itself is unchanged.",
  src="2023 Q47, which precipitates first"),
Q("Biomolecules & Polymers",
  "The linkage joining two amino acids in a protein is:",
  "an amide (peptide) bond | an ester bond | a glycosidic bond | a phosphodiester bond",
  "The &ndash;COOH of one and the &ndash;NH<sub>2</sub> of the next condense with loss of water.",
  src="2024 Q84, a tetrapeptide of alanine, serine, glycine and valine"),
Q("Biomolecules & Polymers",
  "In DNA, adenine pairs with:",
  "thymine, through two hydrogen bonds | guanine, through three hydrogen bonds | "
  "cytosine, through two hydrogen bonds | uracil, through three hydrogen bonds",
  "A&ndash;T is a two-hydrogen-bond pair; G&ndash;C has three, which is why GC-rich DNA melts higher. "
  "Uracil belongs to RNA.",
  src="2024 Q87, naturally occurring amino acids and nucleic acids"),
Q("Biomolecules & Polymers",
  "Glucose reacts with excess phenylhydrazine to give an osazone. The number of molecules of "
  "phenylhydrazine used is:",
  "3 | 2 | 1 | 4",
  "One condenses at C-1, a second oxidises C-2 and a third condenses at the new keto group.",
  src="2024 bank, osazone formation", chk=lambda: 3),
Q("GOC, Hydrocarbons & Aromaticity",
  "Which ring system is aromatic?",
  "Cyclopentadienyl anion | Cyclobutadiene | Cyclopentadiene | Cyclooctatetraene",
  "H&uuml;ckel's rule needs a planar, fully conjugated ring with (4n + 2) &pi; electrons; "
  "the anion has 6.",
  src="2024 bank, identify the species with maximum canonical forms"),
Q("GOC, Hydrocarbons & Aromaticity",
  "Addition of HBr to propene in the presence of organic peroxides gives mainly:",
  "1-bromopropane | 2-bromopropane | 1,2-dibromopropane | propan-2-ol",
  "Peroxides switch the mechanism to a free radical chain, and the anti-Markovnikov product "
  "results. The effect is confined to HBr.",
  src="2024 bank, C<sub>6</sub>H<sub>5</sub>CH=CHCH<sub>3</sub> with HBr"),
Q("Hydrogen & s-block Elements",
  "Hydrogen peroxide acts as a reducing agent when it reacts with:",
  "acidified KMnO<sub>4</sub> | PbS | KI in acid | acidified FeSO<sub>4</sub>",
  "Oxygen in H<sub>2</sub>O<sub>2</sub> is at &minus;1, so it can go either way; against a stronger "
  "oxidant such as permanganate it is itself oxidised to O<sub>2</sub>.",
  src="2024 bank, H<sub>2</sub>O<sub>2</sub> as an oxidising agent"),
Q("Hydrogen & s-block Elements",
  "Thermal decomposition of calcium carbonate gives:",
  "CaO and CO<sub>2</sub> | Ca and CO<sub>2</sub> | CaO, CO and O<sub>2</sub> | "
  "Ca(OH)<sub>2</sub> and CO<sub>2</sub>",
  "Calcination of limestone gives quicklime, which slakes with water to Ca(OH)<sub>2</sub>.",
  src="2026 April 16 Shift 1, quicklime and slaked lime"),
Q("States of Matter & Solid State",
  "A gas occupies 4 L at 300 K and 1 atm. At 600 K and 2 atm it occupies:",
  "4 L | 8 L | 2 L | 16 L",
  "PV/T is constant: V<sub>2</sub> = 4 &times; (1/2) &times; (600/300) = 4 L. The two changes cancel.",
  src="2025 May 30 Shift 2 Q15", chk=lambda: 4*(1/2)*(600/300)),
Q("States of Matter & Solid State",
  "For a real gas at low pressure and moderate temperature the compressibility factor Z is "
  "less than 1 because:",
  "intermolecular attractions dominate | the molecules' own volume dominates | "
  "the gas has dissociated | the temperature is above the critical temperature",
  "Attractions pull the molecules together, so the measured volume is smaller than the ideal gas "
  "law predicts and Z = PV/nRT falls below 1.",
  src="2022 Q57, compressibility factor graph"),
Q("Chemical Thermodynamics",
  "Given &Delta;H<sub>f</sub>(CO<sub>2</sub>) = &minus;393 kJ/mol and &Delta;H<sub>f</sub>"
  "(H<sub>2</sub>O, l) = &minus;286 kJ/mol, and &Delta;H<sub>f</sub>(CH<sub>4</sub>) = &minus;75 kJ/mol, "
  "the enthalpy of combustion of methane is:",
  "&minus;890 kJ/mol | &minus;604 kJ/mol | &minus;754 kJ/mol | &minus;965 kJ/mol",
  "&Delta;H = [&minus;393 + 2(&minus;286)] &minus; (&minus;75) = &minus;965 + 75 = &minus;890 kJ/mol.",
  src="2024 bank, enthalpies of formation of C<sub>2</sub>H<sub>4</sub>",
  chk=lambda: (-393 + 2*(-286)) - (-75)),
Q("Chemical Thermodynamics",
  "For the melting of ice at 0&deg;C and 1 atm:",
  "&Delta;G = 0 because the two phases are in equilibrium | &Delta;G &lt; 0 | &Delta;S &lt; 0 | "
  "&Delta;H = 0",
  "At the normal melting point solid and liquid coexist, so &Delta;G = 0 and "
  "&Delta;S = &Delta;H/T exactly.",
  src="2024 Q20, standard Gibbs energy of a displacement reaction"),
Q("Chemical Kinetics",
  "For a reaction the rate law is rate = k[A][B]<sup>2</sup>. If the volume of the vessel is halved, "
  "the rate becomes:",
  "8 times | 4 times | 2 times | 1/8 times",
  "Halving the volume doubles both concentrations, so the rate changes by 2 &times; 2<sup>2</sup> = 8.",
  src="2025 May 26 Shift 1 Q13, rate = k[A]&sup2;[B]", chk=lambda: 8),
Q("Electrochemistry",
  "In the electrolysis of aqueous sodium chloride, the gas liberated at the anode is:",
  "chlorine | oxygen | hydrogen | sodium vapour",
  "Although the discharge potential of water is lower, the high concentration of chloride and its "
  "overpotential advantage mean Cl<sub>2</sub> comes off in practice.",
  src="2025 May 26 Shift 1 Q15, molten NaCl at the cathode"),
Q("Surface Chemistry & Colloids",
  "The Tyndall effect is shown by:",
  "a colloidal sol | a true solution | a pure solvent | a suspension that has settled",
  "Colloidal particles are 1&ndash;1000 nm across, large enough to scatter visible light and make "
  "the beam path visible.",
  src="2023 Q39 set, properties of sols"),
Q("Alcohols, Phenols & Ethers",
  "Which reagent distinguishes a tertiary alcohol from a primary one most quickly?",
  "Lucas reagent | Tollens' reagent | Fehling's solution | Bromine water",
  "Conc. HCl with ZnCl<sub>2</sub> turns a tertiary alcohol turbid at once, a secondary one in "
  "minutes, and a primary one only on heating.",
  src="2026 May 25 Shift 1, alcohols item"),
Q("Aldehydes, Ketones & Carboxylic Acids",
  "Which aldehyde undergoes the Cannizzaro reaction?",
  "HCHO | CH<sub>3</sub>CHO | CH<sub>3</sub>CH<sub>2</sub>CHO | "
  "(CH<sub>3</sub>)<sub>2</sub>CHCHO",
  "Cannizzaro needs an aldehyde with <i>no</i> &alpha;-hydrogen; the other three would undergo "
  "aldol condensation instead.",
  src="2024 bank, aldol and Cannizzaro"),
Q("Stereochemistry & Isomerism",
  "The number of stereoisomers of a compound with two unlike chiral centres is:",
  "4 | 2 | 3 | 8",
  "2<sup>n</sup> with n = 2, provided there is no internal plane of symmetry to create a meso form.",
  src="2024 bank, meso isomer item", chk=lambda: 4),
Q("Everyday, Industrial & Environmental Chemistry",
  "The chief ore of aluminium is:",
  "bauxite | cryolite | magnetite | malachite",
  "Bauxite is the hydrated oxide that is actually mined; cryolite is used as a flux in the "
  "electrolytic reduction.",
  src="2024 bank, calamine, malachite, magnetite and cryolite"),
]

T3 = [
Q("Atomic Structure & Chemical Bonding",
  "The maximum number of electrons that can occupy the M shell is:",
  "18 | 8 | 32 | 2",
  "2n<sup>2</sup> with n = 3.",
  src="2024 bank, degeneracy of hydrogen levels", chk=lambda: 2*3**2),
Q("Atomic Structure & Chemical Bonding",
  "Which bond is the most polar?",
  "H&ndash;F | H&ndash;Cl | H&ndash;Br | H&ndash;I",
  "Polarity follows the electronegativity difference, which is largest for fluorine.",
  src="2024 May 22, order of polarity of HCl, CO<sub>2</sub>, H<sub>2</sub>O, HF"),
Q("Atomic Structure & Chemical Bonding",
  "The shape of the XeF<sub>4</sub> molecule is:",
  "square planar | tetrahedral | see-saw | octahedral",
  "Four bond pairs and two lone pairs give six domains; the lone pairs take opposite axial "
  "positions, leaving the four fluorines in a plane.",
  src="2024 Q3, SF<sub>3</sub> and SF<sub>4</sub> lone pairs"),
Q("Atomic Structure & Chemical Bonding",
  "Which has the highest boiling point?",
  "H<sub>2</sub>O | H<sub>2</sub>S | H<sub>2</sub>Se | H<sub>2</sub>Te",
  "Water is anomalous in its group because of extensive hydrogen bonding; without it the trend "
  "would rise with molar mass.",
  src="2026 May 27 Shift 2 Q5, highest boiling point from hydrogen bonding"),
Q("Atomic Structure & Chemical Bonding",
  "The number of lone pairs on the central atom in the I<sub>3</sub><sup>&minus;</sup> ion is:",
  "3 | 2 | 1 | 0",
  "The central iodine has two bond pairs and three lone pairs, five domains, giving the linear "
  "shape from a trigonal bipyramidal arrangement.",
  chk=lambda: 3,
  src="2024 Q14, maximum lone pair-lone pair repulsion"),
Q("p-, d- and f-block Elements",
  "The correct order of ionic radii is:",
  "La<sup>3+</sup> &gt; Ce<sup>3+</sup> &gt; Gd<sup>3+</sup> &gt; Lu<sup>3+</sup> | "
  "Lu<sup>3+</sup> &gt; Gd<sup>3+</sup> &gt; Ce<sup>3+</sup> &gt; La<sup>3+</sup> | "
  "Gd<sup>3+</sup> &gt; La<sup>3+</sup> &gt; Lu<sup>3+</sup> &gt; Ce<sup>3+</sup> | all are equal",
  "The lanthanoid contraction makes the ions shrink steadily across the series.",
  src="2024 bank, lanthanoid trends"),
Q("p-, d- and f-block Elements",
  "Which complex shows linkage isomerism?",
  "[Co(NH<sub>3</sub>)<sub>5</sub>(NO<sub>2</sub>)]<sup>2+</sup> | "
  "[Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> | [Ni(CO)<sub>4</sub>] | "
  "[Cu(NH<sub>3</sub>)<sub>4</sub>]<sup>2+</sup>",
  "Linkage isomerism needs an ambidentate ligand; the nitrite ion can bind through N or through O.",
  src="2025 May 29 Shift 1 Q15"),
Q("p-, d- and f-block Elements",
  "Ferrocene is best described as:",
  "a sandwich compound of Fe(II) between two cyclopentadienyl rings | an ionic iron salt | "
  "a simple iron carbonyl | an iron oxide",
  "The two &eta;<sup>5</sup>-C<sub>5</sub>H<sub>5</sub> rings sandwich the metal, each donating "
  "all five carbons.",
  src="2024 bank, ferrocene item"),
Q("Equilibrium, Ionic Equilibrium & Solutions",
  "Raising the temperature of an exothermic equilibrium:",
  "shifts it towards the reactants | shifts it towards the products | "
  "leaves the position unchanged | always doubles the rate constant ratio",
  "By Le Chatelier's principle the system absorbs the added heat, which means running the "
  "endothermic backward reaction.",
  src="2024 bank, Le Chatelier's principle item"),
Q("Equilibrium, Ionic Equilibrium & Solutions",
  "An aqueous solution of which salt is acidic?",
  "NH<sub>4</sub>Cl | CH<sub>3</sub>COONa | NaCl | KNO<sub>3</sub>",
  "A salt of a strong acid and a weak base hydrolyses to give an acidic solution.",
  src="2026 June 26 Shift 1, does not undergo hydrolysis"),
Q("Equilibrium, Ionic Equilibrium & Solutions",
  "The osmotic pressure of a 0.1 M glucose solution at 300 K is approximately "
  "(R = 0.082 L atm K<sup>&minus;1</sup> mol<sup>&minus;1</sup>):",
  "2.46 atm | 24.6 atm | 1.23 atm | 0.246 atm",
  "&pi; = iCRT with i = 1: 0.1 &times; 0.082 &times; 300 = 2.46 atm.",
  src="2024 bank, osmotic pressure &pi; = CRT", chk=lambda: 0.1*0.082*300),
Q("Biomolecules & Polymers",
  "Which is a fat-soluble vitamin?",
  "Vitamin K | Vitamin C | Vitamin B<sub>1</sub> | Vitamin B<sub>12</sub>",
  "A, D, E and K are fat soluble and can be stored; the B group and C are water soluble.",
  src="2022 Q32, ninhydrin and the vitamins set"),
Q("Biomolecules & Polymers",
  "The secondary structure of a protein is held together mainly by:",
  "hydrogen bonds between the backbone C=O and N&ndash;H groups | disulphide bridges | "
  "peptide bonds | ionic bonds between side chains",
  "The &alpha;-helix and &beta;-pleated sheet are both hydrogen-bonded backbone arrangements.",
  src="2024 bank, helical structure of a protein"),
Q("Biomolecules & Polymers",
  "Which polymer is formed by addition polymerisation?",
  "Polythene | Nylon-6,6 | Bakelite | Terylene",
  "Alkene monomers add without losing a small molecule; the other three are condensation polymers.",
  src="2024 bank, melamine plastic crockery"),
Q("GOC, Hydrocarbons & Aromaticity",
  "Which group directs an incoming electrophile to the meta position?",
  "&ndash;NO<sub>2</sub> | &ndash;OH | &ndash;CH<sub>3</sub> | &ndash;NH<sub>2</sub>",
  "Strongly electron-withdrawing groups deactivate the ring and leave the meta position relatively "
  "least deactivated.",
  src="2025 May 29 Shift 1 Q16, electrophilic substitution most readily"),
Q("GOC, Hydrocarbons & Aromaticity",
  "Toluene treated with alkaline KMnO<sub>4</sub> and then acidified gives:",
  "benzoic acid | benzaldehyde | benzyl alcohol | phenol",
  "A strong oxidant takes the whole side chain to &ndash;COOH; the milder CrO<sub>3</sub> in acetic "
  "anhydride would stop at the aldehyde.",
  src="2024 bank, benzotrichloride hydrolysis"),
Q("Hydrogen & s-block Elements",
  "Which alkali metal carbonate is the least thermally stable?",
  "Li<sub>2</sub>CO<sub>3</sub> | Na<sub>2</sub>CO<sub>3</sub> | K<sub>2</sub>CO<sub>3</sub> | "
  "Cs<sub>2</sub>CO<sub>3</sub>",
  "The small, strongly polarising Li<sup>+</sup> destabilises the carbonate ion, so lithium is the "
  "exception throughout group 1.",
  src="2024 May 22 Q7, alkali stability order"),
Q("Hydrogen & s-block Elements",
  "Beryllium resembles aluminium rather than magnesium because of:",
  "the diagonal relationship, from similar charge density | its larger atomic radius | "
  "its lower ionisation energy | the inert pair effect",
  "Be<sup>2+</sup> and Al<sup>3+</sup> have similar charge-to-size ratios, so both form covalent, "
  "Lewis-acidic chlorides and amphoteric oxides.",
  src="2023 Q?, diagonal relationship of beryllium"),
Q("States of Matter & Solid State",
  "A Schottky defect in an ionic crystal:",
  "lowers the density, because a cation and an anion are both missing | raises the density | "
  "leaves the density unchanged | occurs only in metals",
  "A Frenkel defect merely moves an ion to an interstitial site and does not change the density; "
  "Schottky removes a pair.",
  src="2023 Q31"),
Q("States of Matter & Solid State",
  "The volume occupied by 11 g of CO<sub>2</sub> at STP is:",
  "5.6 L | 22.4 L | 11.2 L | 2.8 L",
  "n = 11/44 = 0.25 mol, and one mole occupies 22.4 L at STP.",
  src="2025 May 27 Shift 2 Q11, moles in 22 g of CO<sub>2</sub>", chk=lambda: 11/44*22.4),
Q("Chemical Thermodynamics",
  "Which process has a positive &Delta;S?",
  "Sublimation of iodine | Freezing of water | "
  "2NO(g) + O<sub>2</sub>(g) &rarr; 2NO<sub>2</sub>(g) | condensation of steam",
  "Solid to gas is the largest increase in disorder; the other three reduce the number of moles of "
  "gas or order the system.",
  src="2026 May 25 Shift 1, standard entropy item"),
Q("Chemical Thermodynamics",
  "For an adiabatic free expansion of an ideal gas into a vacuum:",
  "&Delta;U = 0 and the temperature does not change | the gas cools | the gas warms | "
  "work is done by the gas",
  "No heat is exchanged and no work is done against a vacuum, so &Delta;U = 0. "
  "This is not the same as a reversible adiabatic expansion, which does cool the gas.",
  src="2024 bank, free expansion under adiabatic conditions"),
Q("Chemical Kinetics",
  "The rate constant of a reaction doubles when the temperature rises from 300 K to 310 K. "
  "The temperature coefficient of the reaction is:",
  "2 | 10 | 1.5 | 4",
  "The temperature coefficient is the ratio of rate constants over a 10&deg; rise.",
  src="2025 June 22 Shift 2 Q4", chk=lambda: 2),
Q("Electrochemistry",
  "The standard emf of a cell is 1.1 V and n = 2. The standard free energy change is "
  "(F = 96500 C/mol):",
  "&minus;212.3 kJ | &minus;106.2 kJ | +212.3 kJ | &minus;21.2 kJ",
  "&Delta;G&deg; = &minus;nFE&deg; = &minus;2 &times; 96500 &times; 1.1 = &minus;212 300 J.",
  src="2025 May 29 Shift 2 Q16, Zn and Cu electrode potentials",
  chk=lambda: -2*96500*1.1/1000),
Q("Surface Chemistry & Colloids",
  "In physisorption, raising the temperature:",
  "decreases the extent of adsorption | increases it indefinitely | has no effect | "
  "first decreases and then increases it",
  "Physisorption is exothermic and weak, so heat drives the adsorbed layer off. Chemisorption "
  "behaves differently, first rising with temperature.",
  src="2023 Q39 set, adsorption"),
Q("Alcohols, Phenols & Ethers",
  "Williamson's synthesis fails to give a good yield of ether when the halide used is:",
  "tertiary, because elimination competes | primary | a methyl halide | an iodide",
  "The alkoxide is a strong base as well as a nucleophile, so with a crowded tertiary halide "
  "E2 elimination wins over S<sub>N</sub>2.",
  src="2023 Q?, method for the synthesis of ether"),
Q("Aldehydes, Ketones & Carboxylic Acids",
  "Which acid is the strongest?",
  "ClCH<sub>2</sub>COOH | CH<sub>3</sub>COOH | CH<sub>3</sub>CH<sub>2</sub>COOH | "
  "(CH<sub>3</sub>)<sub>3</sub>CCOOH",
  "The electron-withdrawing chlorine stabilises the carboxylate; alkyl groups push electrons in "
  "and weaken the acid.",
  src="2024 bank, strongest Bronsted base / acid order"),
Q("Stereochemistry & Isomerism",
  "A meso compound is:",
  "optically inactive despite having chiral centres | always optically active | "
  "a mixture of two enantiomers | identical with its enantiomer in every respect but sign",
  "An internal mirror plane makes the two halves cancel, so the molecule is superimposable on its "
  "mirror image.",
  src="2023 Q?, which will have a meso isomer also"),
Q("Everyday, Industrial & Environmental Chemistry",
  "A substance applied to living tissue to kill micro-organisms is:",
  "an antiseptic | a disinfectant | an antipyretic | a tranquilliser",
  "Disinfectants are for inanimate surfaces and are too harsh for skin; the same compound can be "
  "either, depending on the concentration.",
  src="2023 Q49, the drug used as an antidepressant"),
Q("Everyday, Industrial & Environmental Chemistry",
  "Detergents clean in hard water where soaps fail because:",
  "their calcium and magnesium salts are soluble | they are cheaper | "
  "they are biodegradable | they contain no hydrocarbon chain",
  "Soap precipitates as an insoluble scum with Ca<sup>2+</sup> and Mg<sup>2+</sup>; the sulphonate "
  "head of a detergent does not.",
  src="2024 bank, which is used in detergent"),
]

TESTS = [T1, T2, T3]

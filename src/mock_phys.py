# -*- coding: utf-8 -*-
"""Physics for the three mock papers: 30 a paper, in the measured chapter
weightage. Every question is rebuilt from a real BITSAT question named in `src`
- the numbers or the wording are changed, the concept examined is not."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mock_kit import Q

T1 = [
Q("Units, Dimensions & Errors",
  "The dimensional formula of the coefficient of viscosity is:",
  "ML<sup>&minus;1</sup>T<sup>&minus;1</sup> | MLT<sup>&minus;1</sup> | ML<sup>&minus;2</sup>T<sup>&minus;2</sup> | M<sup>&minus;1</sup>L<sup>3</sup>T<sup>&minus;2</sup>",
  "&eta; = F/(A &middot; dv/dx). [F] = MLT<sup>&minus;2</sup>, [A] = L<sup>2</sup>, [dv/dx] = T<sup>&minus;1</sup>, "
  "so [&eta;] = MLT<sup>&minus;2</sup>/(L<sup>2</sup>T<sup>&minus;1</sup>) = ML<sup>&minus;1</sup>T<sup>&minus;1</sup>.",
  src="2024 bank, dimensional formula of latent heat"),
Q("Kinematics",
  "A body starts from rest and moves with constant acceleration, covering 72 m in the first 6 s. "
  "The distance it covers in the 4th second is:",
  "14 m | 12 m | 16 m | 10 m",
  "a = 2s/t<sup>2</sup> = 144/36 = 4 m/s<sup>2</sup>. s<sub>n</sub> = (a/2)(2n &minus; 1) = 2 &times; 7 = 14 m.",
  src="2025 May 26 Shift 2 Q1", chk=lambda: 14),
Q("Laws of Motion & Friction",
  "A 4 kg block rests on a rough horizontal surface with &mu; = 0.25. A horizontal force of 30 N is "
  "applied. The acceleration of the block is (g = 10 m/s<sup>2</sup>):",
  "5 m/s<sup>2</sup> | 2.5 m/s<sup>2</sup> | 7.5 m/s<sup>2</sup> | 10 m/s<sup>2</sup>",
  "Friction f = &mu;mg = 0.25 &times; 4 &times; 10 = 10 N. a = (30 &minus; 10)/4 = 5 m/s<sup>2</sup>.",
  src="2025 May 27 Shift 2 Q9", chk=lambda: 5),
Q("Work, Energy and Power",
  "How much work must be done to bring a 3 kg body moving at 4 m/s to rest?",
  "24 J | 12 J | 48 J | 6 J",
  "W = &Delta;K = 0 &minus; &frac12;(3)(4)<sup>2</sup> = &minus;24 J, so 24 J must be taken out.",
  src="2025 May 28 Shift 1 Q7", chk=lambda: 24),
Q("Impulse, Momentum & Collisions",
  "A 0.5 kg ball strikes a wall normally at 12 m/s and rebounds at 8 m/s. The magnitude of the "
  "impulse on the ball is:",
  "10 N s | 2 N s | 4 N s | 20 N s",
  "Taking towards the wall as positive, &Delta;p = 0.5(&minus;8 &minus; 12) = &minus;10 N s. "
  "The speeds add because the direction reverses.",
  src="2022 Q? collision set", chk=lambda: 10),
Q("Rotational Motion",
  "A disc rotating about its own axis at angular speed &omega; has a ring of the same mass and the "
  "same radius gently placed on it, coaxially. The new angular speed is:",
  "&omega;/3 | &omega;/2 | 2&omega;/3 | &omega;/4",
  "I<sub>disc</sub> = &frac12;MR<sup>2</sup>, I<sub>ring</sub> = MR<sup>2</sup>. Angular momentum is "
  "conserved: (&frac12;MR<sup>2</sup>)&omega; = (3/2 MR<sup>2</sup>)&omega;&prime;.",
  src="2025 May 29 Shift 1 Q11"),
Q("Gravitation",
  "The escape velocity from a planet is 11.2 km/s. For another planet of the same density but half "
  "the radius, the escape velocity is:",
  "5.6 km/s | 11.2 km/s | 22.4 km/s | 7.9 km/s",
  "v<sub>e</sub> = &radic;(2GM/R) and M = (4/3)&pi;R<sup>3</sup>&rho;, so v<sub>e</sub> &prop; R&radic;&rho;. "
  "Halving R at fixed &rho; halves v<sub>e</sub>.",
  src="2025 May 30 Shift 2 Q10", chk=lambda: 5.6),
Q("Mechanical Properties of Solids & Fluids",
  "Two wires of the same material have lengths in the ratio 2 : 1 and radii in the ratio 1 : 2. "
  "Under the same stretching force, the ratio of their elongations is:",
  "8 : 1 | 1 : 8 | 2 : 1 | 4 : 1",
  "&Delta;L = FL/AY &prop; L/r<sup>2</sup>. First wire: 2/1<sup>2</sup> = 2. Second: 1/2<sup>2</sup> = 0.25. "
  "Ratio 2 : 0.25 = 8 : 1.",
  src="2026 May 26 Shift 2 Q?, same ratio question", chk=lambda: 8.0),
Q("Mechanical Properties of Solids & Fluids",
  "The excess pressure inside a soap bubble of radius 2 cm is 4 Pa. For a bubble of radius 1 cm "
  "blown from the same solution, the excess pressure is:",
  "8 Pa | 2 Pa | 16 Pa | 1 Pa",
  "&Delta;P = 4T/R for a bubble, so &Delta;P &prop; 1/R. Halving the radius doubles it.",
  src="2022 Q?, two soap bubbles", chk=lambda: 8),
Q("Oscillations & SHM",
  "A simple pendulum has a time period of 2 s. Its length is made four times as long. "
  "The new time period is:",
  "4 s | 1 s | 2 s | 8 s",
  "T = 2&pi;&radic;(l/g) &prop; &radic;l, and &radic;4 = 2.",
  src="2025 June 24 Shift 2 Q6", chk=lambda: 4),
Q("Waves & Sound",
  "The speed of sound in a gas is 330 m/s at 27&deg;C. At 127&deg;C it is approximately:",
  "381 m/s | 440 m/s | 330 m/s | 286 m/s",
  "v &prop; &radic;T with T in kelvin: 330 &times; &radic;(400/300) = 330 &times; 1.155.",
  src="2024 bank, speed of sound in oxygen at STP", chk=lambda: round(330*(400/300)**0.5)),
Q("Thermodynamics & Kinetic Theory",
  "In an isochoric process, 150 J of heat is supplied to a gas. The change in its internal energy is:",
  "150 J | 0 | 75 J | 300 J",
  "At constant volume the gas does no work, so &Delta;U = &Delta;Q &minus; 0 = 150 J.",
  src="2025 June 22 Shift 2 Q3", chk=lambda: 150),
Q("Thermodynamics & Kinetic Theory",
  "An ideal monatomic gas expands adiabatically to eight times its original volume. "
  "The ratio of its final to initial absolute temperature is:",
  "1/4 | 1/2 | 1/8 | 4",
  "TV<sup>&gamma;&minus;1</sup> is constant with &gamma; = 5/3, so T &prop; V<sup>&minus;2/3</sup> and "
  "8<sup>&minus;2/3</sup> = 1/4.",
  src="2025 May 29 Shift 1 Q13", chk=lambda: 0.25),
Q("Thermodynamics & Kinetic Theory",
  "A Carnot engine works between 500 K and 300 K and absorbs 1000 J from the source. "
  "The work it does is:",
  "400 J | 600 J | 500 J | 200 J",
  "&eta; = 1 &minus; 300/500 = 0.4, so W = 0.4 &times; 1000 = 400 J.",
  src="2025 May 29 Shift 2 Q10", chk=lambda: 400),
Q("Electrostatics & Capacitors",
  "Two point charges of 2 &mu;C and 8 &mu;C are 1 m apart in air. The force between them is "
  "(k = 9 &times; 10<sup>9</sup> N m<sup>2</sup> C<sup>&minus;2</sup>):",
  "0.144 N | 1.44 N | 0.072 N | 14.4 N",
  "F = kq<sub>1</sub>q<sub>2</sub>/r<sup>2</sup> = 9 &times; 10<sup>9</sup> &times; 2 &times; 10<sup>&minus;6</sup> "
  "&times; 8 &times; 10<sup>&minus;6</sup> / 1 = 0.144 N.",
  src="2023 Q6", chk=lambda: 9e9*2e-6*8e-6),
Q("Electrostatics & Capacitors",
  "Capacitors of 2 &mu;F, 3 &mu;F and 6 &mu;F are joined in series. The equivalent capacitance is:",
  "1 &mu;F | 11 &mu;F | 2 &mu;F | 0.5 &mu;F",
  "1/C = 1/2 + 1/3 + 1/6 = 1, so C = 1 &mu;F.",
  src="2025 May 29 Shift 2 Q12", chk=lambda: 1/(1/2+1/3+1/6)),
Q("Current Electricity",
  "A wire of resistance 4 &Omega; is stretched uniformly to twice its original length. "
  "Its new resistance is:",
  "16 &Omega; | 8 &Omega; | 2 &Omega; | 4 &Omega;",
  "Stretching keeps the volume fixed, so the area halves when the length doubles and "
  "R &prop; L<sup>2</sup>: R&prime; = 4 &times; 2<sup>2</sup> = 16 &Omega;.",
  src="2022 Q?, wire stretched", chk=lambda: 16),
Q("Magnetic Effect of Current & Magnetism",
  "A proton enters a uniform magnetic field of 0.5 T at right angles with a speed of "
  "2 &times; 10<sup>6</sup> m/s. The radius of its circular path is "
  "(m<sub>p</sub> = 1.6 &times; 10<sup>&minus;27</sup> kg, e = 1.6 &times; 10<sup>&minus;19</sup> C):",
  "4.0 cm | 8.0 cm | 2.0 cm | 40 cm",
  "r = mv/qB = (1.6 &times; 10<sup>&minus;27</sup> &times; 2 &times; 10<sup>6</sup>)/"
  "(1.6 &times; 10<sup>&minus;19</sup> &times; 0.5) = 0.04 m.",
  src="2025 May 29 Shift 2 Q13", chk=lambda: 1.6e-27*2e6/(1.6e-19*0.5)*100),
Q("Magnetic Effect of Current & Magnetism",
  "A circular coil of 50 turns and radius 0.1 m carries a current of 2 A. The magnetic field at its "
  "centre is (&mu;<sub>0</sub> = 4&pi; &times; 10<sup>&minus;7</sup> T m A<sup>&minus;1</sup>):",
  "6.28 &times; 10<sup>&minus;4</sup> T | 3.14 &times; 10<sup>&minus;4</sup> T | "
  "1.26 &times; 10<sup>&minus;3</sup> T | 6.28 &times; 10<sup>&minus;5</sup> T",
  "B = &mu;<sub>0</sub>NI/2R = (4&pi; &times; 10<sup>&minus;7</sup> &times; 50 &times; 2)/(2 &times; 0.1) "
  "= 6.28 &times; 10<sup>&minus;4</sup> T.",
  src="2022 Q?, field at the centre of a loop",
  chk=lambda: 4*3.141592653589793e-7*50*2/(2*0.1)),
Q("EMI, AC & EM Waves",
  "A coil of area 0.02 m<sup>2</sup> lies perpendicular to a magnetic field that is changing at "
  "0.5 T/s. The emf induced in a single turn is:",
  "10 mV | 25 mV | 1 mV | 40 mV",
  "&epsilon; = A dB/dt = 0.02 &times; 0.5 = 0.01 V.",
  src="2026 April 19 Shift 1, Lenz's law item", chk=lambda: 0.02*0.5*1000),
Q("EMI, AC & EM Waves",
  "A series LCR circuit has R = 30 &Omega;, X<sub>L</sub> = 80 &Omega; and X<sub>C</sub> = 40 &Omega;. "
  "Its impedance is:",
  "50 &Omega; | 150 &Omega; | 70 &Omega; | 110 &Omega;",
  "Z = &radic;(R<sup>2</sup> + (X<sub>L</sub> &minus; X<sub>C</sub>)<sup>2</sup>) = "
  "&radic;(900 + 1600) = 50 &Omega;.",
  src="2024 bank, series LCR with R = 80", chk=lambda: (30**2+(80-40)**2)**0.5),
Q("EMI, AC & EM Waves",
  "An alternating voltage V = 310 sin(100&pi;t) volt is applied across a 100 &Omega; resistor. "
  "The average power dissipated is approximately:",
  "480 W | 960 W | 310 W | 240 W",
  "P = V<sub>rms</sub><sup>2</sup>/R = (310<sup>2</sup>/2)/100 = 480.5 W.",
  src="2022 Q?, 220 sin 100&pi;t across 50 &Omega;", chk=lambda: 310**2/2/100),
Q("Ray Optics & Optical Instruments",
  "An object is placed 15 cm in front of a convex lens of focal length 10 cm. The image is formed at:",
  "30 cm on the far side, real and inverted | 6 cm on the far side, real | "
  "30 cm on the same side, virtual | 7.5 cm on the far side, real",
  "1/v = 1/f + 1/u with u = &minus;15: 1/v = 1/10 &minus; 1/15 = 1/30, so v = +30 cm.",
  src="2025 May 28 Shift 2 Q14", chk=lambda: 30),
Q("Wave Optics",
  "In Young's experiment the slits are 0.5 mm apart and the screen is 1.5 m away. With light of "
  "wavelength 500 nm, the fringe width is:",
  "1.5 mm | 0.75 mm | 3.0 mm | 0.5 mm",
  "&beta; = &lambda;D/d = (500 &times; 10<sup>&minus;9</sup> &times; 1.5)/(0.5 &times; 10<sup>&minus;3</sup>) "
  "= 1.5 &times; 10<sup>&minus;3</sup> m.",
  src="2022 Q?, YDSE fringe width", chk=lambda: 500e-9*1.5/0.5e-3*1000),
Q("Wave Optics",
  "At a point in a Young's double slit pattern the path difference is &lambda;/3. The ratio of the "
  "intensity there to the maximum intensity is:",
  "1 : 4 | 1 : 2 | 3 : 4 | 1 : 3",
  "&phi; = 2&pi;&Delta;x/&lambda; = 2&pi;/3, and I = 4I<sub>0</sub>cos<sup>2</sup>(&phi;/2) = "
  "4I<sub>0</sub>cos<sup>2</sup>60&deg; = I<sub>0</sub>, against I<sub>max</sub> = 4I<sub>0</sub>.",
  src="2023 Q14, ratio of intensities in YDSE"),
Q("Dual Nature & Photoelectric Effect",
  "Light of wavelength 310 nm falls on a metal of work function 2.0 eV. The maximum kinetic energy "
  "of the emitted electrons is (take hc = 1240 eV nm):",
  "2.0 eV | 1.0 eV | 4.0 eV | 0.5 eV",
  "E = 1240/310 = 4.0 eV, so K<sub>max</sub> = 4.0 &minus; 2.0 = 2.0 eV.",
  src="2025 May 29 Shift 1 Q10", chk=lambda: 1240/310-2.0),
Q("Atoms & Nuclei",
  "The energy of the electron in the ground state of hydrogen is &minus;13.6 eV. The energy of the "
  "n = 2 level of He<sup>+</sup> is:",
  "&minus;13.6 eV | &minus;3.4 eV | &minus;6.8 eV | &minus;54.4 eV",
  "E<sub>n</sub> = &minus;13.6 Z<sup>2</sup>/n<sup>2</sup> eV with Z = 2, n = 2: "
  "&minus;13.6 &times; 4/4 = &minus;13.6 eV.",
  src="2026 May 25 Shift 2, Bohr model item", chk=lambda: -13.6*4/4),
Q("Atoms & Nuclei",
  "A radioactive sample has a half-life of 5 days. The fraction of the original nuclei that has "
  "decayed after 20 days is:",
  "15/16 | 1/16 | 1/4 | 3/4",
  "Four half-lives leave (&frac12;)<sup>4</sup> = 1/16 undecayed, so 15/16 has gone.",
  src="2026 May 25 Shift 2 Q2"),
Q("Semiconductors & Logic Gates",
  "In a common-emitter transistor the current gain &beta; is 49. The corresponding value of &alpha; is:",
  "0.98 | 0.49 | 0.96 | 0.50",
  "&alpha; = &beta;/(1 + &beta;) = 49/50 = 0.98.",
  src="2024 bank, CE transistor item", chk=lambda: 49/50),
Q("Semiconductors & Logic Gates",
  "The output of a two-input NAND gate is fed to both inputs of a second NAND gate. "
  "The combination behaves as:",
  "an AND gate | an OR gate | a NOR gate | an XOR gate",
  "The second gate with both inputs tied together is an inverter, so the output is "
  "NOT(NAND) = AND.",
  src="2022 Q?, combination of gates"),
]

T2 = [
Q("Units, Dimensions & Errors",
  "Two quantities are measured as P = 2.0 &plusmn; 0.1 and Q = 4.0 &plusmn; 0.2. "
  "The percentage error in the product PQ is:",
  "10% | 5% | 15% | 7.5%",
  "Relative errors add: 0.1/2.0 + 0.2/4.0 = 0.05 + 0.05 = 0.10.",
  src="2024 bank Q1, A = 1.0 &plusmn; 0.2 and B = 2.0 &plusmn; 0.2", chk=lambda: (0.1/2.0+0.2/4.0)*100),
Q("Kinematics",
  "A stone is thrown vertically upwards with a speed of 29.4 m/s. The time it takes to return to "
  "the thrower's hand is (g = 9.8 m/s<sup>2</sup>):",
  "6 s | 3 s | 9 s | 4.5 s",
  "The flight is symmetric, so t = 2u/g = 2 &times; 29.4/9.8 = 6 s.",
  src="2025 June 25 Shift 1 Q1", chk=lambda: 2*29.4/9.8),
Q("Laws of Motion & Friction",
  "Masses of 2 kg and 6 kg hang from the two ends of a light string over a frictionless pulley. "
  "The tension in the string is (g = 10 m/s<sup>2</sup>):",
  "30 N | 40 N | 20 N | 60 N",
  "T = 2m<sub>1</sub>m<sub>2</sub>g/(m<sub>1</sub> + m<sub>2</sub>) = 2(2)(6)(10)/8 = 30 N.",
  src="2022 Q?, pulley with two blocks", chk=lambda: 2*2*6*10/8),
Q("Work, Energy and Power",
  "A force F = 4x newton acts on a particle moving along the x-axis. The work done as it goes "
  "from x = 0 to x = 3 m is:",
  "18 J | 12 J | 36 J | 9 J",
  "W = &int;<sub>0</sub><sup>3</sup>4x dx = 2x<sup>2</sup>|<sub>0</sub><sup>3</sup> = 18 J.",
  src="2025 May 29 Shift 2 Q9, F(x) = 6x&sup2;", chk=lambda: 2*3**2),
Q("Impulse, Momentum & Collisions",
  "A 2 kg body moving at 6 m/s collides head-on and perfectly inelastically with a stationary "
  "4 kg body. Their common velocity is:",
  "2 m/s | 3 m/s | 4 m/s | 1.5 m/s",
  "Momentum is conserved: 2 &times; 6 = (2 + 4)v, so v = 2 m/s.",
  src="2025 June 22 Shift 1 Q1", chk=lambda: 2*6/6),
Q("Rotational Motion",
  "A solid sphere and a hollow sphere of the same mass and radius are released from rest at the top "
  "of the same incline and roll down without slipping. Which reaches the bottom first?",
  "The solid sphere, because its k<sup>2</sup>/R<sup>2</sup> is smaller | "
  "The hollow sphere | Both together | It depends on the mass",
  "a = g sin&theta;/(1 + k<sup>2</sup>/R<sup>2</sup>); k<sup>2</sup>/R<sup>2</sup> is 2/5 for a solid "
  "sphere and 2/3 for a shell, so the solid sphere accelerates more.",
  src="2024 bank, rolling without slipping"),
Q("Gravitation",
  "The acceleration due to gravity at the surface of the earth is g. At a depth equal to half the "
  "earth's radius it is:",
  "g/2 | g/4 | 2g/3 | 3g/4",
  "Inside the earth g&prime; = g(1 &minus; d/R), and d = R/2 gives g/2. "
  "The variation is linear below the surface, not inverse square.",
  src="2025 June 25 Shift 1 Q2, escape velocity / depth pair"),
Q("Mechanical Properties of Solids & Fluids",
  "Water flows through a horizontal pipe whose cross-sectional area narrows from 8 cm<sup>2</sup> to "
  "2 cm<sup>2</sup>. If the speed in the wide part is 1 m/s, the speed in the narrow part is:",
  "4 m/s | 2 m/s | 0.25 m/s | 8 m/s",
  "A<sub>1</sub>v<sub>1</sub> = A<sub>2</sub>v<sub>2</sub>: v<sub>2</sub> = 8 &times; 1/2 = 4 m/s.",
  src="2025 May 30 Shift 2 Q9", chk=lambda: 8*1/2),
Q("Mechanical Properties of Solids & Fluids",
  "A body of relative density 2.5 just sinks in a liquid of relative density 0.8 when hollowed out. "
  "The fraction of its total volume that is solid material is:",
  "0.32 | 0.40 | 0.25 | 0.50",
  "Just sinks means the mean density equals the liquid's: 2.5x = 0.8, so x = 0.32.",
  src="2026 April 19 Shift 2 Q2, hollow glass stopper", chk=lambda: 0.8/2.5),
Q("Oscillations & SHM",
  "A particle in simple harmonic motion has amplitude 5 cm and angular frequency 4 rad/s. "
  "Its maximum speed is:",
  "20 cm/s | 80 cm/s | 1.25 cm/s | 10 cm/s",
  "v<sub>max</sub> = A&omega; = 5 &times; 4 = 20 cm/s.",
  src="2025 June 26 Shift 2 Q10", chk=lambda: 5*4),
Q("Waves & Sound",
  "A source of sound of frequency 400 Hz moves towards a stationary observer at 20 m/s. "
  "If the speed of sound is 340 m/s, the observed frequency is:",
  "425 Hz | 377 Hz | 400 Hz | 440 Hz",
  "f&prime; = f v/(v &minus; v<sub>s</sub>) = 400 &times; 340/320 = 425 Hz.",
  src="2022 Q?, Doppler with a moving source", chk=lambda: 400*340/320),
Q("Thermodynamics & Kinetic Theory",
  "The rms speed of the molecules of a gas at 300 K is v. At 1200 K it becomes:",
  "2v | 4v | v/2 | v&radic;2",
  "v<sub>rms</sub> &prop; &radic;T and &radic;(1200/300) = 2.",
  src="2024 bank, rms speed from 200 K to 800 K", chk=lambda: 2),
Q("Thermodynamics & Kinetic Theory",
  "For a diatomic ideal gas the ratio C<sub>P</sub>/C<sub>V</sub> is:",
  "7/5 | 5/3 | 4/3 | 3/2",
  "A diatomic molecule has f = 5, so &gamma; = 1 + 2/f = 7/5.",
  src="2025 June 24 Shift 1 Q7, degrees of freedom"),
Q("Thermodynamics & Kinetic Theory",
  "How much heat is needed to raise the temperature of 500 g of water from 30&deg;C to 80&deg;C? "
  "(c = 4200 J kg<sup>&minus;1</sup> K<sup>&minus;1</sup>)",
  "105 kJ | 210 kJ | 52.5 kJ | 21 kJ",
  "Q = mc&Delta;T = 0.5 &times; 4200 &times; 50 = 105 000 J.",
  src="2025 May 28 Shift 2 Q12", chk=lambda: 0.5*4200*50/1000),
Q("Electrostatics & Capacitors",
  "A 4 &mu;F capacitor is charged to 200 V. The energy stored in it is:",
  "0.08 J | 0.4 J | 0.16 J | 0.04 J",
  "U = &frac12;CV<sup>2</sup> = &frac12; &times; 4 &times; 10<sup>&minus;6</sup> &times; 4 &times; "
  "10<sup>4</sup> = 0.08 J.",
  src="2022 Q?, work done charging a capacitor", chk=lambda: 0.5*4e-6*200**2),
Q("Electrostatics & Capacitors",
  "The electric field inside a uniformly charged conducting spherical shell of radius R, at a "
  "distance r &lt; R from the centre, is:",
  "zero | kQ/r<sup>2</sup> | kQ/R<sup>2</sup> | kQr/R<sup>3</sup>",
  "A Gaussian sphere inside the shell encloses no charge, so the flux and hence the field are zero. "
  "The potential inside is <i>not</i> zero; it equals the surface value.",
  src="2025 June 23 Shift 1 Q1"),
Q("Current Electricity",
  "Three resistors of 4 &Omega;, 6 &Omega; and 12 &Omega; are connected in parallel. "
  "The equivalent resistance is:",
  "2 &Omega; | 22 &Omega; | 3 &Omega; | 1 &Omega;",
  "1/R = 1/4 + 1/6 + 1/12 = 6/12 = 1/2.",
  src="2025 May 27 Shift 2 Q10", chk=lambda: 1/(1/4+1/6+1/12)),
Q("Magnetic Effect of Current & Magnetism",
  "Two long parallel wires 0.5 m apart carry currents of 3 A and 4 A in the same direction. "
  "The force per unit length between them is "
  "(&mu;<sub>0</sub> = 4&pi; &times; 10<sup>&minus;7</sup>):",
  "4.8 &times; 10<sup>&minus;6</sup> N/m, attractive | 4.8 &times; 10<sup>&minus;6</sup> N/m, repulsive | "
  "2.4 &times; 10<sup>&minus;6</sup> N/m, attractive | 9.6 &times; 10<sup>&minus;6</sup> N/m, repulsive",
  "F/l = &mu;<sub>0</sub>I<sub>1</sub>I<sub>2</sub>/2&pi;d = (2 &times; 10<sup>&minus;7</sup> &times; 12)/0.5 "
  "= 4.8 &times; 10<sup>&minus;6</sup> N/m. Like currents attract.",
  src="2024 bank, parallel wires", chk=lambda: 2e-7*3*4/0.5),
Q("Magnetic Effect of Current & Magnetism",
  "A rectangular coil of 100 turns and area 0.01 m<sup>2</sup> carries 2 A in a field of 0.5 T, with "
  "its plane parallel to the field. The torque on it is:",
  "1 N m | 0 | 0.5 N m | 2 N m",
  "&tau; = NIAB sin&theta; with &theta; measured from the <i>normal</i>. The plane is parallel to B, so "
  "the normal is perpendicular to it and &theta; = 90&deg;: &tau; = 100 &times; 2 &times; 0.01 &times; 0.5.",
  src="2022 Q?, torque on a rectangular loop", chk=lambda: 100*2*0.01*0.5),
Q("EMI, AC & EM Waves",
  "A conducting rod 0.4 m long moves at 5 m/s perpendicular to a 0.2 T magnetic field. "
  "The emf induced across its ends is:",
  "0.4 V | 0.04 V | 4 V | 1 V",
  "&epsilon; = Blv = 0.2 &times; 0.4 &times; 5 = 0.4 V.",
  src="2026 April 19 Shift 1, induced emf item", chk=lambda: 0.2*0.4*5),
Q("EMI, AC & EM Waves",
  "A series LCR circuit has L = 2 H and C = 8 &mu;F. Its resonant angular frequency is:",
  "250 rad/s | 500 rad/s | 125 rad/s | 1000 rad/s",
  "&omega;<sub>0</sub> = 1/&radic;(LC) = 1/&radic;(2 &times; 8 &times; 10<sup>&minus;6</sup>) = "
  "1/(4 &times; 10<sup>&minus;3</sup>) = 250 rad/s.",
  src="2024 bank, LC oscillator", chk=lambda: 1/(2*8e-6)**0.5),
Q("EMI, AC & EM Waves",
  "An electromagnetic wave travels through a medium at 2 &times; 10<sup>8</sup> m/s. "
  "If the medium is non-magnetic, its dielectric constant is:",
  "2.25 | 1.5 | 4 | 9",
  "n = c/v = 1.5 and n = &radic;(&epsilon;<sub>r</sub>&mu;<sub>r</sub>) with &mu;<sub>r</sub> = 1, so "
  "&epsilon;<sub>r</sub> = 2.25.",
  src="2024 bank, EM wave speed 1.5 &times; 10&#8312;", chk=lambda: (3e8/2e8)**2),
Q("Ray Optics & Optical Instruments",
  "A glass prism has refractive index 1.5. The critical angle for light passing from the glass "
  "into air is approximately:",
  "42&deg; | 30&deg; | 48&deg; | 60&deg;",
  "sin C = 1/n = 0.667, so C &asymp; 41.8&deg;.",
  src="2026 May 25 Shift 1, prism item", chk=lambda: 41.8),
Q("Wave Optics",
  "Light of wavelength 600 nm falls normally on a single slit of width 0.3 mm. The angular width "
  "of the central maximum is:",
  "4 &times; 10<sup>&minus;3</sup> rad | 2 &times; 10<sup>&minus;3</sup> rad | "
  "8 &times; 10<sup>&minus;3</sup> rad | 1 &times; 10<sup>&minus;3</sup> rad",
  "The central maximum spans 2&lambda;/a = 2 &times; 600 &times; 10<sup>&minus;9</sup>/"
  "(0.3 &times; 10<sup>&minus;3</sup>) = 4 &times; 10<sup>&minus;3</sup> rad.",
  src="2022 Q?, microwave on a slit", chk=lambda: 2*600e-9/0.3e-3),
Q("Wave Optics",
  "Unpolarised light passes through two polaroids whose axes are at 60&deg;. The fraction of the "
  "incident intensity that emerges is:",
  "1/8 | 1/4 | 1/2 | 3/8",
  "The first polaroid halves the intensity; Malus's law then gives cos<sup>2</sup>60&deg; = 1/4, "
  "so the product is 1/8.",
  src="2022 Q?, polarisation", chk=lambda: 0.5*0.25),
Q("Dual Nature & Photoelectric Effect",
  "An electron is accelerated from rest through 400 V. Its de Broglie wavelength is approximately:",
  "0.61 &Aring; | 1.23 &Aring; | 0.31 &Aring; | 2.45 &Aring;",
  "&lambda; = 12.27/&radic;V &Aring; = 12.27/20 = 0.61 &Aring;.",
  src="2025 May 26 Shift 2 Q3", chk=lambda: 12.27/400**0.5),
Q("Atoms & Nuclei",
  "The shortest wavelength of the Lyman series of hydrogen is 912 &Aring;. The shortest wavelength "
  "of the Balmer series is:",
  "3648 &Aring; | 1824 &Aring; | 912 &Aring; | 456 &Aring;",
  "The series limit has 1/&lambda; = R/n<sup>2</sup>, so &lambda; &prop; n<sup>2</sup> and the Balmer "
  "limit is 4 times the Lyman limit.",
  src="2024 bank, ratio of Balmer to Lyman shortest wavelengths", chk=lambda: 912*4),
Q("Atoms & Nuclei",
  "The binding energy per nucleon is greatest for nuclei of mass number near:",
  "56 | 4 | 120 | 238",
  "The binding-energy-per-nucleon curve peaks around iron, A &asymp; 56, which is why both fission "
  "of heavy nuclei and fusion of light ones release energy.",
  src="2024 bank, nucleus of highest binding energy per nucleon"),
Q("Semiconductors & Logic Gates",
  "When the temperature of an intrinsic semiconductor is raised, its electrical resistance:",
  "decreases, because more electrons reach the conduction band | "
  "increases, as in a metal | stays the same | first rises and then falls",
  "Thermal energy promotes electrons across the small gap, so the carrier concentration rises "
  "faster than the mobility falls. This is the opposite of a metal.",
  src="2023 Q2, electrons in the conduction band with temperature"),
Q("Semiconductors & Logic Gates",
  "A Zener diode used as a voltage regulator is operated:",
  "in reverse bias, in the breakdown region | in forward bias, above the knee | "
  "in reverse bias, below breakdown | in forward bias, below the knee",
  "In breakdown the voltage across the Zener stays almost constant while the current through it "
  "varies, which is exactly what a regulator needs.",
  src="2024 bank, reverse biased Zener"),
]

T3 = [
Q("Units, Dimensions & Errors",
  "Which pair of quantities has the same dimensions?",
  "Work and torque | Force and momentum | Pressure and force | Power and energy",
  "Both work and torque are ML<sup>2</sup>T<sup>&minus;2</sup>; they differ as vectors, not in dimensions.",
  src="2024 bank, dimensions of self-inductance / magnetic flux"),
Q("Kinematics",
  "A projectile is launched at 20 m/s at 30&deg; to the horizontal. Its maximum height is "
  "(g = 10 m/s<sup>2</sup>):",
  "5 m | 10 m | 2.5 m | 20 m",
  "H = u<sup>2</sup>sin<sup>2</sup>&theta;/2g = 400 &times; 0.25/20 = 5 m.",
  src="2025 May 26 Shift 1 Q10", chk=lambda: 20**2*0.25/20),
Q("Laws of Motion & Friction",
  "A car takes a circular turn of radius 50 m on a level road. If &mu; = 0.4, the greatest speed at "
  "which it can turn without skidding is (g = 10 m/s<sup>2</sup>):",
  "14.1 m/s | 20 m/s | 10 m/s | 28.3 m/s",
  "The friction supplies the centripetal force: v<sub>max</sub> = &radic;(&mu;rg) = &radic;200 "
  "&asymp; 14.1 m/s.",
  src="2024 bank, circular motion item", chk=lambda: (0.4*50*10)**0.5),
Q("Work, Energy and Power",
  "A pump raises 600 kg of water through 10 m in 1 minute. Its output power is "
  "(g = 10 m/s<sup>2</sup>):",
  "1000 W | 600 W | 6000 W | 100 W",
  "W = mgh = 600 &times; 10 &times; 10 = 60 000 J in 60 s.",
  src="2025 June 24 Shift 1 Q5, heat supplied at 1000 W", chk=lambda: 600*10*10/60),
Q("Impulse, Momentum & Collisions",
  "A ball dropped from 5 m rebounds to 1.25 m. The coefficient of restitution with the floor is:",
  "0.5 | 0.25 | 0.75 | 0.2",
  "h<sub>1</sub> = e<sup>2</sup>h<sub>0</sub>, so e = &radic;(1.25/5) = 0.5.",
  src="2022 Q?, ball falling with e = 3/4", chk=lambda: (1.25/5)**0.5),
Q("Rotational Motion",
  "The moment of inertia of a uniform rod of mass M and length L about an axis through one end and "
  "perpendicular to it is:",
  "ML<sup>2</sup>/3 | ML<sup>2</sup>/12 | ML<sup>2</sup>/2 | ML<sup>2</sup>",
  "About the centre it is ML<sup>2</sup>/12; the parallel axis theorem adds M(L/2)<sup>2</sup>, "
  "giving ML<sup>2</sup>/12 + ML<sup>2</sup>/4 = ML<sup>2</sup>/3.",
  src="2024 bank, moment of inertia of a cube about an edge"),
Q("Gravitation",
  "A satellite in a circular orbit has kinetic energy K. Its total energy is:",
  "&minus;K | +K | &minus;2K | &minus;K/2",
  "For a circular orbit U = &minus;2K, so E = K + U = &minus;K.",
  src="2024 bank, kinetic energy of a satellite is E"),
Q("Mechanical Properties of Solids & Fluids",
  "A steel rod is clamped rigidly at both ends and then heated through &Delta;T. "
  "The thermal stress developed is:",
  "Y&alpha;&Delta;T, independent of the length | Y&alpha;&Delta;T/L | &alpha;&Delta;T/Y | YL&alpha;&Delta;T",
  "The rod would have expanded by &alpha;L&Delta;T; the clamps compress it back by the same amount, "
  "so the strain is &alpha;&Delta;T and the stress is Y&alpha;&Delta;T. The length cancels.",
  src="2026 May 27 Shift 2, clamped steel rod"),
Q("Mechanical Properties of Solids & Fluids",
  "Eight identical spherical drops of mercury, each at potential V, coalesce into one large drop. "
  "The potential of the large drop is:",
  "4V | 2V | 8V | V",
  "Charge becomes 8q and radius 8<sup>1/3</sup>r = 2r, so V&prime; = k(8q)/(2r) = 4V.",
  src="2025 June 24 Shift 1 Q2", chk=lambda: 4),
Q("Oscillations & SHM",
  "A block of mass 2 kg on a spring of force constant 200 N/m executes SHM. Its time period is:",
  "2&pi;/10 s | &pi;/10 s | 2&pi;/5 s | &pi;/5 s",
  "T = 2&pi;&radic;(m/k) = 2&pi;&radic;(2/200) = 2&pi;/10 s.",
  src="2026 May 25 Shift 2 Q3, spring-block SHM"),
Q("Waves & Sound",
  "In a resonance tube the first two resonances occur at air column lengths of 20 cm and 62 cm with "
  "a 400 Hz fork. The speed of sound is:",
  "336 m/s | 320 m/s | 160 m/s | 400 m/s",
  "&lambda; = 2(62 &minus; 20) = 84 cm, which removes the end correction. v = f&lambda; = "
  "400 &times; 0.84 = 336 m/s.",
  src="2022 Q2, resonance column at 24 cm and 78 cm", chk=lambda: 400*2*(0.62-0.20)),
Q("Thermodynamics & Kinetic Theory",
  "An ideal gas is taken through a cycle and returns to its initial state. Over the whole cycle:",
  "&Delta;U = 0, so the heat absorbed equals the work done | &Delta;U equals the work done | "
  "the heat absorbed is zero | the work done is zero",
  "Internal energy is a state function, so it returns to its starting value and &Delta;Q = W.",
  src="2024 bank, cycle ABCDA for a monatomic gas"),
Q("Thermodynamics & Kinetic Theory",
  "A gas mixture has an average of 6 degrees of freedom per molecule. The ratio &gamma; for it is:",
  "4/3 | 7/5 | 5/3 | 3/2",
  "&gamma; = 1 + 2/f = 1 + 2/6 = 4/3.",
  src="2025 June 24 Shift 1 Q7", chk=lambda: 1+2/6),
Q("Thermodynamics & Kinetic Theory",
  "A metal sphere of surface area A radiates at absolute temperature T. If its temperature is "
  "doubled, the power it radiates becomes:",
  "16 times | 4 times | 2 times | 8 times",
  "Stefan's law gives P &prop; T<sup>4</sup>, and 2<sup>4</sup> = 16.",
  src="2024 bank, Stefan's law item", chk=lambda: 16),
Q("Electrostatics & Capacitors",
  "A 6 &mu;F capacitor charged to 100 V is connected across an identical uncharged capacitor. "
  "The energy lost in the process is:",
  "15 mJ | 30 mJ | 7.5 mJ | 0",
  "U<sub>i</sub> = &frac12;(6&mu;)(100)<sup>2</sup> = 30 mJ. The charge is shared, the voltage halves, "
  "and U<sub>f</sub> = 2 &times; &frac12;(6&mu;)(50)<sup>2</sup> = 15 mJ. Exactly half is always lost.",
  src="2025 June 26 Shift 2 Q2", chk=lambda: 0.5*6e-6*100**2*1000/2),
Q("Electrostatics & Capacitors",
  "An electric dipole of moment p is placed in a uniform field E with its axis at 30&deg; to the field. "
  "The torque on it is:",
  "pE/2 | pE | pE&radic;3/2 | 0",
  "&tau; = pE sin&theta; = pE sin30&deg; = pE/2.",
  src="2024 bank, dipole in a field"),
Q("Current Electricity",
  "A battery of emf 12 V and internal resistance 2 &Omega; is connected across a 4 &Omega; resistor. "
  "The terminal voltage is:",
  "8 V | 12 V | 4 V | 6 V",
  "I = 12/(4 + 2) = 2 A, so V = IR = 2 &times; 4 = 8 V.",
  src="2026 June 26 Shift 1, coil across a 12 V battery", chk=lambda: 12/6*4),
Q("Magnetic Effect of Current & Magnetism",
  "The magnetic field at a distance of 0.2 m from a long straight wire carrying 10 A is "
  "(&mu;<sub>0</sub> = 4&pi; &times; 10<sup>&minus;7</sup>):",
  "1.0 &times; 10<sup>&minus;5</sup> T | 2.0 &times; 10<sup>&minus;5</sup> T | "
  "5.0 &times; 10<sup>&minus;6</sup> T | 1.0 &times; 10<sup>&minus;4</sup> T",
  "B = &mu;<sub>0</sub>I/2&pi;r = (2 &times; 10<sup>&minus;7</sup> &times; 10)/0.2 = "
  "1.0 &times; 10<sup>&minus;5</sup> T.",
  src="2024 bank, long straight wire", chk=lambda: 2e-7*10/0.2),
Q("Magnetic Effect of Current & Magnetism",
  "For a diamagnetic substance, the magnetic susceptibility is:",
  "small and negative, and nearly independent of temperature | large and positive | "
  "small and positive | zero at all temperatures",
  "Diamagnetism arises from induced moments opposing the field, so &chi; is small and negative; "
  "unlike paramagnetism it does not follow Curie's law.",
  src="2023 Q?, variation of magnetic susceptibility with temperature"),
Q("EMI, AC & EM Waves",
  "The mutual inductance of two coils is 0.5 H. If the current in one changes at 4 A/s, the emf "
  "induced in the other is:",
  "2 V | 0.125 V | 8 V | 0.5 V",
  "&epsilon; = M dI/dt = 0.5 &times; 4 = 2 V.",
  src="2024 bank, two co-axial solenoids", chk=lambda: 0.5*4),
Q("EMI, AC & EM Waves",
  "In a purely inductive a.c. circuit, the current:",
  "lags the voltage by &pi;/2 | leads the voltage by &pi;/2 | is in phase with the voltage | "
  "lags the voltage by &pi;/4",
  "For an inductor V = L dI/dt, so the voltage peaks a quarter cycle before the current.",
  src="2024 bank, AC circuit with inductor, capacitor and resistor"),
Q("EMI, AC & EM Waves",
  "Arrange in order of increasing frequency: infrared, X-rays, microwaves, visible light.",
  "microwaves, infrared, visible, X-rays | infrared, microwaves, visible, X-rays | "
  "X-rays, visible, infrared, microwaves | visible, infrared, microwaves, X-rays",
  "The spectrum runs radio, microwave, infrared, visible, ultraviolet, X-ray, gamma in order of "
  "increasing frequency.",
  src="2022 Q?, electromagnetic spectrum"),
Q("Ray Optics & Optical Instruments",
  "An astronomical telescope in normal adjustment has objective and eyepiece focal lengths of "
  "100 cm and 5 cm. Its magnifying power and length are:",
  "20 and 105 cm | 20 and 95 cm | 5 and 105 cm | 500 and 105 cm",
  "M = f<sub>o</sub>/f<sub>e</sub> = 20 and L = f<sub>o</sub> + f<sub>e</sub> = 105 cm.",
  src="2024 bank, telescope magnifying power 9", chk=lambda: 20),
Q("Wave Optics",
  "A Young's double slit apparatus is immersed in water of refractive index 4/3. The fringe width:",
  "decreases to three quarters of its value in air | increases by four thirds | is unchanged | "
  "becomes four times as large",
  "&beta; = &lambda;D/d and the wavelength in the medium is &lambda;/n, so &beta; is divided by 4/3.",
  src="2022 Q?, YDSE in a medium of refractive index"),
Q("Wave Optics",
  "Which observation cannot be explained by Huygens' wave construction alone?",
  "Polarisation of light | Reflection | Refraction | Interference",
  "Huygens' construction handles reflection, refraction, interference and diffraction, but the "
  "transverse nature of light - and so polarisation - is outside it.",
  src="2024 bank, property not explained by Huygens' construction"),
Q("Dual Nature & Photoelectric Effect",
  "In a photoelectric experiment the intensity of the incident light is doubled while its "
  "frequency is unchanged. Then:",
  "the photocurrent doubles but the maximum kinetic energy is unchanged | "
  "both the photocurrent and the maximum kinetic energy double | "
  "the maximum kinetic energy doubles but the photocurrent is unchanged | neither changes",
  "Intensity fixes how many photons arrive and so how many electrons are emitted; frequency alone "
  "fixes the energy of each.",
  src="2025 May 26 Shift 2 Q4"),
Q("Atoms & Nuclei",
  "An electron beam of 12.5 eV bombards hydrogen atoms in the ground state. The number of distinct "
  "spectral lines that can appear is:",
  "3 | 6 | 1 | 10",
  "12.5 eV can lift the electron to n = 3 (needing 12.09 eV) but not n = 4 (12.75 eV). "
  "The number of lines from level n is n(n &minus; 1)/2 = 3.",
  src="2022 Q?, 12.5 eV electron beam on hydrogen", chk=lambda: 3*2//2),
Q("Atoms & Nuclei",
  "The activity of a radioactive sample falls to one-eighth of its initial value in 9 days. "
  "Its half-life is:",
  "3 days | 4.5 days | 1.5 days | 9 days",
  "One eighth is three half-lives, so T<sub>1/2</sub> = 9/3 = 3 days.",
  src="2023 Q3, reduced to 1/8 in 3 days", chk=lambda: 9/3),
Q("Semiconductors & Logic Gates",
  "In a p-type semiconductor the majority carriers are:",
  "holes, produced by trivalent acceptor impurities | electrons, from pentavalent donors | "
  "protons | negative ions",
  "A trivalent dopant leaves a vacancy in the bonding, which behaves as a mobile positive carrier. "
  "The crystal as a whole stays electrically neutral.",
  src="2024 bank, doping item"),
Q("Semiconductors & Logic Gates",
  "The Boolean expression <span style='text-decoration:overline'>A</span> + "
  "<span style='text-decoration:overline'>B</span> is equivalent to:",
  "<span style='text-decoration:overline'>A&middot;B</span> | "
  "<span style='text-decoration:overline'>A+B</span> | A&middot;B | A + B",
  "By De Morgan's law the complement of a product is the sum of the complements.",
  src="2022 Q?, De Morgan's law in a gate network"),
]

TESTS = [T1, T2, T3]

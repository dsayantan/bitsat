# -*- coding: utf-8 -*-
"""Chemistry concepts - inorganic and organic."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concept_kit import C, CH
from doc_lib import f, sup, sub, rt, dm

CHAPTERS = [

CH("p-, d- and f-block Elements", [
 C("Coordination number and the formula of a complex",
   "Count the donor atoms, not the ligands: a bidentate ligand contributes two.",
   formula=dm("[Co(en)<sub>2</sub>Cl<sub>2</sub>]<sup>+</sup>: 2 &times; 2 + 2 = 6"),
   ex=("Find the coordination number of the metal in [Co(en)<sub>2</sub>Cl<sub>2</sub>]<sup>+</sup>.",
       "en is bidentate, so two of them give four donor atoms; the two chlorides give two more.",
       "6"),
   trap="Counting ligands. en, ox and EDTA are not monodentate."),
 C("Oxidation number of the central metal",
   "Charge on the complex = oxidation number + sum of ligand charges.",
   ex=("Find the oxidation state of Cr in K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>.",
       "2(+1) + 2x + 7(&minus;2) = 0.",
       "+6")),
 C("Crystal field theory and colour",
   "&Delta;<sub>o</sub> decides high or low spin; the complement of the absorbed colour is the colour seen.",
   formula=dm("spectrochemical series: I<sup>&minus;</sup> &lt; Br<sup>&minus;</sup> &lt; Cl<sup>&minus;</sup> &lt; F<sup>&minus;</sup> &lt; OH<sup>&minus;</sup> &lt; H<sub>2</sub>O &lt; NH<sub>3</sub> &lt; en &lt; CN<sup>&minus;</sup> &lt; CO"),
   detail="A strong-field ligand raises &Delta;<sub>o</sub>, so the absorption moves to shorter wavelength. "
          "A d<sup>0</sup> or d<sup>10</sup> ion has no d&ndash;d transition and is colourless - Zn<sup>2+</sup>, Sc<sup>3+</sup>, Cu<sup>+</sup>.",
   ex=("[Ti(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> absorbs at 500 nm. Which ligand would move the absorption to shorter wavelength?",
       "A stronger field ligand raises &Delta;, and E = hc/&lambda;.",
       "CN<sup>&minus;</sup> (or any ligand higher in the series)")),
 C("Spin-only magnetic moment",
   "&mu; = &radic;(n(n+2)) BM, with n the number of unpaired electrons.",
   formula=dm("&mu; = " + rt("n(n + 2)") + " BM &nbsp;&nbsp; n = 1,2,3,4,5 &rarr; 1.73, 2.83, 3.87, 4.90, 5.92"),
   ex=("Find the spin-only magnetic moment of Fe<sup>3+</sup>.",
       "Fe<sup>3+</sup> is d<sup>5</sup>, high spin, so n = 5. &radic;35.",
       "&asymp; 5.92 BM")),
 C("Isomerism in complexes",
   "Ionisation, hydrate, linkage and coordination isomerism; plus geometrical and optical.",
   detail="Linkage isomerism needs an ambidentate ligand - NO<sub>2</sub><sup>&minus;</sup>, SCN<sup>&minus;</sup>, CN<sup>&minus;</sup>. "
          "An octahedral MA<sub>4</sub>B<sub>2</sub> has exactly two geometrical isomers, cis and trans.",
   ex=("How many geometrical isomers does [Cr(NH<sub>3</sub>)<sub>4</sub>Cl<sub>2</sub>]<sup>+</sup> have?",
       "MA<sub>4</sub>B<sub>2</sub> octahedral.",
       "2 - cis and trans")),
 C("Transition metal trends",
   "Variable oxidation states, coloured ions, catalytic behaviour, complex formation - all from the partly filled d subshell.",
   detail="Mn shows the widest range of oxidation states (+2 to +7) because it has the most unpaired "
          "d electrons available. The lanthanoid contraction makes the 4d and 5d elements of a group "
          "nearly the same size."),
 C("The p-block, group by group",
   "The inert pair effect makes the lower oxidation state more stable down a group.",
   detail="Ge(II) is a reducing agent while Pb(IV) is an oxidant, because +2 is stable for Pb and +4 "
          "for Ge. Interhalogens, oxoacids of P and S, and the oxides of nitrogen are the recurring topics.",
   ex=("Why is Ge(II) a reducing agent while Pb(IV) is an oxidant?",
       "Down group 14 the inert pair effect stabilises +2; Ge prefers +4 and Pb prefers +2.",
       "The inert pair effect")),
 C("Oxoacids and the P&ndash;OH count",
   "The number of ionisable hydrogens equals the number of P&ndash;OH groups, not the total H.",
   ex=("How many P&ndash;OH bonds does pyrophosphoric acid H<sub>4</sub>P<sub>2</sub>O<sub>7</sub> have?",
       "Two P atoms, each carrying two OH, with one bridging O and two P=O.",
       "4")),
]),

CH("Hydrogen & s-block Elements", [
 C("Types of hydride",
   "Ionic with s-block, covalent with p-block, metallic (interstitial) with most d- and f-block metals.",
   detail="Groups 7, 8 and 9 leave a gap - the hydride gap. Ionic hydrides react with water "
          "to give hydrogen and the metal hydroxide.",
   ex=("What do ionic hydrides give with water?",
       "NaH + H<sub>2</sub>O &rarr; NaOH + H<sub>2</sub>.",
       "A metal hydroxide and hydrogen gas")),
 C("Ortho and para hydrogen",
   "Same chemistry, different nuclear spin alignment - and so different physical properties.",
   ex=("Ortho and para forms of hydrogen have:",
       "The spins of the two nuclei are parallel in ortho and opposed in para.",
       "Different nuclear spins, identical chemical properties")),
 C("Hydrogen peroxide",
   "An open-book structure, and both an oxidising and a reducing agent.",
   detail="It oxidises PbS to PbSO<sub>4</sub> and reduces acidified KMnO<sub>4</sub> - so whether it "
          "acts as oxidant or reductant depends entirely on what it meets.",
   ex=("Is H<sub>2</sub>O<sub>2</sub> an oxidising or a reducing agent?",
       "Oxygen is at &minus;1, midway between 0 and &minus;2, so it can go either way.",
       "Both")),
 C("Hardness of water",
   "Temporary hardness is bicarbonate and boils out; permanent hardness is sulphate and chloride.",
   detail="Permanent hardness is removed by washing soda or by an ion exchanger; Calgon "
          "(sodium hexametaphosphate) sequesters Ca<sup>2+</sup> instead of precipitating it.",
   ex=("Which salt causes permanent hardness?",
       "Calcium and magnesium sulphates and chlorides, which boiling cannot remove.",
       "CaSO<sub>4</sub> (or MgSO<sub>4</sub>, CaCl<sub>2</sub>)")),
 C("Thermal stability down a group",
   "Carbonates and nitrates of the heavier alkali/alkaline earth metals are more stable.",
   detail="Lithium is the exception everywhere: LiNO<sub>3</sub> decomposes to Li<sub>2</sub>O, NO<sub>2</sub> and O<sub>2</sub>, "
          "while the other alkali nitrates give the nitrite and O<sub>2</sub>.",
   ex=("What does thermal decomposition of LiNO<sub>3</sub> give?",
       "Li is small and polarising, so it behaves like an alkaline earth metal.",
       "Li<sub>2</sub>O, NO<sub>2</sub> and O<sub>2</sub>")),
 C("Diagonal relationship",
   "Li resembles Mg, Be resembles Al, B resembles Si - similar charge density.",
   detail="It is why BeCl<sub>2</sub> and AlCl<sub>3</sub> are both covalent and both Lewis acids.")
]),

CH("Periodic Table & Periodicity", [
 C("Atomic and ionic radius",
   "Falls across a period, rises down a group; a cation is smaller than its atom, an anion larger.",
   ex=("Order the ionic radii of N<sup>3&minus;</sup>, O<sup>2&minus;</sup> and F<sup>&minus;</sup>.",
       "All isoelectronic (10 electrons); the more protons, the tighter the pull.",
       "N<sup>3&minus;</sup> &gt; O<sup>2&minus;</sup> &gt; F<sup>&minus;</sup>")),
 C("Isoelectronic species",
   "Same electron count, so size is decided by nuclear charge alone.",
   ex=("Cl<sup>&minus;</sup> and K<sup>+</sup> are isoelectronic. Which is larger?",
       "Both have 18 electrons; K has 19 protons, Cl 17.",
       "Cl<sup>&minus;</sup>")),
 C("Ionisation enthalpy",
   "Rises across a period, falls down a group - with the two famous dips.",
   detail="Be &gt; B because B loses a p electron from a filled s; N &gt; O because O must "
          "pair up an electron. The same two dips appear in every period."),
 C("Electronegativity and electron affinity",
   "Fluorine is the most electronegative; chlorine has the most negative electron affinity.",
   detail="F's small size makes its incoming electron crowded, which is why Cl beats it on "
          "electron affinity even though F wins on electronegativity.",
   ex=("Which of Na, F, O, Cl is the most electronegative?",
       "Top right of the periodic table, excluding noble gases.",
       "F")),
 C("Acidic and basic character of oxides",
   "Metal oxides are basic, non-metal oxides acidic, and acidity rises with the oxidation state.",
   ex=("Order the acidity of Na<sub>2</sub>O, MgO, Al<sub>2</sub>O<sub>3</sub>, SO<sub>3</sub>.",
       "Left to right across the period, basic &rarr; amphoteric &rarr; acidic.",
       "Na<sub>2</sub>O &lt; MgO &lt; Al<sub>2</sub>O<sub>3</sub> &lt; SO<sub>3</sub>")),
]),

CH("GOC, Hydrocarbons & Aromaticity", [
 C("Inductive, resonance and hyperconjugation",
   "Inductive dies out over three bonds; resonance does not, and it is stronger.",
   detail="More alkyl groups means more hyperconjugation, so carbocation stability runs "
          "3&deg; &gt; 2&deg; &gt; 1&deg; &gt; CH<sub>3</sub><sup>+</sup>. A benzylic or allylic cation beats all of them, "
          "because resonance delocalises the charge."),
 C("IUPAC nomenclature",
   "Longest chain containing the principal group, lowest locants, alphabetical prefixes.",
   ex=("Name CH<sub>3</sub>&ndash;CH<sub>2</sub>&ndash;CH(CH<sub>3</sub>)&ndash;CH<sub>2</sub>&ndash;CH<sub>3</sub>.",
       "Five carbons in the chain, methyl on C-3.",
       "3-methylpentane")),
 C("Markovnikov and the peroxide effect",
   "HX adds so the H goes to the carbon with more hydrogens - unless peroxides are present and the halogen is Br.",
   ex=("What does C<sub>6</sub>H<sub>5</sub>CH=CHCH<sub>3</sub> give with HBr?",
       "The benzylic carbocation is the more stable, so Br<sup>&minus;</sup> ends up next to the ring.",
       "C<sub>6</sub>H<sub>5</sub>CHBrCH<sub>2</sub>CH<sub>3</sub>")),
 C("Aromaticity - H&uuml;ckel's rule",
   "Cyclic, planar, fully conjugated and (4n + 2) &pi; electrons.",
   detail="Benzene 6, cyclopentadienyl anion 6, tropylium cation 6 - all aromatic. "
          "Cyclobutadiene has 4 and is antiaromatic."),
 C("Electrophilic aromatic substitution",
   "&ndash;OH, &ndash;NH<sub>2</sub>, &ndash;R activate and direct ortho/para; &ndash;NO<sub>2</sub>, &ndash;CN, &ndash;COOH deactivate and direct meta.",
   detail="Halogens are the odd ones: deactivating (inductive) but ortho/para directing (resonance).",
   ex=("Which of benzene, toluene, nitrobenzene and chlorobenzene undergoes electrophilic substitution fastest?",
       "The most activated ring.",
       "Toluene")),
 C("Side-chain halogenation against ring halogenation",
   "Cl<sub>2</sub> with light or heat attacks the side chain; with a Lewis acid it attacks the ring.",
   ex=("Toluene + Cl<sub>2</sub> under boiling conditions gives benzotrichloride, which with water gives:",
       "Three chlorines on one carbon hydrolyse to a &ndash;CHO, then further.",
       "Benzoic acid (via benzaldehyde)")),
]),

CH("Haloalkanes & Haloarenes", [
 C("S<sub>N</sub>1 against S<sub>N</sub>2",
   "S<sub>N</sub>1 goes through a carbocation and racemises; S<sub>N</sub>2 is one step and inverts.",
   formula=dm("S<sub>N</sub>1 rate = k[RX] &nbsp;&nbsp; S<sub>N</sub>2 rate = k[RX][Nu<sup>&minus;</sup>]"),
   detail="3&deg; halides go S<sub>N</sub>1, 1&deg; go S<sub>N</sub>2, 2&deg; do either depending on the solvent. "
          "A polar protic solvent favours S<sub>N</sub>1; a polar aprotic one favours S<sub>N</sub>2.",
   ex=("Which halide gives the same product by both S<sub>N</sub>1 and S<sub>N</sub>2?",
       "One whose carbon bearing the halogen is not a stereocentre, so inversion and racemisation are indistinguishable.",
       "A methyl or primary halide, or any achiral one")),
 C("Why haloarenes are unreactive",
   "The C&ndash;X bond has partial double-bond character from resonance with the ring, and the carbon is sp<sup>2</sup>.",
   detail="Substitution needs forcing conditions, or a strongly electron-withdrawing group ortho/para "
          "to the halogen."),
 C("Elimination and Saytzeff's rule",
   "The more substituted alkene is the major product.",
   ex=("Which halide gives the greatest number of isomeric alkenes on dehydrohalogenation?",
       "The one with the most distinct &beta;-hydrogens on different carbons.",
       "2-bromo-2-methylbutane-type skeletons give the most")),
 C("Named reactions to recognise",
   "Wurtz doubles the chain, Grignard builds it, Sandmeyer swaps a diazonium for a halogen.",
   detail="Finkelstein swaps Cl/Br for I in acetone; Swarts puts F in using AgF or SbF<sub>3</sub>.")
]),

CH("Alcohols, Phenols & Ethers", [
 C("Acidity: phenol beats alcohol beats water? No - phenol beats water beats alcohol",
   "The phenoxide ion is resonance stabilised; an alkoxide is not.",
   detail="Electron-withdrawing groups on the ring make phenol still more acidic - picric acid "
          "(2,4,6-trinitrophenol) is strong enough to dissolve in NaHCO<sub>3</sub>, which ordinary phenols are not.",
   ex=("Why does phenol not undergo nucleophilic substitution easily?",
       "The C&ndash;O bond has partial double-bond character from resonance with the ring.",
       "Because of resonance, the C&ndash;O bond is strengthened")),
 C("Preparation of ethers",
   "Williamson synthesis: alkoxide + primary alkyl halide. With a 3&deg; halide it eliminates instead.",
   ex=("Which method is useful for the synthesis of an unsymmetrical ether?",
       "The alkoxide must meet a primary halide.",
       "Williamson synthesis")),
 C("Reactions of phenol",
   "Bromine water gives the 2,4,6-tribromo compound immediately, and a white precipitate.",
   ex=("What is the major product when phenol reacts with bromine water?",
       "&ndash;OH is so strongly activating that all three free ortho/para positions react.",
       "2,4,6-tribromophenol")),
 C("Distinguishing 1&deg;, 2&deg; and 3&deg; alcohols",
   "Lucas reagent (conc. HCl + ZnCl<sub>2</sub>): 3&deg; turbid at once, 2&deg; in minutes, 1&deg; only on heating.",
   detail="Victor Meyer's test and oxidation products (aldehyde, ketone, no reaction) do the same job."),
 C("Industrial methanol",
   "CO + 2H<sub>2</sub> over a ZnO&ndash;Cr<sub>2</sub>O<sub>3</sub> catalyst at high pressure.",
   ex=("What is X in X: CO + 2H<sub>2</sub> &rarr; CH<sub>3</sub>OH?",
       "The reaction needs a catalyst, not a reagent.",
       "ZnO&ndash;Cr<sub>2</sub>O<sub>3</sub> (with heat and pressure)")),
]),

CH("Aldehydes, Ketones & Carboxylic Acids", [
 C("Nucleophilic addition to the carbonyl",
   "Aldehydes are more reactive than ketones - less steric hindrance and less electron donation.",
   detail="Reactivity: HCHO &gt; CH<sub>3</sub>CHO &gt; CH<sub>3</sub>COCH<sub>3</sub> &gt; C<sub>6</sub>H<sub>5</sub>COCH<sub>3</sub>."),
 C("Distinguishing tests",
   "Tollens and Fehling pick out aldehydes; iodoform picks out the CH<sub>3</sub>CO&ndash; group.",
   detail="Iodoform is positive for acetaldehyde, all methyl ketones, ethanol and any "
          "CH<sub>3</sub>CH(OH)&ndash; alcohol - because they oxidise to a methyl ketone first.",
   ex=("Which of ethanol, propanol, methanol and butan-2-ol gives a positive iodoform test?",
       "Ethanol and butan-2-ol both carry CH<sub>3</sub>CH(OH)&ndash;.",
       "Ethanol (and butan-2-ol)")),
 C("Aldol and Cannizzaro",
   "Aldol needs an &alpha;-hydrogen; Cannizzaro happens precisely when there is none.",
   detail="HCHO and C<sub>6</sub>H<sub>5</sub>CHO have no &alpha;-H and so disproportionate under strong base."),
 C("Acidity of carboxylic acids",
   "Carboxylate resonance is why they are far more acidic than alcohols or phenols.",
   detail="Electron-withdrawing groups near the &ndash;COOH raise the acidity, and the effect falls "
          "off sharply with distance: HCOOH &gt; CH<sub>3</sub>COOH, and ClCH<sub>2</sub>COOH &gt; CH<sub>3</sub>COOH."),
 C("Oxidation of a side chain",
   "CrO<sub>3</sub> in acetic anhydride stops at the aldehyde; KMnO<sub>4</sub> goes all the way to the acid.",
   ex=("Benzene + CH<sub>3</sub>X/AlCl<sub>3</sub>, then CrO<sub>3</sub> in (CH<sub>3</sub>CO)<sub>2</sub>O and H<sub>3</sub>O<sup>+</sup>. Find the product.",
       "Friedel&ndash;Crafts gives toluene; the mild oxidant takes the methyl to &ndash;CHO and no further (&Eacute;tard-type control).",
       "Benzaldehyde")),
]),

CH("Amines & Nitrogen Compounds", [
 C("Basicity of amines",
   "In the gas phase 3&deg; &gt; 2&deg; &gt; 1&deg;; in water the order is scrambled by solvation.",
   detail="In aqueous solution the usual order for alkyl amines is 2&deg; &gt; 1&deg; &gt; 3&deg;, because "
          "the more substituted the nitrogen, the less its conjugate acid can be hydrogen bonded.",
   ex=("Which factors affect the basic strength of an amine?",
       "The inductive push of alkyl groups, the steric crowding of the nitrogen, and how well the cation is solvated.",
       "Inductive effect, steric hindrance and solvation")),
 C("Aniline is a weak base",
   "The lone pair is delocalised into the ring, so it is far less available than in an alkylamine.",
   detail="That is also why aniline cannot be nitrated directly - the acid protonates it and the "
          "anilinium ion is meta directing."),
 C("Diazonium salts",
   "The single most useful handle in aromatic synthesis - almost any group can be put in its place.",
   detail="Sandmeyer (CuCl, CuBr, CuCN), hydrolysis to phenol, H<sub>3</sub>PO<sub>2</sub> to remove it "
          "altogether, or coupling with phenol to give an azo dye."),
 C("Distinguishing amines",
   "Carbylamine test (foul smell) is positive only for 1&deg;; Hinsberg's reagent separates all three.",
   detail="1&deg; amine + CHCl<sub>3</sub> + alcoholic KOH &rarr; isocyanide, and the smell is unmistakable.")
]),

CH("Biomolecules & Polymers", [
 C("Carbohydrates",
   "Glucose is an aldohexose, fructose a ketohexose; sucrose is a non-reducing disaccharide.",
   detail="Sucrose is &alpha;-D-glucose linked to &beta;-D-fructose through both anomeric carbons, "
          "which is exactly why it does not reduce Tollens or Fehling.",
   ex=("What does sucrose contain?",
       "The glycosidic bond joins C1 of glucose to C2 of fructose.",
       "&alpha;-D-glucose and &beta;-D-fructose")),
 C("Osazone formation",
   "Glucose uses three molecules of phenylhydrazine, not two.",
   ex=("How many molecules of phenylhydrazine does glucose need to form an osazone?",
       "One condenses at C1, one oxidises C2, and one condenses at the new keto group.",
       "3")),
 C("Amino acids and proteins",
   "Amino acids exist as zwitterions; the peptide bond is an amide.",
   detail="The &alpha;-helix is held by hydrogen bonds between the C=O of one residue and the N&ndash;H "
          "four residues along. Ninhydrin gives a blue-violet colour with all amino acids except "
          "proline, which gives yellow.",
   ex=("Which amino acid gives a yellow colour with ninhydrin?",
       "The one with a secondary amino group, so the usual blue-violet chromophore cannot form.",
       "Proline")),
 C("Vitamins and deficiency",
   "A, D, E, K are fat soluble; B and C are water soluble and must be supplied daily.",
   ex=("Cheilosis and digestive disorders are due to a deficiency of:",
       "Cracked lips at the corners is the classic riboflavin sign.",
       "Vitamin B<sub>2</sub> (riboflavin)")),
 C("Nucleic acids",
   "DNA has deoxyribose and thymine; RNA has ribose and uracil. A pairs with T (or U), G with C.",
   detail="A&ndash;T is two hydrogen bonds, G&ndash;C is three, which is why GC-rich DNA melts at a higher temperature."),
 C("Polymers",
   "Addition polymers come from alkenes; condensation polymers lose a small molecule.",
   detail="Nylon-6,6 from hexamethylenediamine and adipic acid; Bakelite from phenol and "
          "formaldehyde; melamine crockery from melamine and formaldehyde; Teflon and PVC are addition.",
   ex=("Nylon-6,6 is obtained from:",
       "Two six-carbon monomers, hence the name.",
       "Hexamethylenediamine and adipic acid")),
]),

CH("Stereochemistry & Isomerism", [
 C("Structural against stereo isomerism",
   "Structural isomers differ in connectivity; stereoisomers only in arrangement in space.",
   detail="Chain, position, functional, metamerism and tautomerism are structural; geometrical "
          "and optical are stereo."),
 C("Geometrical isomerism",
   "Needs restricted rotation <i>and</i> two different groups on each doubly bonded carbon.",
   ex=("Which does not show geometrical isomerism: 2-butene, 1,1-dichloroethene, 2-pentene?",
       "1,1-dichloroethene has two identical groups on the same carbon.",
       "1,1-dichloroethene")),
 C("Optical activity and chirality",
   "A carbon with four different groups is a stereocentre; an equimolar pair of enantiomers is a racemate and is inactive.",
   formula=dm("number of stereoisomers = 2<sup>n</sup> (n stereocentres, no internal symmetry)"),
   detail="A meso compound has stereocentres but an internal mirror plane, so it is achiral."),
 C("R/S and the absolute configuration",
   "Rank the four groups by atomic number, point the lowest away, and read the other three.",
   detail="Clockwise is R, anticlockwise is S. D/L in sugars is a different, older convention "
          "and does not map onto R/S.")
]),

CH("Practical & Analytical Chemistry", [
 C("Estimation of halogen - Carius method",
   "The halogen is precipitated as AgX and weighed.",
   formula=dm("% Br = " + f("80 &times; mass of AgBr","188 &times; mass of compound") + " &times; 100"),
   ex=("0.20 g of an organic compound gives 0.12 g of AgBr. Find the percentage of bromine.",
       "(80/188) &times; 0.12 = 0.0511 g Br in 0.20 g.",
       "&asymp; 25.5%")),
 C("Separation techniques",
   "Match the method to the difference you can exploit.",
   detail="Two miscible liquids with close boiling points: fractional distillation. Two immiscible "
          "liquids: a separating funnel. A solid from a solution: crystallisation. A sublimable "
          "solid from a non-volatile one: sublimation. Small amounts of similar compounds: chromatography.",
   ex=("Which method separates two immiscible liquids?",
       "They form two layers and can simply be run off.",
       "Separating funnel")),
 C("Volumetric analysis",
   "At the end point, gram-equivalents are equal: N<sub>1</sub>V<sub>1</sub> = N<sub>2</sub>V<sub>2</sub>.",
   detail="KMnO<sub>4</sub> in acid is its own indicator and takes 5 electrons; "
          "oxalic acid gives 2, so one mole of KMnO<sub>4</sub> oxidises 2.5 moles of oxalate.",
   ex=("20.0 mL of oxalic acid needs 16.0 mL of 0.05 M KMnO<sub>4</sub> in hot acid. Find the molarity of the oxalic acid.",
       "2MnO<sub>4</sub><sup>&minus;</sup> : 5C<sub>2</sub>O<sub>4</sub><sup>2&minus;</sup>. n(KMnO<sub>4</sub>) = 8 &times; 10<sup>&minus;4</sup>, so n(oxalate) = 2 &times; 10<sup>&minus;3</sup>.",
       "0.1 M")),
]),

CH("Everyday, Industrial & Environmental Chemistry", [
 C("Drugs by what they do",
   "Analgesic kills pain, antipyretic drops fever, antiseptic is applied to living tissue, disinfectant is not.",
   detail="Tranquillisers treat stress and mild depression; antihistamines block histamine; "
          "antacids neutralise stomach acid.",
   ex=("The drug used as an antidepressant is:",
       "Iproniazid and phenelzine are the standard examples; luminol is a chemiluminescent dye.",
       "Tofranil (imipramine) / iproniazid class")),
 C("Extraction of metals",
   "Concentration, then roasting or calcination, then reduction, then refining.",
   detail="Froth flotation for sulphide ores; roasting for sulphides, calcination for carbonates. "
          "Know the common ores: calamine ZnCO<sub>3</sub>, malachite CuCO<sub>3</sub>&middot;Cu(OH)<sub>2</sub>, "
          "magnetite Fe<sub>3</sub>O<sub>4</sub>, cryolite Na<sub>3</sub>AlF<sub>6</sub>.",
   ex=("Calamine, malachite, magnetite and cryolite are ores of:",
       "Zinc carbonate, copper carbonate hydroxide, iron oxide, aluminium fluoride.",
       "Zn, Cu, Fe, Al")),
 C("Pollution",
   "Photochemical smog is oxidising and contains ozone, PAN and NO<sub>2</sub> - but not SO<sub>2</sub>.",
   detail="Classical (London) smog is reducing and contains SO<sub>2</sub>. CFCs destroy stratospheric "
          "ozone; CO<sub>2</sub>, CH<sub>4</sub>, N<sub>2</sub>O and CFCs are greenhouse gases.",
   ex=("Photochemical smog does not generally contain:",
       "It is an oxidising smog; sulphur dioxide belongs to the reducing kind.",
       "SO<sub>2</sub>")),
 C("Detergents and soaps",
   "Soap is the sodium salt of a fatty acid; detergents work in hard water because their calcium salts are soluble.",
   detail="Anionic detergents such as sodium lauryl sulphate are the common laundry type; "
          "cationic ones are used in hair conditioners.")
]),
]

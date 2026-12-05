COMPOUNDS = {
    "Carbon Compounds (10)": {
        "Methane": {
            "smiles": "C",
            "formula": "CH4",
            "vdw": "London Dispersion Forces only (non-polar tetrahedral geometry; very weak intermolecular attraction).",
            "bonds": "C–H: 413 kJ/mol",
            "about": "The simplest alkane and primary component of natural gas. Used globally as a clean-burning fuel and a feedstock for hydrogen production."
        },
        "Ethane": {
            "smiles": "CC",
            "formula": "C2H6",
            "vdw": "London Dispersion Forces (slightly stronger than methane due to larger electron cloud).",
            "bonds": "C–C: 348 kJ/mol | C–H: 413 kJ/mol",
            "about": "A colorless, odorless gaseous hydrocarbon isolated from natural gas. Primarily used as a petrochemical feedstock for ethylene production."
        },
        "Ethene (Ethylene)": {
            "smiles": "C=C",
            "formula": "C2H4",
            "vdw": "London Dispersion Forces (planar sp2 hybridized molecule with zero net dipole).",
            "bonds": "C=C: 614 kJ/mol | C–H: 413 kJ/mol",
            "about": "The simplest alkene and a vital plant hormone regulating fruit ripening. It is the most widely produced organic compound in the chemical industry."
        },
        "Ethyne (Acetylene)": {
            "smiles": "C#C",
            "formula": "C2H2",
            "vdw": "London Dispersion Forces (linear sp hybridized molecule; weak quadrupole interactions).",
            "bonds": "C≡C: 839 kJ/mol | C–H: 530 kJ/mol",
            "about": "The simplest alkyne, known for its high heat of combustion. Widely used in oxy-acetylene welding and metal cutting."
        },
        "Benzene": {
            "smiles": "c1ccccc1",
            "formula": "C6H6",
            "vdw": "London Dispersion Forces & π–π Stacking interactions between aromatic rings.",
            "bonds": "Aromatic C–C (1.5 order): ~518 kJ/mol | C–H: 464 kJ/mol",
            "about": "The foundational aromatic hydrocarbon featuring delocalized pi electrons. Used as a precursor to plastics, resins, and synthetic fibers."
        },
        "Methanol": {
            "smiles": "CO",
            "formula": "CH3OH",
            "vdw": "Hydrogen Bonding (dominant), Dipole–Dipole, and London Dispersion Forces.",
            "bonds": "O–H: 463 kJ/mol | C–O: 358 kJ/mol | C–H: 413 kJ/mol",
            "about": "The simplest aliphatic alcohol, also known as wood alcohol. Used as an industrial solvent, antifreeze, and fuel additive."
        },
        "Ethanol": {
            "smiles": "CCO",
            "formula": "C2H5OH",
            "vdw": "Hydrogen Bonding (via –OH group), Dipole–Dipole, and London Dispersion Forces.",
            "bonds": "O–H: 463 kJ/mol | C–O: 358 kJ/mol | C–C: 348 kJ/mol",
            "about": "A volatile, flammable alcohol produced via fermentation or hydration of ethene. Used in antiseptics, solvents, biofuels, and beverages."
        },
        "Acetic Acid": {
            "smiles": "CC(=O)O",
            "formula": "CH3COOH",
            "vdw": "Strong Dimer Hydrogen Bonding, Dipole–Dipole, and London Dispersion Forces.",
            "bonds": "C=O: 745 kJ/mol | O–H: 463 kJ/mol | C–O: 358 kJ/mol",
            "about": "A weak carboxylic acid that gives vinegar its characteristic sour taste and pungent smell. Essential in producing vinyl acetate monomer."
        },
        "Acetone": {
            "smiles": "CC(=O)C",
            "formula": "C3H6O",
            "vdw": "Dipole–Dipole interactions (polar C=O carbonyl group) and London Dispersion Forces.",
            "bonds": "C=O: 745 kJ/mol | C–C: 348 kJ/mol | C–H: 413 kJ/mol",
            "about": "The simplest ketone and a versatile, water-miscible organic solvent used in laboratories, plastics manufacturing, and nail polish removers."
        },
        "Naphthalene": {
            "smiles": "c1ccc2ccccc2c1",
            "formula": "C10H8",
            "vdw": "Strong London Dispersion Forces & Aromatic π–π Stacking (causes easy sublimation).",
            "bonds": "Aromatic C–C: ~518 kJ/mol | C–H: 464 kJ/mol",
            "about": "A polycyclic aromatic hydrocarbon consisting of two fused benzene rings. Traditionally used in mothballs and dye synthesis."
        }
    },
    "Basic Drug Molecules (10)": {
        "Aspirin (Acetylsalicylic Acid)": {
            "smiles": "CC(=O)Oc1ccccc1C(=O)O",
            "formula": "C9H8O4",
            "vdw": "Hydrogen Bonding (carboxylic acid), Dipole–Dipole (ester), and π–π Stacking.",
            "bonds": "C=O: 745 kJ/mol | O–H: 463 kJ/mol | C–O: 358 kJ/mol",
            "about": "A classic NSAID used to reduce pain, fever, and inflammation, and as an antiplatelet agent to prevent blood clots."
        },
        "Paracetamol (Acetaminophen)": {
            "smiles": "CC(=O)Nc1ccc(O)cc1",
            "formula": "C8H9NO2",
            "vdw": "Hydrogen Bonding (phenol –OH and amide –NH), Dipole–Dipole, and Dispersion Forces.",
            "bonds": "C=O: 745 kJ/mol | N–H: 391 kJ/mol | O–H: 463 kJ/mol",
            "about": "A widely used over-the-counter analgesic (pain reliever) and antipyretic (fever reducer) with minimal anti-inflammatory action."
        },
        "Ibuprofen": {
            "smiles": "CC(C)Cc1ccc(cc1)C(C)C(=O)O",
            "formula": "C13H18O2",
            "vdw": "Hydrogen Bonding (carboxylic dimer), strong London Dispersion (isobutyl chain), and π-stacking.",
            "bonds": "C=O: 745 kJ/mol | O–H: 463 kJ/mol | C–C: 348 kJ/mol",
            "about": "A propionic acid derivative NSAID used for treating pain, fever, arthritis, and inflammatory conditions."
        },
        "Caffeine": {
            "smiles": "Cn1cnc2c1c(=O)n(C)c(=O)n2C",
            "formula": "C8H10N4O2",
            "vdw": "Dipole–Dipole (amide carbonyls), π–π Stacking (xanthine ring), and London Dispersion Forces.",
            "bonds": "C=O: 745 kJ/mol | C–N: 305 kJ/mol | C=N: 615 kJ/mol",
            "about": "A central nervous system stimulant of the methylxanthine class that blocks adenosine receptors to promote alertness."
        },
        "Metformin": {
            "smiles": "CN(C)C(=N)NC(=N)N",
            "formula": "C4H11N5",
            "vdw": "Extensive Hydrogen Bonding (multiple –NH and =NH groups) and Dipole–Dipole interactions.",
            "bonds": "C=N: 615 kJ/mol | N–H: 391 kJ/mol | C–N: 305 kJ/mol",
            "about": "The first-line oral biguanide medication for managing type 2 diabetes by decreasing hepatic glucose production."
        },
        "Amoxicillin": {
            "smiles": "CC1(C)SC2C(NC(=O)C(N)c3ccc(O)cc3)C(=O)N2C1C(=O)O",
            "formula": "C16H19N3O5S",
            "vdw": "Strong Hydrogen Bonding (–OH, –NH2, –COOH), Dipole–Dipole (strained β-lactam ring), and Dispersion.",
            "bonds": "C=O: 745 kJ/mol | C–S: 272 kJ/mol | C–N: 305 kJ/mol",
            "about": "A broad-spectrum β-lactam antibiotic that inhibits bacterial cell wall synthesis to treat respiratory and skin infections."
        },
        "Diphenhydramine": {
            "smiles": "CN(C)CCOC(c1ccccc1)c2ccccc2",
            "formula": "C17H21NO",
            "vdw": "London Dispersion Forces (two phenyl rings), Dipole–Dipole (ether/tertiary amine), and π-stacking.",
            "bonds": "C–O: 358 kJ/mol | C–N: 305 kJ/mol | Aromatic C–C: ~518 kJ/mol",
            "about": "A first-generation antihistamine used to treat allergies, hay fever, motion sickness, and short-term insomnia."
        },
        "Salbutamol (Albuterol)": {
            "smiles": "CC(C)(C)NCC(O)c1ccc(O)c(CO)c1",
            "formula": "C13H21NO3",
            "vdw": "Multiple Hydrogen Bonds (three –OH groups and one –NH group) and London Dispersion Forces.",
            "bonds": "O–H: 463 kJ/mol | N–H: 391 kJ/mol | C–O: 358 kJ/mol",
            "about": "A short-acting β2-adrenergic receptor agonist used in inhalers to relax airway smooth muscle during asthma attacks."
        },
        "Omeprazole": {
            "smiles": "COc1ccc2nc(S(=O)Cc3ncc(C)c(OC)c3C)[nH]c2c1",
            "formula": "C17H19N3O3S",
            "vdw": "Hydrogen Bonding (benzimidazole –NH), strong Dipole–Dipole (sulfoxide S=O), and π-stacking.",
            "bonds": "S=O: ~523 kJ/mol | C=N: 615 kJ/mol | C–O: 358 kJ/mol",
            "about": "A proton-pump inhibitor (PPI) that reduces stomach acid production to treat GERD and peptic ulcers."
        },
        "Diazepam": {
            "smiles": "CN1C(=O)CN=C(c2ccccc2)c3cc(Cl)ccc31",
            "formula": "C16H13ClN2O",
            "vdw": "Dipole–Dipole (carbonyl & C–Cl), π–π Stacking (fused benzodiazepine/phenyl rings), and Dispersion.",
            "bonds": "C=O: 745 kJ/mol | C=N: 615 kJ/mol | C–Cl: 339 kJ/mol",
            "about": "A benzodiazepine medication that enhances GABA neurotransmitter activity to treat anxiety, muscle spasms, and seizures."
        }
    },
    "Complex Molecules (10)": {
        "Cholesterol": {
            "smiles": "CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C",
            "formula": "C27H46O",
            "vdw": "Dominant London Dispersion Forces (rigid steroid ring system & hydrocarbon tail) + single H-bond (–OH).",
            "bonds": "C=C: 614 kJ/mol | O–H: 463 kJ/mol | C–C: 348 kJ/mol",
            "about": "An essential sterol lipid required to build animal cell membranes and serve as a precursor for steroid hormones and vitamin D."
        },
        "Quinine": {
            "smiles": "COc1ccc2nccc(C(O)C3CC4CCN3CC4C=C)c2c1",
            "formula": "C20H24N2O2",
            "vdw": "Hydrogen Bonding (secondary alcohol), Dipole–Dipole, π–π Stacking (quinoline ring), and Dispersion.",
            "bonds": "C=C: 614 kJ/mol | O–H: 463 kJ/mol | C–N: 305 kJ/mol",
            "about": "A natural cinchona alkaloid historically used as the primary antimalarial drug and flavor component in tonic water."
        },
        "Morphine": {
            "smiles": "CN1CCC23c4c5ccc(O)c4OC2C(O)C=CC3C1C5",
            "formula": "C17H19NO3",
            "vdw": "Hydrogen Bonding (phenolic and allylic –OH groups), Dipole–Dipole, and Dispersion Forces.",
            "bonds": "O–H: 463 kJ/mol | C–O: 358 kJ/mol | C–N: 305 kJ/mol",
            "about": "A potent opiate alkaloid isolated from the opium poppy, acting directly on the central nervous system to relieve severe pain."
        },
        "Atorvastatin (Lipitor)": {
            "smiles": "CC(C)c1c(C(=O)Nc2ccccc2)c(c3ccccc3)c(c4ccc(F)cc4)n1CCC(O)CC(O)CC(=O)O",
            "formula": "C33H35FN2O5",
            "vdw": "Extensive Hydrogen Bonding, Dipole–Dipole (amide, C–F), π–π Stacking (4 aromatic rings), and Dispersion.",
            "bonds": "C=O: 745 kJ/mol | C–F: 485 kJ/mol | O–H: 463 kJ/mol",
            "about": "A synthetic statin medication that competitively inhibits HMG-CoA reductase to lower LDL cholesterol levels."
        },
        "Penicillin G": {
            "smiles": "CC1(C)SC2C(NC(=O)Cc3ccccc3)C(=O)N2C1C(=O)O",
            "formula": "C16H18N2O4S",
            "vdw": "Hydrogen Bonding (carboxylic acid & amide), Dipole–Dipole (β-lactam), and London Dispersion Forces.",
            "bonds": "C=O: 745 kJ/mol | C–S: 272 kJ/mol | C–N: 305 kJ/mol",
            "about": "The original natural penicillin antibiotic discovered by Alexander Fleming, effective against Gram-positive bacteria."
        },
        "Vitamin C (Ascorbic Acid)": {
            "smiles": "OCC(O)C1OC(=O)C(O)=C1O",
            "formula": "C6H8O6",
            "vdw": "Very Strong Hydrogen Bonding Network (four –OH groups) and Dipole–Dipole (lactone ring).",
            "bonds": "C=O: 745 kJ/mol | C=C: 614 kJ/mol | O–H: 463 kJ/mol",
            "about": "An essential water-soluble vitamin and potent antioxidant required for collagen biosynthesis and immune function."
        },
        "Sucrose": {
            "smiles": "OCC1OC(OC2(CO)OC(CO)C(O)C2O)C(O)C(O)C1O",
            "formula": "C12H22O11",
            "vdw": "Extensive Intermolecular Hydrogen Bonding (eight –OH groups), creating high crystallinity and water solubility.",
            "bonds": "O–H: 463 kJ/mol | C–O: 358 kJ/mol | C–C: 348 kJ/mol",
            "about": "Common table sugar, a disaccharide composed of glucose and fructose linked via a glycosidic bond."
        },
        "Adenosine Triphosphate (ATP)": {
            "smiles": "Nc1ncnc2c1ncn2C3OC(COP(=O)(O)OP(=O)(O)OP(=O)(O)O)C(O)C3O",
            "formula": "C10H16N5O13P3",
            "vdw": "Strong Ion-Dipole / Electrostatic Repulsion (triphosphate), Hydrogen Bonding, and Adenine π-stacking.",
            "bonds": "P=O: 544 kJ/mol | P–O: 335 kJ/mol | O–H: 463 kJ/mol",
            "about": "The universal energy currency of living cells, storing and transferring chemical energy via phosphoanhydride bonds."
        },
        "Taxol (Paclitaxel)": {
            "smiles": "CC1=C2C(C(=O)C3(C(CC4C(C3C(C(C2(C)C)(CC1OC(=O)C(C(c5ccccc5)NC(=O)c6ccccc6)O)O)OC(=O)c7ccccc7)(CO4)OC(=O)C)O)C)OC(=O)C",
            "formula": "C47H51NO14",
            "vdw": "Massive London Dispersion surface area, multiple Hydrogen Bonds, Dipole–Dipole (esters), and π-stacking.",
            "bonds": "C=O: 745 kJ/mol | C–O: 358 kJ/mol | O–H: 463 kJ/mol",
            "about": "A complex diterpenoid chemotherapy agent derived from Pacific yew bark that stabilizes microtubules to halt cancer cell division."
        },
        "Artemisinin": {
            "smiles": "CC1CCC2C(C)C(=O)OC3OC4(C)CCC1C23OO4",
            "formula": "C15H22O5",
            "vdw": "Dipole–Dipole interactions (lactone & endoperoxide bridge) and London Dispersion Forces.",
            "bonds": "C=O: 745 kJ/mol | C–O: 358 kJ/mol | O–O (Peroxide): 146 kJ/mol",
            "about": "A sesquiterpene lactone containing an unusual endoperoxide bridge that cleaves in the presence of iron to kill malaria parasites."
        }
    }
}

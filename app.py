import streamlit as st
from rdkit import Chem
from rdkit.Chem import Draw, Descriptors, AllChem, rdMolDescriptors
import py3Dmol
from stmol import showmol
from compounds_data import COMPOUNDS

st.set_page_config(page_title="Molecular & Drug Explorer", page_icon="🧪", layout="wide")

st.title("🧪 Comprehensive Molecular & Drug Structure Explorer")
st.markdown("Explore 2D/3D structures, physicochemical properties, Van der Waals forces, and bond energies across **Carbon Compounds**, **Basic Drugs**, and **Complex Molecules**.")

# Sidebar Selection
st.sidebar.header("Select Compound")
category = st.sidebar.selectbox("Category", list(COMPOUNDS.keys()))
compound_name = st.sidebar.selectbox("Compound", list(COMPOUNDS[category].keys()))

custom_smiles = st.sidebar.text_input("Or enter custom SMILES (optional):", "")

if custom_smiles.strip():
    smiles = custom_smiles.strip()
    data = {
        "smiles": smiles,
        "formula": "Custom Molecule",
        "vdw": "Depends on functional groups (H-bonding if O-H/N-H present; Dipole-Dipole if polar; Dispersion for all).",
        "bonds": "Refer to standard bond dissociation energy tables for specific bonds.",
        "about": "User-supplied SMILES structure rendered dynamically via RDKit."
    }
    display_name = f"Custom ({smiles})"
else:
    data = COMPOUNDS[category][compound_name]
    smiles = data["smiles"]
    display_name = compound_name

mol = Chem.MolFromSmiles(smiles)

if mol is None:
    st.error("Invalid SMILES string. Please check your input.")
    st.stop()

# Header Info
st.subheader(f"🔬 {display_name}")
st.info(f"**About this Compound:** {data['about']}")

# 1. All Types of Structural Representations
st.markdown("### 1. Structural Representations")
col_2d, col_3d, col_text = st.columns([1.1, 1.2, 1.1])

with col_2d:
    st.markdown("**2D Skeletal Structure**")
    img = Draw.MolToImage(mol, size=(380, 320))
    st.image(img, use_container_width=True)

with col_3d:
    st.markdown("**Interactive 3D Conformer (Drag to Rotate)**")
    style_3d = st.selectbox("3D Style", ["stick", "sphere", "line"], label_visibility="collapsed")
    mol_3d = Chem.AddHs(mol)
    AllChem.EmbedMolecule(mol_3d, randomSeed=42)
    AllChem.MMFFOptimizeMolecule(mol_3d)
    pdb_block = Chem.MolToPDBBlock(mol_3d)

    view = py3Dmol.view(width=380, height=300)
    view.addModel(pdb_block, "pdb")
    view.setStyle({style_3d: {"colorscheme": "Jmol"}})
    view.zoomTo()
    showmol(view, height=300, width=380)

with col_text:
    st.markdown("**Chemical Identifiers & Formulas**")
    mol_formula = rdMolDescriptors.CalcMolFormula(mol)
    inchi = Chem.MolToInchi(mol)
    inchikey = Chem.MolToInchiKey(mol)
    st.markdown(f"- **Molecular Formula:** `{mol_formula}`")
    st.markdown(f"- **Canonical SMILES:** `{Chem.MolToSmiles(mol)}`")
    st.markdown(f"- **InChIKey:** `{inchikey}`")
    with st.expander("View Full InChI String"):
        st.code(inchi, language="text")

st.divider()

# 2. Intermolecular Forces & Bond Energies
st.markdown("### 2. Van der Waals Forces & Bond Energies")
col_vdw, col_bond = st.columns(2)

with col_vdw:
    st.success(f"**Dominant Intermolecular / Van der Waals Forces**\n\n{data['vdw']}")

with col_bond:
    st.warning(f"**Key Bond Dissociation Energies (Average)**\n\n{data['bonds']}")

st.divider()

# 3. Calculated Physicochemical & Drug-Likeness Properties
st.markdown("### 3. Physicochemical & Molecular Properties")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Molecular Weight", f"{Descriptors.MolWt(mol):.2f} g/mol")
m2.metric("LogP (Lipophilicity)", f"{Descriptors.MolLogP(mol):.2f}")
m3.metric("TPSA (Polar Surface Area)", f"{Descriptors.TPSA(mol):.2f} Å²")
m4.metric("Heavy Atom Count", Descriptors.HeavyAtomCount(mol))

m5, m6, m7, m8 = st.columns(4)
m5.metric("H-Bond Donors", Descriptors.NumHDonors(mol))
m6.metric("H-Bond Acceptors", Descriptors.NumHAcceptors(mol))
m7.metric("Rotatable Bonds", Descriptors.NumRotatableBonds(mol))
m8.metric("Ring Count", Descriptors.RingCount(mol))

import streamlit as st
import matplotlib.pyplot as plt

# ---------------- FUNCTIONS ----------------

def validate_dna(seq):
    return all(base in "ATGC" for base in seq)


def nucleotide_count(seq):
    count = {"A": 0, "T": 0, "G": 0, "C": 0}
    for base in seq:
        count[base] += 1
    return count


def gc_content(seq):
    return ((seq.count("G") + seq.count("C")) / len(seq)) * 100


def gc_classification(gc):
    if gc < 40:
        return "Low GC Content 🟢"
    elif gc <= 60:
        return "Moderate GC Content 🟡"
    else:
        return "High GC Content 🔴"


def complementary_strand(seq):
    comp = {"A": "T", "T": "A", "G": "C", "C": "G"}
    return "".join(comp[b] for b in seq)


def codon_analysis(seq):
    codons = {}
    for i in range(0, len(seq) - 2, 3):
        codon = seq[i:i+3]
        codons[codon] = codons.get(codon, 0) + 1
    return codons


def mutation_percentage(seq1, seq2):
    diff = sum(1 for i in range(len(seq1)) if seq1[i] != seq2[i])
    return (diff / len(seq1)) * 100


# ---------------- STREAMLIT UI ----------------

st.set_page_config(page_title="BioSeq Pro", page_icon="🧬", layout="wide")

st.title("🧬 BioSeq Pro")
st.caption("Advanced DNA Sequence Analysis System")

st.divider()

# ---------------- INPUT SECTION ----------------
col1, col2 = st.columns(2)

with col1:
    dna = st.text_area("Enter DNA Sequence", height=150).upper()

with col2:
    dna2 = st.text_area("Enter Second DNA (Optional – Mutation Analysis)", height=150).upper()

# ---------------- ANALYSIS ----------------
if st.button("🔬 Analyze Sequence", use_container_width=True):

    if not dna:
        st.warning("Please enter a DNA sequence")

    elif not validate_dna(dna):
        st.error("Invalid DNA sequence detected")

    else:
        st.success("Valid DNA Sequence")

        # ---------------- STATISTICS ----------------
        st.subheader("📊 Sequence Statistics")
        counts = nucleotide_count(dna)
        gc = gc_content(dna)

        colA, colB, colC = st.columns(3)
        colA.metric("Length", len(dna))
        colB.metric("GC Content", f"{gc:.2f}%")
        colC.metric("GC Level", gc_classification(gc))

        # ---------------- VISUALIZATION ----------------
        st.subheader("📈 Nucleotide Distribution")

        fig, ax = plt.subplots()
        ax.bar(counts.keys(), counts.values())
        ax.set_xlabel("Nucleotides")
        ax.set_ylabel("Frequency")
        st.pyplot(fig)

        # ---------------- COMPLEMENTARY STRAND ----------------
        st.subheader("🧬 Complementary DNA Strand")
        st.code(complementary_strand(dna))

        # ---------------- CODON ANALYSIS ----------------
        st.subheader("🧠 Codon Analysis (Triplets)")
        codons = codon_analysis(dna)
        st.json(codons)

        # ---------------- MUTATION ANALYSIS ----------------
        if dna2:
            if len(dna) != len(dna2):
                st.error("DNA sequences must be of equal length")
            elif not validate_dna(dna2):
                st.error("Second DNA sequence is invalid")
            else:
                mutation = mutation_percentage(dna, dna2)
                st.subheader("⚠️ Mutation Analysis")
                st.metric("Mutation Percentage", f"{mutation:.2f}%")
                if mutation == 0:
                    st.success("No mutations detected!")
                else:
                    st.warning(f"Mutations detected: {mutation:.2f}%")

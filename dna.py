import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def validate_dna(sequence):
    for base in sequence:
        if base not in "ATGC":
            return False
    return True

def nucleotide_count(sequence):
    dna_list = list(sequence)
    dna_series = pd.Series(dna_list)
    count = dna_series.value_counts()
    return count

def gc_content(sequence):
    dna_array = np.array(list(sequence))
    gc_count = np.sum((dna_array == "G") | (dna_array == "C"))
    gc_percent = (gc_count / len(sequence)) * 100
    return gc_percent
def complementary_strand(sequence):
    new_sequence = ""

    for base in sequence:
        if base == "A":
            new_sequence = new_sequence + "T"
        elif base == "T":
            new_sequence = new_sequence + "A"
        elif base == "G":
            new_sequence = new_sequence + "C"
        elif base == "C":
            new_sequence = new_sequence + "G"

    return new_sequence


# Main Program
dna = input("Enter DNA Sequence: ").upper()

if validate_dna(dna):

    print("\nDNA Sequence is Valid")

    print("Length of DNA Sequence:", len(dna))

    print("\nNucleotide Count:")
    counts = nucleotide_count(dna)
    print(counts)
    gc = gc_content(dna)
    print("\nGC Content:", round(gc, 2), "%")
    comp = complementary_strand(dna)
    print("\nComplementary Strand:")
    print(comp)
    counts.plot(kind="bar")
    plt.xlabel("Nucleotides")
    plt.ylabel("Count")
    plt.title("DNA Nucleotide Count")
    plt.show()

else:
    print("Invalid DNA Sequence")

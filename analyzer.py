CODON_TABLE = {
    "AUG": "M", "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L",
    "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L", "AUU": "I",
    "AUC": "I", "AUA": "I", "GUU": "V", "GUC": "V", "GUA": "V",
    "GUG": "V", "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
    "AGU": "S", "AGC": "S", "CCU": "P", "CCC": "P", "CCA": "P",
    "CCG": "P", "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A", "UAU": "Y",
    "UAC": "Y", "CAU": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "AAU": "N", "AAC": "N", "AAA": "K", "AAG": "K", "GAU": "D",
    "GAC": "D", "GAA": "E", "GAG": "E", "UGU": "C", "UGC": "C",
    "UGG": "W", "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "AGA": "R", "AGG": "R", "GGU": "G", "GGC": "G", "GGA": "G",
    "GGG": "G", "UAA": "*", "UAG": "*", "UGA": "*"
}
def clean_sequence(seq):
    seq = seq.strip()
    seq = seq.replace(" ", "")
    seq = seq.upper()
    return seq
def read_fasta(filename):
    seq = ""
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if len(line) == 0 or line.startswith(">"):
                continue
            seq = seq + line
    return clean_sequence(seq)
def analyze_bases(seq):
    a = seq.count("A")
    t = seq.count("T")
    g = seq.count("G")
    c = seq.count("C")
    gc = ((g + c) / len(seq)) * 100
    print("\nLength:", len(seq), "bp")
    print("A:", a, "| T:", t, "| G:", g, "| C:", c)
    print("GC Content:", round(gc, 2), "%")
def reverse_complement(seq):
    comp = ""
    for base in seq:
        if base == "A":
            comp = comp + "T"
        elif base == "T":
            comp = comp + "A"
        elif base == "G":
            comp = comp + "C"
        elif base == "C":
            comp = comp + "G"
    rev_comp = comp[::-1]
    print("Reverse Complement:", rev_comp)
def translate_dna(seq):
    mrna = seq.replace("T", "U")
    protein = ""
    for i in range(0, len(mrna) - 2, 3):
        codon = mrna[i:i + 3]
        amino_acid = CODON_TABLE.get(codon, "X")
        if amino_acid == "*":
            break
        protein = protein + amino_acid
    print("mRNA:", mrna)
    print("Protein:", protein)
choice = input("Choose (1) Enter DNA manually or (2) Read FASTA file: ").strip()
if choice == "2":
    filename = input("Enter FASTA file name (e.g. sample.fasta): ").strip()
    dna = read_fasta(filename)
else:
    dna = input("Enter DNA sequence: ")
    dna = clean_sequence(dna)
if len(dna) == 0:
    print("Error: DNA sequence is empty.")
else:
    analyze_bases(dna)
    reverse_complement(dna)
    translate_dna(dna)
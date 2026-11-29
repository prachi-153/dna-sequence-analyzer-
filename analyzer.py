def clean_sequence(seq):
    seq = seq.strip()
    seq = seq.replace(" ", "")
    seq = seq.upper()
    return seq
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
dna = input("Enter DNA sequence: ")
dna = clean_sequence(dna)
if len(dna) == 0:
    print("Error: DNA sequence is empty.")
else:
    analyze_bases(dna)
    reverse_complement(dna)
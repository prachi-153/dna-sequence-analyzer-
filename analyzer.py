def analyze_bases(seq):
    seq = seq.strip()
    seq = seq.replace(" ", "")
    seq = seq.upper()
    if len(seq) == 0:
        print("Error: DNA sequence is empty.")
        return
    a = seq.count("A")
    t = seq.count("T")
    g = seq.count("G")
    c = seq.count("C")
    gc = ((g + c) / len(seq)) * 100
    print("\nLength:", len(seq), "bp")
    print("A:", a, "| T:", t, "| G:", g, "| C:", c)
    print("GC Content:", round(gc, 2), "%")
dna = input("Enter DNA sequence: ")
analyze_bases(dna)
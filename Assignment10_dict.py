
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
values = ["2", "3", "4", "5", "6", "7", "8", "9", "10","Jack", "Queen", "King", "Ace"]

# 1) # Grouping the cards by suit: {Suit: {Value: {}}}
deck_by_suit = {}
for suit in suits:
    deck_by_suit[suit] = dict.fromkeys(values,{}) # Each suit contains all 13 card values.
    
print('\ndeck by suit',deck_by_suit)
# 2)Grouping the cards by value: {Value: {Suit: {}}}
deck_by_value = {}
for value in values:
    deck_by_value[value] =dict.fromkeys(suits,{})  # Each card value contains all four suits.

print('\n\ndeck_by_value',deck_by_value)

##part 2 , Protein sequence

def Protein(rna, length=False,most_common=False):
    codon_table = {
    "A": {
        "A": {"A": "K", "U": "N", "C": "N", "G": "K"},
        "U": {"A": "I", "U": "I", "C": "I", "G": "M"},
        "C": {"A": "T", "U": "T", "C": "T", "G": "T"},
        "G": {"A": "R", "U": "S", "C": "S", "G": "R"},},
    "U": {
        "A": {"A": "stop", "U": "Y", "C": "Y", "G": "stop"},    #UAG stop 
        "U": {"A": "L", "U": "F", "C": "F", "G": "L"},
        "C": {"A": "S", "U": "S", "C": "S", "G": "S"},
        "G": {"A": "stop", "U": "C", "C": "C", "G": "W"},       #UGA stop
    },
    "C": {
        "A": {"A": "Q", "U": "H", "C": "H", "G": "Q"},  #ex CAA: Q (stands for Gln)
        "U": {"A": "L", "U": "L", "C": "L", "G": "L"},
        "C": {"A": "P", "U": "P", "C": "P", "G": "P"},
        "G": {"A": "R", "U": "R", "C": "R", "G": "R"},
    },
    "G": {
        "A": {"A": "E", "U": "D", "C": "D", "G": "E"},
        "U": {"A": "V", "U": "V", "C": "V", "G": "V"},
        "C": {"A": "A", "U": "A", "C": "A", "G": "A"},
        "G": {"A": "G", "U": "G", "C": "G", "G": "G"},
    },}
    rna = "".join(rna.split()).upper()   # Removing whitespaces, use uppercase letters, and replace T with U.
    rna = rna.replace("T", "U")
    for base in rna:        # Check that the sequence contains only valid RNA bases
        if base not in "AUCG":
            raise ValueError("The sequence must contain only valid bases.")

    start=rna.find('AUG')    # start reading codons after the first AUG
    protein=""
    count={}
    if start==-1:
        raise ValueError('No start codon found')
    for i in range(start,len(rna)-2,3):
        codon=rna[i:i+3]
        amino=codon_table[codon[0]][codon[1]][codon[2]]
        if amino=='stop':   #end translation when we reach a stop codon
            break
        protein+=amino      #adding the new amino acid to the protein sequence and increase the count
        count[codon] = count.get(codon, 0) + 1
    if length==True:
        print("Protein length:", len(protein))

    if most_common==True:
        common_codon = max(count, key=count.get)
        print("Most common codon:", common_codon)

    return protein

test=Protein('''AGCCCTCCAGGACAGGCTGCATCAGAAGAGGCCATCAAGCAGGTCTGTTCCAAGGGCCTTTGCGTCAGGT
       GGGCTCAGGATTCCAGGGTGGCTGGACCCCAGGCCCCAGCTCTGCAGCAGGGAGGACGTGGCTGGGCTCG
       TGAAGCATGTGGGGGTGAGCCCAGGGGCCCCAAGGCAGGGCACCTGGCCTTCAGCCTGCCTCAGCCCTGC
       CTGTCTCCCAGATCACTGTCCTTCTGCCATGGCCCTGTGGATGCGCCTCCTGCCCCTGCTGGCGCTGCTG
       GCCCTCTGGGGACCTGACCCAGCCGCAGCCTTTGTGAACCAACACCTGTGCGGCTCACACCTGGTGGAAG
       CTCTCTACCTAGTGTGCGGGGAACGAGGCTTCTTCTACACACCCAAGACCCGCCGGGAGGCAGAGGACCT
       GCAGGGTGAGCCAACTGCCCATTGCTGCCCCTGGCCGCCCCCAGCCACCCCCTGCTCCTGGCGCTCCCAC
       CCAGCATGGGCAGAAGGGGGCAGGAGGCTGCCACCCAGCAGGGGGTCAGGTGCACTTTTTTAAAAAGAAG
       TTCTCTTGGTCACGTCCTAAAAGTGACCAGCTCCCTGTGGCCCAGTCAGAATCTCAGCCTGAGGACGGTG
       TTGGCTTCGGCAGCCCCGAGATACATCAGAGGGTGGGCACGCTCCTCCCTCCACTCGCCCCTCAAACAAA
       TGCCCCGCAGCCCATTTCTCCACCCTCATTTGATGACCGCAGATTCAAGTGTTTTGTTAAGTAAAGTCCT
       GGGTGACCTGGGGTCACAGGGTGCCCCACGCTGCCTGCCTCTGGGCGAACACCCCATCACGCCCGGAGGA
       GGGCGTGGCTGCCTGCCTGAGTGGGCCAGACCCCTGTCGCCAGGCCTCACGGCAGCTCCATAGTCAGGAG
       ATGGGGAAGATGCTGGGGACAGGCCCTGGGGAGAAGTACTGGGATCACCTGTTCAGGCTCCCACTGTGAC
       GCTGCCCCGGGGCGGGGGAAGGAGGTGGGACATGTGGGCGTTGGGGCCTGTAGGTCCACACCCAGTGTGG
       GTGACCCTCCCTCTAACCTGGGTCCAGCCCGGCTGGAGATGGGTGGGAGTGCGACCTAGGGCTGGCGGGC
       AGGCGGGCACTGTGTCTCCCTGACTGTGTCCTCCTGTGTCCCTCTGCCTCGCCGCTGTTCCGGAACCTGC
       TCTGCGCGGCACGTCCTGGCAGTGGGGCAGGTGGAGCTGGGCGGGGGCCCTGGTGCAGGCAGCCTGCAGC
       CCTTGGCCCTGGAGGGGTCCCTGCAGAAGCGTGGCATTGTGGAACAATGCTGTACCAGCATCTGCTCCCT
       CTACCAGCTGGAGAACTACTGCAACTAGACGCAGCCCGCAGGCAGCCCCACACCCGCCGCCTCCTGCACC
GAGAGAGATGGAATAAAGCCCTTGAACCAGC''',length=True,most_common=True)
print(test)


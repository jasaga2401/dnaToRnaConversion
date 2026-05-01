
def dna_to_rna(dna):

    dna = list(dna)

    for x in range(0, len(dna)):

        if (dna[x] == 'T'):

            dna.remove('T')
            dna.insert(x, 'U')

    dna = "".join(dna)
    return dna

dna = "UUUU"
print(dna_to_rna(dna))



""" petit programme qui renvoi le nb de mots
par:Lars Schougaard 406
"""

chaine_de_mots = input("Écriver quelque chose")


def count_word(chaine):
    espace = chaine.split()
    return len(espace)


print(f"Il y a  {count_word(chaine_de_mots)}  dans votre phrase")

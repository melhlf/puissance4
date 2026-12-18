import os
#constantes
COLONNES = 7
LIGNES = 6

#fonctions
def effacer():
    os.system("cls" if os.name == "nt" else "clear")

def afficher(grille):
    effacer()
    print("|" + "|".join(str(c + 1) for c in range(COLONNES)) + "|")
    for rangee in grille:
        print("|", end="")
        for case in rangee:
            if case == 0:
                print("_", end="|")
            elif case == 1:
                print("\033[91mX\033[0m", end="|")
            else:
                print("\033[93mO\033[0m", end="|") 
        print()
        print("-" * (2 * COLONNES + 1))

def saisircolonne(grille,joueur):
    #demander au joueur son choix 
    while True:
        print(f"joueur {joueur%2 + 1} entrez un numero de colonne ")
        try:
            choix = int(input()) - 1
        except ValueError:
            print("Entrez un nombre.")
            continue
        if choix >= 0 and choix < COLONNES and grille[0][choix] == 0:
            return choix
        print("Colonne invalide ou pleine.")

def poserlepion(grille,choix,pion):
    #poser le pion
    ligne = 0
    while ligne + 1 <LIGNES and grille[ligne+1][choix]==0 :
        ligne+=1
    grille[ligne][choix]=pion
    return ligne


def estgagnant(grille,ligne,choix,pion):
    #pion gagnant?
    #verticalement?
    i = 1
    while ligne+i<LIGNES and grille[ligne+i][choix]==pion:
        i+=1
        if i==4 :
            return True
    #horizontalement?
    compteur = 1
    pos = choix-1
    while pos>=0 and grille[ligne][pos]==pion:
        compteur+=1
        pos=pos-1
    pos = choix+1
    while pos<COLONNES and grille[ligne][pos]==pion:
        compteur+=1
        pos=pos+1
    if compteur>=4:
        return True


    #en diagonale
    compteur=1
    i=1
    while ligne-i >= 0 and choix-i >= 0 and grille[ligne-i][choix-i]==pion:
        compteur+=1
        i+=1
    i=1
    while ligne+i < LIGNES and choix+i < COLONNES and grille[ligne+i][choix+i]==pion:
        compteur+=1
        i+=1
    if compteur>=4:
        return True

    i=1
    compteur=1
    while (ligne+i)<LIGNES and (choix-i)>=0 and grille[ligne+i][choix-i]==pion:
        compteur+=1
        i+=1
    i=1
    while (ligne-i)>=0 and (choix+i)<COLONNES and grille[ligne-i][choix+i]==pion:
        compteur+=1
        i+=1
    if compteur>=4:
        return True
    return False



#fonction main
def main():
    while (True):
        #variables 
        grille = [
        [0] * COLONNES for _ in range(LIGNES)
        ]
        joueur=0
        gagne = False
        full = False
        while not gagne and not full :
            afficher(grille)
            choix= saisircolonne(grille,joueur)
            pion = joueur % 2 + 1
            ligne= poserlepion(grille,choix,pion)
            gagne= estgagnant(grille,ligne,choix,pion)
            #la grille est remlpie?
            if 0 not in grille[0]: 
                full = True
            joueur+=1

        #fin de partie?
        afficher(grille)
        if gagne:
            print(f"bravo joueur {pion} vous avez gagné!")
        elif full:
            print("la grille est pleine. Personne n'a gagné!")
        while True:
            reponse = input("Voulez-vous rejouer ? (1 = oui, 0 = non):")
            if reponse in ("0", "1"):
                break
            print("Tapez 1 ou 0.")
        rejouer = int(reponse)
        if rejouer==0:
            print("A bientot!")
            break

main()
import tkinter as tk #on importe la bibliotheque tkinter et on l'appele tk

# Fonction pour mettre à jour l'affichage


def click(touche): #la fonction click s'execute quand on appuie sur un bouton
    if touche == "=":
        try: #on essaye quelque chose qui pourrait provoquer une erreur
            result = str(eval(ecran.get()))
            ecran.delete(0, tk.END)
            ecran.insert(tk.END, result) #tk.end veut dire la fin du texte 
        except: #si il y'a une erreur ou un probleme
            ecran.delete(0, tk.END)
            ecran.insert(tk.END, "Erreur") #on efface puis on affiche erreur à la fin du texte

    elif touche == "del":
        ecran.delete(0, tk.END)#efface depuis le debut jusqu'a la fin

    elif touche == ",":
        ecran.insert(tk.END, ".") #on met un point à la fin du texte

    else:
        ecran.insert(tk.END, touche)#on affiche la touche cliqué à la fin du texte


# Fenêtre principale


fen = tk.Tk()  #creation de la fenetre 
fen.title("Calculatrice") #un titre

# Champ d'affichage


ecran = tk.Entry(fen, font=("Arial", 24), border=5, relief="ridge", justify="right")#entry= la zone d'ecriture qui appartient à la fenetre
#justify= alignement a droite
ecran.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipadx=5, ipady=15) #on place l'ecran dans la fenetre #padx, pady,ipadx, ipady definissent l'espace dans la fenetre

# Boutons


boutons = [
    ["del", "**", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ",", "//", "="]
] #chaque ligne represente une rangée de la calculatrice

# Création des boutons


for i, ligne in enumerate(boutons): #i c'est le numero de la ligne, on parcourt chaque ligne de boutons
    for j, texte in enumerate(ligne): #j c'est le numero de bouton de chaque ligne et texte c'est ce qu'il y a ecrit dessus
        b = tk.Button( #cree un bouton
            fen, #dans la fenetre
            text=texte, # le texte du bouton
            font=("Arial", 18), # style de police
            width=5,
            height=2, #taille du bouton
            bg="orange" if texte in ["/", "*", "-", "+", "="] else "lightgrey", #couleur du bouton
            command=lambda t=texte: click(t) #quand on clique sur un bouton on appelle la fonction click
        )
        b.grid(row=i+1, column=j, padx=5, pady=5) #on place le bouton dans la fenetre, ligne i+1 car l'ecran est sur la ligne 0 et la colonne et j

fen.mainloop() #pour garder la fenetre ouverte

 
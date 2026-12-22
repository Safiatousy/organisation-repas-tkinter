from tkinter import *

def suppression(item, fonction_valider):
    """
    item : le dictionnaire de la ligne à supprimer
    fonction_valider : la fonction 'executer_suppression' du fichier principal
    """
    fen = Toplevel()
    fen.title("SUPPRESSION")
    fen.geometry("400x130")
    fen.resizable(False, False)
    fen.grab_set() # Bloque la fenêtre principale

    def action_oui():
        fen.destroy()
        # On lance les calculs et la suppression dans page_principal
        fonction_valider(item) 

    def action_non():
        fen.destroy()

    Label(fen, text=f"Voulez-vous vraiment supprimer \n{item['prenom']} {item['nom']} de la liste ❔",justify="center").pack(pady=10)

    cadre = Frame(fen)
    cadre.pack(pady=10)

    Button(cadre, text="OUI", bg="#A7001E", width=15, command=action_oui).grid(row=0, column=0, padx=10)
    Button(cadre, text="Annuler", width=15, command=action_non).grid(row=0, column=1, padx=10)
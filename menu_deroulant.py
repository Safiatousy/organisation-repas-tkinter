from tkinter import *
from tkinter import ttk #Importation des widgets
'''
  le paramètre parent correspond au conteneur dans lequel le widget est affiché pour 
  pouvoir réutiliser la fonction partout dans l'interface
'''
def creer_menu_categorie(parent): 
    # Liste des options
    options = ["Entrées", "Plats", "Desserts", "Boissons"]

    # Création du menu déroulant
    menu = ttk.Combobox(parent, values=options,  width=9, state="readonly") #Combobox en Ttk correspond à OptionMenu en Tk
    menu.set("Entrées")
    return menu
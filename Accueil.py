from tkinter import *

def ouvrir_accueil_index():
    fenetre = Tk()
    fenetre.title("👤 ACCUEIL")
    fenetre.geometry("660x400")
    fenetre.resizable(width=False, height=False)

   

    #image de fond avec Canvas
    canvas = Canvas(fenetre, width=660, height=320)
    canvas.pack()

    photo = PhotoImage(file="repas.png")
    canvas.create_image(0, 0, anchor=NW, image=photo)

    #texte sur l'image
    canvas.create_text(330, 80,text="BIENVENUE DANS NOTRE\nAPPLICATION",font=("Arial Black", 28, "bold"),fill="saddlebrown",justify=CENTER)

    
    cadre_bas = Frame(fenetre, bg="white", height=80)
    cadre_bas.pack(fill=X)

    def ouvrir_principal():
        fenetre.destroy()
        from page_principale import ouvrir_page
        

    organisation = Label(cadre_bas, text="ORGANISER", width=20, height=5, bg="saddlebrown",fg="white",font=("Arial", 12, "bold"))
    organisation.pack(pady=20)
    organisation.bind("<Button-1>", lambda e: ouvrir_principal())

    fenetre.mainloop()
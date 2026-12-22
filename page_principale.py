from tkinter import *
from menu_deroulant import creer_menu_categorie
from supprimer import suppression

nbEntrees = 0
nbPlats = 0
nbDesserts = 0
nbBoissons = 0
nbEntreesManquantes = 0
nbPlatsManquants = 0
nbDessertsManquantes = 0
nbBoissonsManquantes = 0
nbParticipantsRestants = 0
nbCategorie = 0 
donnees = []

# Une fonction pour ouvrir la page principale
def ouvrir_page():

    def valider_participants():
        global nbEntrees, nbPlats, nbDesserts, nbBoissons, nbCategorie
        global nbEntreesManquantes, nbPlatsManquants, nbDessertsManquantes, nbBoissonsManquantes, \
        nbParticipantsRestants

        valeur = entry_participants.get().strip()

        if valeur == "":
            cnv.itemconfig(
                lbl_erreur,
                text="Entrez le nombre de participants",
            )
            return

        if not valeur.lstrip('-').isdigit():
            cnv.itemconfig(
                lbl_erreur,
                text="Entrez uniquement des chiffres",
            )
            return
        
        nbParticiapants = int(valeur)

        if int(nbParticiapants) <= 0:
            cnv.itemconfig(
                lbl_erreur,
                text="Entrez un nombre positif",
            )
            return

        # Initialisation
        nbEntrees = 0
        nbPlats = 0
        nbDesserts = 0
        nbBoissons = 0
        nbCategorie = nbParticiapants + 3
        nbEntreesManquantes = nbCategorie
        nbPlatsManquants = nbCategorie
        nbDessertsManquantes = nbCategorie
        nbBoissonsManquantes = nbCategorie
        nbParticipantsRestants = nbParticiapants

        #Tout est bon
        cnv.itemconfig(
            lbl_erreur,
            text="",
        )
        cnv.itemconfig(win_btn_valider, state="hidden") #Boutton valider va disparaitre
        entry_participants.config(state="disabled") #On bloque le cham pour ne pas quil disparaisse
        
        #Afficher tous les éléments
        for elem in tous_les_elements:
            cnv.itemconfig(elem, state="normal")
        
        # ON MET À JOUR L'AFFICHAGE DU CANVAS IMMÉDIATEMENT
        actualiser_affichage_stats()
    
    # Fonction pour ajouter
    def ajouter():
        global nbEntrees, nbPlats, nbDesserts, nbBoissons, nbEntreesManquantes,nbPlatsManquants, \
        nbDessertsManquantes, nbBoissonsManquantes, nbParticipantsRestants

        prenom = entry1.get()
        nom = entry2.get()
        categorie = combo_categorie.get()
        quantite = entry3.get().strip()

        if (prenom == "" or nom == "" or quantite == ""):
            cnv.itemconfig(
                message_erreur,
                text="Tous les champs doivent être remplis",
                fill="red"
            )
            return
        if (prenom.isdigit() or nom.isdigit()):
            cnv.itemconfig(
                message_erreur,
                text="Prénom et Nom doivent être des lettres",
                fill="#F27438"
            )
            return
        if (not quantite.isdigit()):
            cnv.itemconfig(message_erreur, 
            text="Quantité doit être un entier", 
            fill="#F27438"
            )
            return
            
        quantite = int(quantite)
        if (quantite < 1 or quantite > 2):
            cnv.itemconfig(
                message_erreur,
                text="Vous devez ajouté au minimum 1 produit  et au maximum 2",
                fill="#F27438"
            )
            return
    
        # On cherche si la personne existe déjà dans la liste
        qte_deja_presente = obtenir_quantite_existante(nom, prenom, categorie)

        if (qte_deja_presente is not None):
            # CAS A : Elle a déjà 2 (Limite max atteinte)
            if (qte_deja_presente >= 2):
                cnv.itemconfig(
                    message_erreur,
                    text="Limite atteinte pour cette catégorie",
                    fill="#F27438"
                )
                return # On bloque l'ajout

            # CAS B : Elle a 1, et on essaie d'ajouter encore (soit 1, soit 2)
            # Dans les deux cas, on ne fait pas un deuxième "Ajout", on demande de "Modifier"
            else:
                cnv.itemconfig(
                    message_erreur,
                    text=f"{prenom} {nom} existe déjà pour cette catégorie : Modifier ",
                    fill="#F27438"
                )
                return # On bloque l'ajout pour éviter le doublon dans la liste

        # On stocke le résultat dans une variable 'est_nouveau'
        est_nouveau = not p_exist(nom, prenom)
        
        # Stoper l'ajout 
        if((nbParticipantsRestants <= 0) and (est_nouveau)):
            cnv.itemconfig(
                message_erreur,
                text="Nombre de participant atteint (Complet)",
                fill="red"
            )
            # Vider les champs
            entry1.delete(0, END)
            entry2.delete(0, END)
            entry3.delete(0, END)
            return
        
         # Stopper l'ajout si nbEntrees + quantite est supérieur nbCategorie
        # Pour cela on verifie pour toutes les catégories pour ne pas qu'on ai des debordemants
        # Ou des repas non équibrés
        if((categorie == "Entrées") and nbEntrees + quantite > nbCategorie):
            reste = nbCategorie - nbEntrees

            if reste > 0:
                cnv.itemconfig(
                    message_erreur,
                    text=f"Il reste seulement {reste} pour la catégorie {categorie}",
                    fill="red"
                )
            else:
                cnv.itemconfig(
                    message_erreur,
                    text=f"La catégorie {categorie} est pleine : Merci de choisir une autre catégorie",
                    fill="red"
                )
            return
        
        if((categorie == "Plats") and nbPlats + quantite > nbCategorie):
            reste = nbCategorie - nbPlats

            if reste > 0:
                cnv.itemconfig(
                    message_erreur,
                    text=f"Il reste seulement {reste} pour la catégorie {categorie}",
                    fill="red"
                )
            else:
                cnv.itemconfig(
                    message_erreur,
                    text=f"La catégorie {categorie} est pleine : Merci de choisir une autre catégorie",
                    fill="red"
                )
            return
        
        if((categorie == "Desserts") and nbDesserts+ quantite > nbCategorie):
            reste = nbCategorie - nbDesserts

            if reste > 0:
                cnv.itemconfig(
                    message_erreur,
                    text=f"Il reste seulement {reste} pour la catégorie {categorie}",
                    fill="red"
                )
            else:
                cnv.itemconfig(
                    message_erreur,
                    text=f"La catégorie {categorie} est pleine : Merci de choisir une autre catégorie",
                    fill="red"
                )
            return
        
        if((categorie == "Boissons") and nbBoissons + quantite > nbCategorie):
            reste = nbCategorie - nbBoissons

            if reste > 0:
                cnv.itemconfig(
                    message_erreur,
                    text=f"Il reste seulement {reste} pour la catégorie {categorie}",
                    fill="red"
                )
            else:
                cnv.itemconfig(
                    message_erreur,
                    text=f"La catégorie {categorie} est pleine : Merci de choisir une autre catégorie",
                    fill="red"
                )
            return

        # Si avec tous les texts, y'a pas eu de problème, on procède à l'ajout
        donnees.append({
            "prenom" : prenom,
            "nom" : nom,
            "categorie" : categorie,
            "quantite" : quantite
        })

        # Confirmation d'ajout
        cnv.itemconfig(
            message_erreur,
            text=f"{prenom} {nom} ajouté(e)",
            fill="green"
        )

        # ON FAIT LE CALCUL DYNAMIQUE
        if categorie == "Entrées":
            nbEntrees += quantite
            nbEntreesManquantes -= quantite
        if categorie == "Plats":
            nbPlats += quantite
            nbPlatsManquants -= quantite
        if categorie == "Desserts":
            nbDesserts += quantite
            nbDessertsManquantes -= quantite
        if categorie == "Boissons":
            nbBoissons += quantite
            nbBoissonsManquantes -= quantite

        # On diminue le nombre de participants restants
        if (est_nouveau):
            nbParticipantsRestants -= 1

        actualiser_affichage_stats()
        affichage()

        entry1.delete(0, END)
        entry2.delete(0, END)
        entry3.delete(0, END)
    
    def modification(ligne):
        global nbEntrees, nbPlats, nbDesserts, nbBoissons, nbEntreesManquantes, nbPlatsManquants, \
        nbDessertsManquantes, nbBoissonsManquantes, nbParticipantsRestants

        entry1.delete(0, END)
        entry1.insert(0, ligne["prenom"])

        entry2.delete(0, END)
        entry2.insert(0, ligne["nom"])

        combo_categorie.set(ligne["categorie"])

        entry3.delete(0, END)
        entry3.insert(0, str(ligne["quantite"]))

        cat = ligne["categorie"]
        qte = int(ligne["quantite"])

        if cat == "Entrées":
            nbEntrees -= qte
            nbEntreesManquantes += qte
        if cat == "Plats":
            nbPlats -= qte
            nbPlatsManquants += qte
        if cat == "Desserts":
            nbDesserts -= qte
            nbDessertsManquantes += qte
        if cat == "Boissons":
            nbBoissons -= qte
            nbBoissonsManquantes += qte

        autres_lignes = [l for l in donnees if l != ligne and
                         l["nom"].strip() == ligne["nom"].strip() and
                         l["prenom"].strip() == ligne["prenom"].strip()]
        if len(autres_lignes) == 0:
            nbParticipantsRestants += 1

        donnees.remove(ligne)

        actualiser_affichage_stats()
        affichage()

        cnv.itemconfig(message_erreur, text=f"Modifiez puis cliquez Ajouter", fill="#427AA1")


    def affichage():
        cnv.delete("ligne")

        def executer_suppression(l):
            global nbEntrees, nbPlats, nbDesserts, nbBoissons, nbCategorie
            global nbEntreesManquantes, nbPlatsManquants, nbDessertsManquantes, nbBoissonsManquantes, \
            nbParticipantsRestants
                
            quantite = int(l["quantite"])
            categorie = l["categorie"]
            nom, prenom = l["nom"], l["prenom"]

            if ("Plats" in categorie): 
                nbPlats -= quantite
                nbPlatsManquants += quantite
            elif ("Entrée" in categorie):
                nbEntrees -= quantite
                nbEntreesManquantes += quantite
            elif ("Desserts" in categorie):
                nbDesserts -= quantite
                nbDessertsManquantes += quantite 
            elif ("Boissons" in categorie):
                nbBoissons -= quantite
                nbBoissonsManquantes += quantite 
            
            nb_lignes_pers = sum(1 for p in donnees if p["nom"] == nom and p["prenom"] == prenom)
            if nb_lignes_pers == 1:
                nbParticipantsRestants += 1

            donnees.remove(l)

            actualiser_affichage_stats()
            affichage() 

        y = 375 
        y_bouton = 362 

        for lignes in donnees:
            cnv.create_text(40, y, text=lignes["prenom"], anchor="w", tags="ligne")
            cnv.create_text(260, y, text=lignes["nom"], anchor="w", tags="ligne")
            cnv.create_text(485, y, text=lignes["categorie"], anchor="w", font=("Arial", 12), tags="ligne")
            cnv.create_text(780, y, text=lignes["quantite"], anchor="w", font=("Arial", 12), tags="ligne")

            # Bouton modifier
            lbl_mod = Label(fen_accueil, text="Modifier", bg="#A76844", fg="white")
            lbl_mod.bind("<Button-1>", lambda e, l=lignes: modification(l))
            cnv.create_window(900, y_bouton, window=lbl_mod, anchor="nw", tags="ligne")

            # Bouton supprimer : il envoie la ligne et la fonction de calcul
            lbl_sup = Label(fen_accueil, text="Supprimer", bg="#A7001E", fg="white")
            lbl_sup.bind("<Button-1>", lambda e, l=lignes: suppression(l, executer_suppression))
            cnv.create_window(1000, y_bouton, window=lbl_sup, anchor="nw", tags="ligne")

            y += 40
            y_bouton += 40
        
        # Remettre le champ vide
        if(cnv.itemcget(message_erreur, "fill") == "red"):
            cnv.itemconfig(
                message_erreur,
                text=""
            )

        if((donnees == []) and (cnv.itemcget(message_erreur, "fill") == "green")):
            cnv.itemconfig(
                message_erreur,
                text=""
            )
                
        fin_tableau = max(y, 380)

        cnv.coords(rect4, 20, 320, 1250, fin_tableau)
        
        nouveau_y_stats = fin_tableau + 20
        cnv.coords(rect5, 20, nouveau_y_stats, 1250, nouveau_y_stats + 200)
        
        cnv.coords(stat1, 400, nouveau_y_stats + 40)
        cnv.coords(stat2, 400, nouveau_y_stats + 70)
        cnv.coords(stat3, 400, nouveau_y_stats + 100)
        cnv.coords(stat4, 400, nouveau_y_stats + 130)
        
        cnv.coords(stat5, 700, nouveau_y_stats + 40)
        cnv.coords(stat6, 700, nouveau_y_stats + 70)
        cnv.coords(stat7, 700, nouveau_y_stats + 100)
        cnv.coords(stat8, 700, nouveau_y_stats + 130)
        cnv.coords(stat9, 700, nouveau_y_stats + 160)

        hauteur_reelle_du_contenu = nouveau_y_stats + 220 
        
        cnv.configure(scrollregion=(0, 0, 1250, hauteur_reelle_du_contenu))

        actualiser_affichage_stats()
   

    def obtenir_quantite_existante(nom, prenom, categorie):
        for ligne in donnees:
            if (ligne["nom"].strip() == nom.strip() and ligne["prenom"].strip() == prenom.strip() and ligne["categorie"] == categorie):
                return int(ligne["quantite"])
        return None
    
    def p_exist(nom, prenom):
        for ligne in donnees:
            if (ligne["nom"].strip() == nom.strip() and ligne["prenom"].strip() == prenom.strip()):
                return True
        return False


    def actualiser_affichage_stats():
        cnv.itemconfig(stat1, text=f"Entrées: {nbEntrees}/{nbCategorie}")
        cnv.itemconfig(stat2, text=f"Plats: {nbPlats}/{nbCategorie}")
        cnv.itemconfig(stat3, text=f"Desserts: {nbDesserts}/{nbCategorie}")
        cnv.itemconfig(stat4, text=f"Boissons: {nbBoissons}/{nbCategorie}")
        cnv.itemconfig(stat5, text=f"Entrées manquantes: {nbEntreesManquantes}")
        cnv.itemconfig(stat6, text=f"Plats manquants: {nbPlatsManquants}")
        cnv.itemconfig(stat7, text=f"Desserts manquants: {nbDessertsManquantes}")
        cnv.itemconfig(stat8, text=f"Boissons manquantes: {nbBoissonsManquantes}")
        cnv.itemconfig(stat9, text=f"Participants restants: {nbParticipantsRestants}")

    fen_accueil=Tk()
    fen_accueil.geometry("1000x650")
    fen_accueil.title("ACCUEIL")    

    frame_interface = Frame(fen_accueil, height=60, bg="#427AA1")
    frame_interface.pack(fill="x")
    frame_interface.pack_propagate(False)

    nameRestaurant = Label(frame_interface, text="BSCY", font=('Arial', 20, "bold"), fg="white", bg="#427AA1")
    nameRestaurant.pack(side="left", padx=10)
    title = Label(frame_interface, text="Organisation des répas", font=('Arial', 17, "bold"), fg="white", bg="#427AA1")
    title.pack(side="left", padx=11)
    
    cnv = Canvas(fen_accueil, background="white")
    scroll_y = Scrollbar(fen_accueil, orient="vertical", command=cnv.yview)
    scroll_y.pack(side="right", fill="y")

    scroll_x = Scrollbar(fen_accueil, orient="horizontal", command=cnv.xview)
    scroll_x.pack(side="bottom", fill="x")

    cnv.pack(side="left", fill="both", expand=True)

    cnv.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    cnv.configure(scrollregion=(0, 0, 1250, 0))

    cnv.create_rectangle(20, 20, 1250, 100, fill="#F0F0F0", outline="black")
    cnv.create_text(30, 45, text="Nombre de participants :", anchor="w", font=("Arial", 12), fill="black")

    entry_participants = Entry(fen_accueil, font=("Arial", 12), width=5)
    cnv.create_window(210, 30, window=entry_participants, anchor="nw")

    lbl_valider = Label(fen_accueil, text="Valider", bg="blue", fg="white")
    lbl_valider.bind("<Button-1>", lambda e: valider_participants())
    win_btn_valider = cnv.create_window(280, 35, window=lbl_valider, anchor="nw")

    lbl_erreur = cnv.create_text(30, 80, text="", anchor="w", font=("Arial", 12), fill="red")
    
    rect2 = cnv.create_rectangle(20, 120, 1250, 230, fill="#F0F0F0", outline="black", state="hidden")
    txt_titre2 = cnv.create_text(30, 140, text="Ajouté un élément :  1-2 produits / catégorie / personne", anchor="w", font=("Arial", 12), fill="black", state="hidden")
    txt_prenom = cnv.create_text(30, 170, text="Prénom : ", anchor="w", font=("Arial", 12), fill="black", state="hidden")
    entry1 = Entry(fen_accueil, font=("Arial", 12), width=10)
    win_entry1 = cnv.create_window(100, 155, window=entry1, anchor="nw", state="hidden")
    
    txt_nom = cnv.create_text(210, 170, text="Nom : ", anchor="w", font=("Arial", 12), fill="black", state="hidden")
    entry2  = Entry(fen_accueil, font=("Arial", 12), width=10)
    win_entry2 = cnv.create_window(260, 155, window=entry2, anchor="nw", state="hidden")

    txt_cat = cnv.create_text(370, 170, text="Catégorie : ", anchor="w", font=("Arial", 12), fill="black", state="hidden")
    combo_categorie = creer_menu_categorie(fen_accueil)
    win_combo = cnv.create_window(455, 157, window=combo_categorie, anchor="nw", state="hidden")

    txt_qte = cnv.create_text(580, 170, text="Quantité : ", anchor="w", font=("Arial", 12), fill="black", state="hidden")
    entry3 = Entry(fen_accueil, font=("Arial", 12), width=5)
    win_entry3 = cnv.create_window(660, 155, window=entry3, anchor="nw", state="hidden")

    lbl_ajouter = Label(fen_accueil, text="Ajouter", bg="green", fg="white")
    lbl_ajouter.bind("<Button-1>", lambda e: ajouter())
    win_btn_ajouter = cnv.create_window(730, 159, window=lbl_ajouter, anchor="nw", state="hidden")

    message_erreur = cnv.create_text(30, 210, text="", anchor="w", font=("Arial", 12), state="hidden")
    
    rect3 = cnv.create_rectangle(20, 231, 1250, 320, fill="white", outline="white", state="hidden")
    emoji1 = cnv.create_text(50, 280, text="🥗", anchor="w", font=("Segoe UI Emoji", 50), state="hidden")
    emoji2 = cnv.create_text(150, 280, text="🍛", anchor="w", font=("Segoe UI Emoji", 50), state="hidden")
    emoji3 = cnv.create_text(250, 280, text="🍮", anchor="w", font=("Segoe UI Emoji", 50), state="hidden")
    emoji4 = cnv.create_text(350, 280, text="🍹", anchor="w", font=("Segoe UI Emoji", 50), state="hidden")
    
    gap = 20

    rect4 = cnv.create_rectangle(20, 320, 1250, 560, fill="#F0F0F0", outline="black", state="hidden")

    th_prenom = cnv.create_text(40, 340, text="Prénom", anchor="w", font=("Arial", 12, "bold"), state="hidden")
    th_nom = cnv.create_text(260, 340, text="Nom", anchor="w", font=("Arial", 12, "bold"), state="hidden")
    th_cat = cnv.create_text(480, 340, text="Catégorie", anchor="w", font=("Arial", 12, "bold"), state="hidden")
    th_qte = cnv.create_text(750, 340, text="Quantité", anchor="w", font=("Arial", 12, "bold"), state="hidden")

    rect5 = cnv.create_rectangle(20, 550 + gap, 1250, 735, fill="#F0F0F0", outline="black", state="hidden")
    
    stat1 = cnv.create_text(400, 590, text="", anchor="w", font=("Arial", 12), fill="black", state="hidden")
    stat2 = cnv.create_text(400, 620, text="", anchor="w", font=("Arial", 12), fill="black", state="hidden")
    stat3 = cnv.create_text(400, 650, text="", anchor="w", font=("Arial", 12), fill="black", state="hidden")
    stat4 = cnv.create_text(400, 680, text="", anchor="w", font=("Arial", 12), fill="black", state="hidden")
    stat5 = cnv.create_text(700, 590, text="", anchor="w", font=("Arial", 12), fill="red", state="hidden")
    stat6 = cnv.create_text(700, 620, text="", anchor="w", font=("Arial", 12), fill="red", state="hidden")
    stat7 = cnv.create_text(700, 650, text="", anchor="w", font=("Arial", 12), fill="red", state="hidden")
    stat8 = cnv.create_text(700, 680, text="", anchor="w", font=("Arial", 12), fill="red", state="hidden")
    stat9 = cnv.create_text(700, 710, text="", anchor="w", font=("Arial", 12), fill="red", state="hidden")

    tous_les_elements = [
        rect2, txt_titre2, txt_prenom, win_entry1,
        txt_nom, win_entry2, txt_cat, win_entry3,
        txt_qte, win_combo, win_btn_ajouter, message_erreur,
        rect3, emoji1, emoji2, emoji3, emoji4,
        rect4, th_prenom, th_nom, th_cat, th_qte,
        rect5, stat1, stat2, stat3, stat4, stat5, stat6, stat7, stat8, stat9
    ] 

    affichage()
    fen_accueil.mainloop()

ouvrir_page()
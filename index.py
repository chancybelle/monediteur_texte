#thinker est la bibliotheque standard de python pour creer des interfaces graphique
#grace a as on lui cree un allias tk
import tkinter as tk
from tkinter import filedialog
#creation de la fenetre principale
    
def sauvegarder():
    fichier = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Fichiers texte", "*.txt")])
    if fichier:
        with open(fichier, "w" , encoding="utf-8") as f:
            f.write(zone_texte.get("1.0", tk.END))
def ouvrir():
    fichier = filedialog.askopenfilename()
    if fichier:
         with open(fichier, "r" , encoding="utf-8") as f:
            contenu=f.read()
         zone_texte.delete("1.0", tk.END)
         zone_texte.insert("1.0", contenu)

fenetre = tk.Tk()
fenetre.title("chancy_belle")
zone_texte = tk.Text(fenetre,  wrap="word")
zone_texte.pack(expand=1, fill="both")
menu_bar = tk.Menu(fenetre)
menu_fichier = tk.Menu(menu_bar, tearoff=0)
menu_fichier.add_command(label="ouvrir", command=ouvrir)
menu_fichier.add_command(label="sauvegarder", command=sauvegarder)
menu_fichier.add_separator()
menu_fichier.add_command(label="Quitter", command=fenetre.quit)
menu_bar.add_cascade(label="Fichier", menu=menu_fichier)
fenetre.config(menu=menu_bar)

# bouton_ouvrir= tk.Button(fenetre, text="ouvrir",  command=ouvrir)
# bouton_ouvrir.pack(side="left")
# bouton_save = tk.Button(fenetre, text="sauvegarder",  command=sauvegarder)
# bouton_save.pack(side="right") 


fenetre.mainloop()
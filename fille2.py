
# creation de la liste de tache
liste = [{"je suis samuel"},
         {"j'ai 10 ans"},
         {"j'aime le foot"},]

#affichage de la liste

print(liste)

nouveau_tache = {" j'aime le basket"}
#ajout du nouveau tache
liste.append(nouveau_tache)
#suppression de ce nouveau tache
liste.remove(nouveau_tache)
#saisie d'une tache de l'utilisateur et verification dans la liste
tache1 ={ input(" veuillez saisir une tache: ")}

if tache1 in liste:
    print("ce test est deja terminé veuillez rentrez un autre")
else:
    liste.append(tache1)
    print("ce tache a été ajouté")


#Partie B

#filtre du tache par statut

def filtre(x):
    if x in liste:
        return " terminer"
    else:
        return " ce tache est à faire"

tache3 = {" je veux u pain"}
print(filtre(tache3))
# gestion d'une liste vide 
def erreur(y):
    if len(y==0):
        return " ce liste est vide"



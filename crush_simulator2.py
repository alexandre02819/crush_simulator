import random
import os

print("🏫 CRUSH SIMULATOR")

print("1 Continuer une partie")
print("2 Nouvelle partie")

menu = input("Choix : ")

print("\nChoisis un slot de sauvegarde")
print("1")
print("2")
print("3")

slot = input("Slot : ")

savefile = "save" + slot + ".txt"

if menu == "1" and os.path.exists(savefile):

    f = open(savefile,"r")
    data = f.read().split(",")

    xp = int(data[0])
    niveau = int(data[1])
    relation = int(data[2])
    crush = data[3]

    f.close()

    nom = input("Nom de ton personnage : ")

else:

    xp = 0
    niveau = 1
    relation = 0

    nom = input("Nom de ton personnage : ")
    crush = input("Nom de ta crush : ")

confiance = 0
gene = 0

print("\nBienvenue", nom)
print("Ta crush s'appelle", crush)

for tour in range(5):

    print("\nOù veux-tu aller ?")

    print("1 Cours")
    print("2 Cantine")
    print("3 Cafétéria")
    print("4 Couloirs")

    choix = input("Choix : ")

    lieux = {
        "1": "cours",
        "2": "cantine",
        "3": "cafétéria",
        "4": "couloirs"
    }

    lieu = lieux.get(choix, "couloirs")

    print("Tu vas dans", lieu)

    evenement = random.choice(["crush","ami","rien"])

    if evenement == "crush":

        print("😳", crush, "est là !")

        print("1 Lui parler")
        print("2 Fuir")
        print("3 Regarder ton téléphone")

        action = input("Choix : ")

        if action == "1":

            if random.randint(1,2) == 1:
                print("💬 Bonne discussion")
                relation += 2
                confiance += 2
                xp += 3
            else:
                print("😬 Moment gênant")
                gene += 2
                xp += 1

        elif action == "2":
            print("🏃 Tu fuis")
            gene += 1
            xp += 1

        else:
            print("📱 Tu regardes ton téléphone")
            gene += 1
            xp += 1

    elif evenement == "ami":

        print("🧑‍🤝‍🧑 Tu vois un ami")
        confiance += 1
        xp += 2

    else:

        print("😌 Rien ici")
        xp += 1

    print("\n⭐ XP :", xp)
    print("😎 Confiance :", confiance)
    print("😳 Gêne :", gene)

if xp >= niveau * 10:
    niveau += 1
    print("\n🆙 Niveau", niveau)

f = open(savefile,"w")
f.write(str(xp)+","+str(niveau)+","+str(relation)+","+crush)
f.close()

print("\n💾 Partie sauvegardée dans slot", slot)

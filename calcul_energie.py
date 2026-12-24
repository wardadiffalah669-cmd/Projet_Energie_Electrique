class AppareilElectrique:
    def __init__(self, nom, puissance, duree):
        self.nom = nom
        self.puissance = puissance
        self.duree = duree
    def calculer_energie(self):
        return self.puissance * self.duree
    def afficher(self):
        energie = self.calculer_energie()
        print("\n---Résultat---")
        print("Appareil:", self.nom)
        print("Puissance:", self.puissance,"W")
        print("Durée:", self.duree, "h")
        print("Energie (Wh):", energie, "Wh")
        print("Energie (KWh):", energie/1000, "KWh")
def main():
    print("CALCULATEUR DE L'ENERGIE ELECTRIQUE")
    print("-" * 35)
    nom = input("Nom de l'appareil:")
    puissance = float(input("Puissance de l'appariel (W):"))
    duree = float(input("Durée d'utilisation (h):"))
   
    appareil = AppareilElectrique(nom, puissance, duree)
    apparell.afficher()
    
    
if __name__=="__main__":
    main()

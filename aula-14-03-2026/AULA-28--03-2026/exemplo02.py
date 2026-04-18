nomes = ["Bianca", "Adrine", "Lucas","Enzo","Bianca","Gerson","Bianca"]

for nome in nomes[:]:
    if nome == "Bianca":
        nomes.remove("Bianca")
        print(nomes)
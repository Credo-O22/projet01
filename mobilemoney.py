

solde = 30000           
code_secret = "1234"    
tentatives_max = 3       




def verifier_code():
    """Vérifie le code PIN avec 3 tentatives."""
    for tentative in range(1, tentatives_max + 1):
        saisie = input(" Entrez votre code secret : ")
        if saisie == code_secret:
            return True
        else:
            print(" Code incorrect.")
    print(" TROP DE TENTATIVES ! VOTRE COMPTE EST TEMPORAIREMENT BLOQUER VEILLEZ-VOUS RENDRE DANS L'AGENCE LA PLUS PORCHE .")
    return False





def numero_valide(numero):
    """Vérifie si le numéro est un numéro togolais valide."""
    prefixes = ("70", "71", "72", "73", "74", "75", "76", "77", "78", "79",
                "90", "91", "92", "93", "94", "95", "96", "97", "98", "99")
    return len(numero) == 8 and numero.isdigit() and numero.startswith(prefixes)





def transfert():
    global solde

    print("\n TRANSFERT D'ARGENT")
    numero = input("Numéro du bénéficiaire : ")

    if not numero_valide(numero):
        print("Numéro invalide !")
        return

    montant = int(input("Montant à transférer : "))

    if montant <= 0:
        print("MONTANT INVALIDE.")
        return

    if montant > solde:
        print("SOLDE INSUFFISANT !")
        return

    print("\nCONFIRMATION DU TRANSFERT")
    print(f"  Montant : {montant} FCFA")
    print(f"  Bénéficiaire : {numero}\n")

    
    if not verifier_code():
        return

    
    solde -= montant

    print("\n TRANSFERT EFFECTUE AVEC SUCCES !")
    print(f" VOTRE NOUVEAU SOLDE EST DE  : {solde} FCFA\n")





def afficher_menu():
    print("""
=================================================
     QUEL OPÉRATION DÉSIREZ-VOUS  EFFECTUÉ  ?
=================================================

1️  VERIFIER MON SOLDE
2️  FAIRE UN TRANSFERT
0️  QUITTER

===============================
""")





while True:
    afficher_menu()
    choix = input("  FAITES UN CHOIX : ")

    if choix == "1":
        print(f"\n LE SOLDE DE VOTRE COMPTE MOBILE MONEY EST DE : {solde} FCFA\n")

    elif choix == "2":
        transfert()

    elif choix == "0":
        print("\n MERCI D'AVOIR UTILISE NOTRE SERVICE MOBILE MONEY.")
        break

    else:
        print("CHOIX INVALIDE.\n")

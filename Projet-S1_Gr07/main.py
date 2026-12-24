from data import *
from management import *
from display import *


def display_menu():
    print("\n========== menu  ==========")
    print("1. Ajouter un véhicule")
    print("2. Supprimer un véhicule")
    print("3. Rechercher un véhicule")
    print("4. Afficher le tarif journalier maximal")
    print("5. Afficher tous les véhicules")
    print("6. Modifier la disponibilité")
    print("7. Afficher la catégorie dominante")
    print("0. Exit et Enregistrer les modifications")
    print("==============================================")


#boucle khasa bach dima ndkhlo l menu
def main(): 
    while True:
        display_menu()
        choice= input("entre your choice :")
        match choice :
            case "1":
                registration = input("registration: ").strip()
                brand = input("brand: ").strip()
                model = input("model: ").strip()
                category = input("category: ").strip()

                while True:
                    rep = input("available (oui/non): ").strip().lower()
                    if rep == "oui" or rep == "non":
                        available = rep
                        break
                    else:
                        print("Erreur : la disponibilité doit être 'oui' ou 'non'.")
                while True:
                    rate = input("Tarif journalier en MAD : ").strip()

                    if rate.startswith("-"):
                        print("Erreur : le tarif doit être positif")
                        continue
                    elif rate.replace(".", "", 1).isdigit():
                        daily_rate = float(rate)
                        if daily_rate == 0:
                            print("Erreur : le tarif doit être positif")
                        else:
                            break
                    else:
                        print("Erreur : le tarif doit être un nombre")
                add_vehicle({
                    "registration": registration,
                    "brand": brand,
                    "model": model,
                    "category": category,
                    "daily_rate": daily_rate,
                    "available": available,
                })
            case "2":
                while True:
                    registration=input("registration de vehicule :").strip()
                    if registration.lower() == "exit":
                        break
                    for i in vehicles:
                        if i["registration"]==registration:
                            delete_vehicle(registration)
                            break
                    else:
                        print("Erreur: le véhicule n'existe pas !! saisir à nouveau (ou tapez 'exit' pour revenir au menu principal).")
                        continue
                    break

            case "3":
                while True:
                    registration=input("registration de vehicule :").strip()
                    if registration.lower() == "exit":
                        break
                    for i in vehicles:
                        if i["registration"]==registration:
                            search_vehicle(registration)
                            break
                    else:
                        print("Erreur: le véhicule n'existe pas !! saisir à nouveau (ou tapez 'exit' pour revenir au menu principal).")
                        continue
                    break
            case"4":
                display_highest_rate_vehicle()

            case"5":
                display_vehicles()

            case"6":
                 while True:
                     registration=input("registration de vehicule :").strip()
                     if registration.lower() == "exit":
                         break
                     available=input("nouvelle disponibilite (oui/non) :").strip().lower()
                     if available == "exit":
                         break
                     if available in ("oui", "non"):
                         update_vehicle_availability(registration,available)
                         break
                     print("Erreur : la disponibilité doit être 'oui' ou 'non',(ou tapez 'exit' pour revenir au menu principal).")

            case"7":
                display_top_category()
            
            case"0":
                save_data()
                print("toutes les modifications ont été enregistrées avec succès, \n Au revoir 👋")
                break
            case _:
                print("Erreur : ce choix n existe pes dans le menu")


main()


            
                
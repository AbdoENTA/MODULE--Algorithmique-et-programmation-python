from data import *

# ajouter un véhicule avec une immatriculation unique.
def add_vehicle(new_vehicle):
    for vehicle in vehicles:
        if vehicle["registration"] == new_vehicle["registration"]:
            print("Ce véhicule existe déjà !!")
            return
    vehicles.append(new_vehicle)
    print(f"Le véhicule {new_vehicle['brand']} {new_vehicle['model']} a été ajouté avec succès")
    return

# retirer un véhicule du parc. 
def delete_vehicle(registration): 
    for vehicle in vehicles :
        if vehicle["registration"] == registration :
            vehicles.remove(vehicle)
            print(f"la véhicule {vehicle["brand"]};{vehicle["model"]} a été retirer avec succée")
            return
    print(f"le véhicule avec l'immatriculation {registration} n'existe pas.")
    return

# modifier la disponibilité.
def update_vehicle_availability(registration,available):
    for vehicle in vehicles :
        if vehicle["registration"] == registration :
            if vehicle["available"]!=available :
                vehicle["available"]=available
                print(f"{vehicle["brand"]};{vehicle["model"]};a été modifié la disponibilité avec reussit")
                return

            elif vehicle["available"]==available :
                print("aucun modification")
                return
    print(f"{registration} ; n'existe pas !! ,saisir une registration valide:")
    return


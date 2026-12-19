from data import *

def add_vehicle(new_vehicle):
    for vehicle in vehicles:
        if vehicle["registration"]== new_vehicle["registration"]:
            print("Cette Vehicule existe deja")
            return
    

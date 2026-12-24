from data import *
def  search_vehicle(registration):
        # an9albo 3la wach kayn wla la
        for i in vehicles:
            if i["registration"]==registration:
                print(i)
                return
        print("le vehicule n'existe pas") 


def display_highest_rate_vehicle():
    meilleur = vehicles[0]
    # an9albo 3la le vehicule li kayn bzaaf
    for i in vehicles:
        if i['daily_rate'] > meilleur['daily_rate']:
            meilleur = i

    print("Le véhicule le plus cher est :",
          meilleur['brand'], meilleur['model'],
          meilleur['daily_rate'])


def display_vehicles():
     # an9albo 3la les vehicules
     for i in vehicles:
        print('les vehicules',i['brand'],i['model'],i['available'])


def display_top_category():
    # an9albo 3la la categorie li kayna bzaaf
    compteur = {}  
    for i in vehicles:
        cat = i['category']  

        if cat in compteur:
            compteur[cat] = compteur[cat] + 1  
        else:
            compteur[cat] = 1  
    top = ""
    max = 0
    for cat, count in compteur.items():
        if count > max:
            max= count
            top = cat
    print("La catégorie la plus représentée est :", top)
    print("Nombre de véhicules :", max) 

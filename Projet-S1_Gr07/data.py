def save_data():
    # Garder la fonction avant de remplacer la liste
    code = ""
    with open("data.py", "r") as file:
        for ligne in file:
            if ligne == "vehicles = [\n":
                break
            code = code + ligne
        else:
            return

    with open("data.py", "w") as file:
        file.write(code)
        file.write("vehicles = [\n")
        for vehicle in vehicles:
            file.write("    " + str(vehicle) + ",\n")
        file.write("]\n")

vehicles = [
    {'registration': '1212-A-ma', 'brand': 'DACIA', 'model': 'SANDERO', 'category': 'ECO', 'daily_rate': 250.0, 'available': 'oui'},
    {'registration': '1313-B-ma', 'brand': 'DACIA', 'model': 'LOGAN', 'category': 'ECO', 'daily_rate': 200.0, 'available': 'oui'},
    {'registration': '1414-C-ma', 'brand': 'RENAULT', 'model': 'CLIO', 'category': 'ECO', 'daily_rate': 300.0, 'available': 'non'},
    {'registration': '1515-D-ma', 'brand': 'HYUNDAI', 'model': 'ACCENT', 'category': 'ECO', 'daily_rate': 320.0, 'available': 'oui'},
    {'registration': '1616-E-ma', 'brand': 'PEUGEOT', 'model': '208', 'category': 'COMPACTE', 'daily_rate': 350.0, 'available': 'oui'},
    {'registration': '1717-F-ma', 'brand': 'VOLKSWAGEN', 'model': 'GOLF', 'category': 'COMPACTE', 'daily_rate': 450.0, 'available': 'non'},
    {'registration': '1818-G-ma', 'brand': 'DACIA', 'model': 'DUSTER', 'category': 'SUV', 'daily_rate': 500.0, 'available': 'oui'},
    {'registration': '1919-H-ma', 'brand': 'HYUNDAI', 'model': 'TUCSON', 'category': 'SUV', 'daily_rate': 650.0, 'available': 'oui'},
    {'registration': '2020-I-ma', 'brand': 'MERCEDES', 'model': 'CLASSE C', 'category': 'LUXE', 'daily_rate': 1200.0, 'available': 'oui'},
    {'registration': '2121-J-ma', 'brand': 'BMW', 'model': 'SERIE 3', 'category': 'LUXE', 'daily_rate': 1300.0, 'available': 'non'},
]

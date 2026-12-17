from data import *
# task 1   bach nzid chi ktab
def add_book(book):
	b=0
	for a in books:
		if a["isbn"] == book["isbn"]:
			a["copies"] += book["copies"]
			print(f"le livre '{book["title"]}' deja existe, le nombre d'exemplaire a été modifié avec reussit")
			b=1
			return
	if b==0:
		books.append(book)
		print(f"le livre '{book["title"]}' a été ajouté avec reussit")

# taske 2   bach n7ied chi ktab
def delete_book(isbn):
	for book in books:
		if book.get("isbn")==isbn:
			print(f"le livre '{book["title"]}' a été supprimer avec succés")
			books.remove(book)
			return
	print(isbn , " n'existe pas")


# taske 3      bach nmodifie fchi ktab

def update_copies(isbn,quantity):
	b=1
	for book in books:
		if book["isbn"]==isbn:
			b=0   # 0 y3ni livre kayn w 1 y3ni makaynch
			if quantity<0 :     #ayn9sso lktoba
				book["copies"]-=quantity
				print(f"la modification du '{book["title"]}' a été avec reussit")
				return
			elif quantity>=0 :
				book["copies"]+=quantity
				print(f"la modification du '{book["title"]}' a été avec reussit")
				return
			else :
				return False
	if b==1:
		print(isbn ," n'existe pas")	
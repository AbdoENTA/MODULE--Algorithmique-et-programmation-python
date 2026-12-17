from data import *

#task 4: bach n9leb 3la chi ktab wnbiyn les donnes dialo

def search_book(isbn):
    b=0
    for book in books:
        if book.get("isbn")==isbn:
            b=1
            print(book)
            return
    if b==0:
        print(isbn,"n'existe pas.")


#task 5: bach nbiyn lkatb li fih bzzf

def display_max_copies():
    a=0
    for book in books:
        if book.get("copies")>a:
            a=book.get("copies")
            b=[]
            b.append(book)
    print("le livre de plus copies est :")
    print(b)

#task 6:  bach n3rf lktoba li 3ndi

def display_books():
    if len(books)==0:
        print("aucun livre trouver")
        return
    print("-----------------LIVRES-----------------")
    print("0-Quitte")
    for i,book in enumerate(books, start=1):
        print(f"{i}-{book["title"]}")
    b=len(books)
    while True:
        a=input("saisir le nombre de livre sera afficher sont detail:").strip()
        if not a.isdigit:
            print("saisir seulement le nombre de livre")
            continue
        a=int(a)
        if not 0<=a<=b :
            print("saisir un nombre valide !!!")
            continue
        else:
            break
    if a==0:
        return
    else:
        print(books[a-1])

#task 7:  bach nbyn lkatib li 3ndo bzzf dial lktoba
def display_top_author():
    count={}
    for book in books:
        a=book["author"]
        if a in count :
            count[a]+=1
        else:
            count[a]=1
    print(count)
    c=[]
    k=[]
    for key,values in count.items() :
        c.append(values)
        k.append(key)
    b=c.index(max(c))
    g=c.count(max(c))
    if g==1:
        print("le meilleur author est :",k[b])
        return
    if g>1:
        print("les meilleur author sont:",k[b],"...")